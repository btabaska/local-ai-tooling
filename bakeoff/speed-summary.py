#!/usr/bin/env python3
"""Table of speed-bench.py results: one row per lane (latest run of each measurement wins).
Usage: speed-summary.py [results/speed-2026-12-22.jsonl] [--md]"""
import json, os, sys

path = next((a for a in sys.argv[1:] if not a.startswith("--")),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "speed-2026-12-22.jsonl"))
md = "--md" in sys.argv
rows = {}
for line in open(path):
    d = json.loads(line)
    rows.setdefault(d.get("label") or d["lane"], {})[d["kind"]] = d


def g(r, kind, key, fmt="{:.0f}"):
    v = r.get(kind, {}).get(key)
    return fmt.format(v) if isinstance(v, (int, float)) else "-"


def pp(r, kind):
    """prompt tok/s: the engine's own counter when it reports one (immune to a reload), else ours"""
    d = r.get(kind, {})
    v = d.get("srv_prompt_tps") or d.get("prefill_tps")
    return f"{v:.0f}" if v else "-"


cols = ["lane", "load s", "VRAM GB", "RAM free GB", "dec code", "dec prose", "dec json",
        "pp 8K", "pp 32K", "pp 100K", "needle"]
out = []
for lane, r in rows.items():
    # ✓ recalled and answered; R recalled (in the answer or reasoning) but refused; ✗ missed
    needles = [f"{k.split('-')[1][:-3]}K{'✓' if v.get('needle_ok') else 'R' if v.get('needle_seen') else '✗'}"
               for k, v in sorted(r.items()) if k.startswith("needle-")]
    out.append([lane, g(r, "load", "load_s"),
                g(r, "load", "vram_loaded_mib", "{:.0f}") if False else
                (f"{max(v.get('vram_mib') or 0 for v in r.values())/1024:.1f}" if any(v.get('vram_mib') for v in r.values()) else "-"),
                g(r, "end", "ram_free_gib", "{:.1f}"),
                g(r, "decode-code", "decode_tps"), g(r, "decode-prose", "decode_tps"), g(r, "decode-json", "decode_tps"),
                pp(r, "prefill-8000"), pp(r, "prefill-32000"), pp(r, "prefill-100000"),
                " ".join(needles) or "-"])
if md:
    print("| " + " | ".join(cols) + " |"); print("|" + "---|" * len(cols))
    for o in out: print("| " + " | ".join(o) + " |")
else:
    w = [max(len(str(x)) for x in col) for col in zip(cols, *out)]
    for o in [cols] + out: print("  ".join(str(x).ljust(n) for x, n in zip(o, w)))
