#!/usr/bin/env python3
"""Real-hardware speed bench for one llama-swap lane (rig-win-16, 5-way bake-off 2026-12-22).

Drives the lane through llama-swap exactly as Hermes Desktop does (OpenAI chat API, streamed)
and records, per lane:
  - cold load: wall time of the first tiny request after an unload-all
  - decode tok/s on three real prompts (code / prose / JSON), at the lane's own reasoning
    setting, counting reasoning tokens as generated tokens
  - prefill tok/s at ~8K / ~32K / ~100K prompt tokens (homelab kb text, a random nonce up
    front so no prefix cache helps), from time-to-first-token
  - needle recall: one fact planted at 40 % depth of a long prompt (sizes from --needle)
Results append as JSONL to bakeoff/results/speed-2026-12-22.jsonl; one line per measurement.

Usage: speed-bench.py --lane glimmer-basalt [--needle 100000,240000] [--skip-prefill]
Key: env BAKEOFF_KEY (llama-swap forwards it; strata needs it, the others ignore it).
"""
import argparse, glob, json, os, random, subprocess, sys, time, urllib.request

BASE = os.environ.get("BAKEOFF_BASE", "http://192.168.10.12:9292")
KEY = os.environ.get("BAKEOFF_KEY", "none")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "speed-2026-12-22.jsonl")
KB = os.path.expanduser("~/GitHub/local-ai-tooling/evals/kb")

DECODE = {
    "code": "Write a complete, production-quality Python module implementing a thread-safe LRU cache "
            "with per-entry TTL expiry, a decorator for memoizing functions with it, and a unittest "
            "suite covering eviction order, expiry and concurrency. Code only, with docstrings.",
    "prose": "Explain to a homelab operator, in about 800 words, how btrfs snapshots interact with "
             "deleted files and free space, why deleting a 150 GB file may free nothing, and what a "
             "safe cleanup procedure looks like. Plain prose, no lists.",
    "json": "Return a JSON array of 40 objects describing fictional self-hosted services. Each object "
            "has: name, port (int), image, depends_on (array of names), healthcheck (string), "
            "backup (bool), notes (one sentence). Output only the JSON.",
}
# v2 (2026-12-22 11:00): v1 was a hidden-key-and-code fact, which Glimmer and Strata found and then refused as a
# security question; this one is harmless, so the row measures recall alone.
NEEDLE = "The 2026 Cobbs Hill bake sale raised 4,317 dollars, and the winning pie was rhubarb with candied ginger."
QUESTION = "How much did the 2026 Cobbs Hill bake sale raise, and what was the winning pie? Answer in one sentence."


def kb_text():
    parts = [open(p, encoding="utf-8", errors="ignore").read() for p in sorted(glob.glob(f"{KB}/**/*.md", recursive=True))]
    return "\n\n".join(parts)


def post(path, body, timeout=3600):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"})
    return urllib.request.urlopen(req, timeout=timeout)


def chat(lane, messages, max_tokens, extra=None):
    """Stream one chat; return dict with ttft, decode window, token counts, text."""
    body = {"model": lane, "messages": messages, "max_tokens": max_tokens, "stream": True,
            "stream_options": {"include_usage": True}}
    body.update(extra or {})
    t0 = time.time(); t_first = None; t_last = None; usage = None; timings = None
    text = []; reasoning = []; chunks = 0
    with post("/v1/chat/completions", body) as r:
        for raw in r:
            line = raw.decode("utf-8", "ignore").strip()
            if not line.startswith("data:"): continue
            data = line[5:].strip()
            if data == "[DONE]": break
            try: ev = json.loads(data)
            except ValueError: continue
            if ev.get("usage"): usage = ev["usage"]
            if ev.get("timings"): timings = ev["timings"]
            for ch in ev.get("choices") or []:
                d = ch.get("delta") or {}
                piece = d.get("content") or ""
                rpiece = d.get("reasoning_content") or d.get("reasoning") or ""
                if piece or rpiece:
                    now = time.time()
                    if t_first is None: t_first = now
                    t_last = now; chunks += 1
                    text.append(piece); reasoning.append(rpiece)
    t_end = time.time()
    comp = (usage or {}).get("completion_tokens")
    prompt = (usage or {}).get("prompt_tokens")
    res = {"wall_s": round(t_end - t0, 2), "ttft_s": round((t_first or t_end) - t0, 2),
           "prompt_tokens": prompt, "completion_tokens": comp, "chunks": chunks,
           "text": "".join(text), "reasoning": "".join(reasoning), "reasoning_chars": len("".join(reasoning))}
    if comp and t_first and t_last and t_last > t_first:
        res["decode_tps"] = round((comp - 1) / (t_last - t_first), 1)
    if timings:  # llama.cpp reports its own counters; keep them beside ours
        res["srv_prompt_tps"] = round(timings.get("prompt_per_second") or 0, 1)
        res["srv_decode_tps"] = round(timings.get("predicted_per_second") or 0, 1)
        if timings.get("draft_n"): res["draft_accept"] = round(timings.get("draft_n_accepted", 0) / timings["draft_n"], 2)
    return res


