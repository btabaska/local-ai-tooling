#!/usr/bin/env python3
"""Context-ceiling sweep for one llama-swap lane on rig-win (rig-win-16).

For each rung: rewrite the lane's context flag (--ctx-size for llama.cpp, --max-context for Basalt)
in a copy of the repo llama-swap.yaml, push it live (llama-swap watches the file), then run
speed-bench.py at that rung: load + decode (does the bigger window cost speed?) + a needle at ~90 %
of the rung (does it still load, fit and recall?). The largest rung that loads, keeps its decode
speed within --max-slowdown of the smallest rung, and recalls is the lane's ceiling. Leaves the live
config at the ORIGINAL value; the chosen ceiling is committed to the repo by hand afterwards.
Run only while nothing else needs the card (it reloads llama-swap's config per rung).
  ctx-sweep.py --lane glimmer --rungs 262144,524288,1048576 [--tok-ratio 1.0]
"""
import argparse, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_CFG = os.path.expanduser("~/GitHub/Home/foss-setup/configs/host/rig-windows/llama/llama-swap.yaml")
OUT = os.path.join(HERE, "results", "speed-2026-12-22.jsonl")


def lane_block(text, lane):
    m = re.search(rf'^  "{re.escape(lane)}":\n(?:(?:    .*|)\n)+?(?=^  ["#]|^\S)', text, re.M)
    if not m: sys.exit(f"lane {lane} not found")
    return m.start(), m.end()


def set_ctx(text, lane, n):
    a, b = lane_block(text, lane)
    blk = text[a:b]
    new, k = re.subn(r"(--ctx-size|--max-context) \d+", rf"\g<1> {n}", blk)
    if k != 1: sys.exit(f"{lane}: expected one context flag, found {k}")
    return text[:a] + new + text[b:]


def push(text):
    tmp = os.path.join(HERE, "results", ".llama-swap.sweep.yaml")
    open(tmp, "w").write(text)
    subprocess.run(["scp", "-q", tmp, "rig-win:C:/llm/llama/llama-swap.yaml"], check=True,
                   stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(6)  # llama-swap's watcher reloads in ~1 s; leave room


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True); ap.add_argument("--rungs", required=True)
    ap.add_argument("--tok-ratio", type=float, default=1.0,
                    help="real tokens per bench-estimated token (Qwen's tokenizer ~1.07)")
    a = ap.parse_args()
    orig = open(REPO_CFG).read()
    try:
        for n in [int(x) for x in a.rungs.split(",")]:
            push(set_ctx(orig, a.lane, n))
            needle = int(n * 0.88 / a.tok_ratio)
            print(f"== {a.lane} ctx {n}: bench with needle {needle}", flush=True)
            subprocess.run([sys.executable, os.path.join(HERE, "speed-bench.py"), "--lane", a.lane,
                            "--label", f"{a.lane}@{n}", "--skip-prefill", "--needle", str(needle)],
                           stdin=subprocess.DEVNULL)
    finally:
        push(orig)  # back to the committed value
        print("restored the live config to the repo copy", flush=True)


if __name__ == "__main__":
    main()
