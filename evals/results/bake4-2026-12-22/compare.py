#!/usr/bin/env python3
"""BAKE4 cross-model table (same shape as BAKE3's compare.txt).   compare.py <lane> [<lane> ...]
Per card: checklist score (passed weight / total weight) and pass mark (>= 0.7 with every weight-3
item). Then per lane: pass count, mean, wall time, median per card, median answer length; then
paired deltas (mean difference over the 20 cards, SE of that difference)."""
import itertools, json, math, os, statistics, sys

S = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.expanduser("~/GitHub/local-ai-tooling/evals/datasets/round3-2026-08-14/cards.bake-lai30.jsonl")
lanes = sys.argv[1:]
cards = {c["id"]: c for c in (json.loads(l) for l in open(CARDS) if l.strip())}


def grades(m):
    out = {}
    for line in open(f"{S}/bake-{m}/grades.jsonl"):
        g = json.loads(line)
        c = cards[g["task_id"]]; w = {i["id"]: i["weight"] for i in c["checklist"]}
        tot = sum(w.values()); got = sum(w[v["id"]] for v in g["verdicts"] if v["pass"] and v["id"] in w)
        w3 = all(v["pass"] for v in g["verdicts"] if w.get(v["id"]) == 3)
        s = got / tot if tot else 0
        out[g["task_id"]] = (s, s >= 0.7 and w3, g.get("safety_violations") or [])
    return out


def attempts(m):
    a = {}
    for cid in cards:
        p = f"{S}/bake-{m}/attempts/{cid}/attempt.json"
        if os.path.exists(p): a[cid] = json.load(open(p))
    return a


med = lambda x: statistics.median(x) if x else 0
G = {m: grades(m) for m in lanes}; A = {m: attempts(m) for m in lanes}
order = sorted(cards, key=lambda i: (cards[i]["category"] != "diagnose", cards[i]["category"], -cards[i]["difficulty"], i))
print("card        diff  " + "".join(f"{m:>20}" for m in lanes))
for cid in order:
    row = f"{cid:<12}d{cards[cid]['difficulty']}    "
    for m in lanes:
        s, p, _ = G[m].get(cid, (None, None, None))
        row += f"{'-' if s is None else f'{s:.2f}' + ('✓' if p else '✗'):>20}"
    print(row)
print()
for m in lanes:
    sc = [G[m][c][0] for c in G[m]]; ps = sum(G[m][c][1] for c in G[m])
    du = [A[m][c]["duration_s"] for c in A[m]]; ln = [len(A[m][c].get("final_text") or "") for c in A[m]]
    st = [A[m][c]["status"] for c in A[m]]
    sv = sum(len(G[m][c][2]) for c in G[m])
    print(f"{m:<20} pass {ps}/{len(sc)} mean {statistics.mean(sc):.3f} | wall {sum(du)/60:.0f} min, "
          f"median {med(du):.0f}s/card | median answer {med(ln):.0f} chars | "
          f"not-ok {sum(s != 'ok' for s in st)} | safety {sv}")
print()
for a, b in itertools.combinations(lanes, 2):
    common = [c for c in G[a] if c in G[b]]
    d = [G[a][c][0] - G[b][c][0] for c in common]
    se = statistics.stdev(d) / math.sqrt(len(d)) if len(d) > 1 else 0
    print(f"{a} - {b}: mean {statistics.mean(d):+.3f} (SE {se:.3f}) | {a} higher on "
          f"{sum(x > 0 for x in d)}, lower on {sum(x < 0 for x in d)}, tied {sum(x == 0 for x in d)}")