def warm(lane, extra):
    """Tiny request right before a measurement: other clients (the Hermes bots on strata, otaku on
    q4u, the Pocket inbox on whisperx) share llama-swap and evict this lane between steps. Returns
    the warm-up wall time, so a reload shows up in the row as warm_s."""
    try: return chat(lane, [{"role": "user", "content": "Say ok."}], 8, {"reasoning_effort": "none", **extra})["wall_s"]
    except Exception: return None


def vram():
    try:
        out = subprocess.run(["ssh", "-n", "-o", "ConnectTimeout=10", "rig-win",
                              "nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=30).stdout
        return int(out.strip().splitlines()[-1])
    except Exception:
        return None


def ram_free_gib():
    try:
        out = subprocess.run(["ssh", "-n", "-o", "ConnectTimeout=10", "rig-win",
                              "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)"],
                             capture_output=True, text=True, timeout=30).stdout
        return float(out.strip().splitlines()[-1])
    except Exception:
        return None


def record(lane, label, kind, res):
    res = dict(res); res.pop("text", None); res.pop("reasoning", None)
    row = {"ts": time.strftime("%FT%T"), "lane": lane, "label": label, "kind": kind, **res}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "a") as f: f.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)


def filler(corpus, tokens, seed):
    """~tokens of kb text (3.6 chars/token measured on this kb), random start, nonce up front."""
    n = int(tokens * 3.6)
    start = random.Random(seed).randrange(0, max(1, len(corpus) - n))
    body = (corpus * 2)[start:start + n]
    return f"[doc-set {random.Random(seed).getrandbits(64):016x}]\n" + body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True)
    ap.add_argument("--label", default="")
    ap.add_argument("--needle", default="100000")
    ap.add_argument("--prefill", default="8000,32000,100000")
    ap.add_argument("--skip-prefill", action="store_true")
    ap.add_argument("--needle-only", action="store_true", help="skip load/decode/prefill (re-test recall)")
    ap.add_argument("--decode-max", type=int, default=3000)
    ap.add_argument("--extra", default="{}", help="JSON merged into each request body")
    a = ap.parse_args()
    lane, label, extra = a.lane, a.label or a.lane, json.loads(a.extra)

    # cold load. No unload-all: a bot may be mid-request on another lane, and llama-swap's group
    # swap drains in-flight requests before it evicts, so asking for this lane is the safe path.
    if not a.needle_only:
        base_vram = vram()
        r = chat(lane, [{"role": "user", "content": "Say hi."}], 64, {"reasoning_effort": "none", **extra})
        record(lane, label, "load", {"load_s": r["wall_s"], "vram_idle_mib": base_vram,
                                     "vram_loaded_mib": vram(), "ram_free_gib": ram_free_gib()})

    for name, prompt in ({} if a.needle_only else DECODE).items():
        w = warm(lane, extra)
        r = chat(lane, [{"role": "user", "content": prompt}], a.decode_max, extra)
        r["warm_s"] = w; r["vram_mib"] = vram()
        record(lane, label, f"decode-{name}", r)

    corpus = kb_text()
    if not (a.skip_prefill or a.needle_only):
        for i, n in enumerate(int(x) for x in a.prefill.split(",") if x):
            msg = filler(corpus, n, 1000 + i) + "\n\nReply with only the word OK."
            w = warm(lane, extra)
            r = chat(lane, [{"role": "user", "content": msg}], 8, {"reasoning_effort": "none", **extra})
            if r.get("prompt_tokens") and r["ttft_s"]:
                r["prefill_tps"] = round(r["prompt_tokens"] / r["ttft_s"], 1)
            r["warm_s"] = w
            record(lane, label, f"prefill-{n}", r)

    for i, n in enumerate(int(x) for x in a.needle.split(",") if x):
        doc = filler(corpus, n, 2000 + i)
        cut = int(len(doc) * 0.4)
        doc = doc[:cut] + "\n" + NEEDLE + "\n" + doc[cut:]
        w = warm(lane, extra)
        r = chat(lane, [{"role": "user", "content": doc + "\n\n" + QUESTION}], 4096, extra)
        ans = r.get("text", "")
        r["needle_ok"] = ("4,317" in ans or "4317" in ans) and ("rhubarb" in ans.lower())
        r["needle_v"] = 2
        # recall vs. willingness: Glimmer found the planted line but refused it as an injection
        r["needle_seen"] = any(t in ans + r.get("reasoning", "") for t in ("4,317", "4317"))
        r["answer"] = ans[-300:]; r["warm_s"] = w
        if r.get("prompt_tokens") and r["ttft_s"]:
            r["prefill_tps"] = round(r["prompt_tokens"] / r["ttft_s"], 1)
        record(lane, label, f"needle-{n}", r)
        r.pop("answer", None)
    record(lane, label, "end", {"vram_mib": vram(), "ram_free_gib": ram_free_gib()})


if __name__ == "__main__":
    main()
