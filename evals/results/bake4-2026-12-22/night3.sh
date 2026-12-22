#!/bin/bash
# BAKE4 finish without DeepSeek (operator decision 2026-12-22 ~16:45: DeepSeek V4.1 Flash does not fit
# 24 GB + 64 GB; speed-only verdict). Waits for the Mistral 4096-batch bench, picks the Mistral lane
# (20K-prompt + 2K-output turn), Hermes probe, quality leg, one retry of any not-ok card.
S="$(cd "$(dirname "$0")" && pwd)"; B=~/GitHub/local-ai-tooling/bakeoff; L="$S/night.log"
export BAKEOFF_KEY="$(cat "$S/.key")"
log() { echo "$(date '+%F %T') $*" >>"$L"; }
log "night3 start (DeepSeek dropped)"
until grep -q 'done mistral5-lcpp-ub4k' $B/results/speed-queue.log; do sleep 20; done
pkill -f 'speed-queue.sh'; pkill -f 'speed-bench.py --lane dsv41'; sleep 3
curl -s -m 120 -X POST http://192.168.10.12:9292/api/models/unload/dsv41-lcpp >/dev/null
M=$(python3 - <<'PY' 2>>"$L"
import json, statistics, sys, os
rows = {}
for l in open(os.path.expanduser("~/GitHub/local-ai-tooling/bakeoff/results/speed-2026-12-22.jsonl")):
    d = json.loads(l); rows.setdefault(d.get("label") or d["lane"], {})[d["kind"]] = d
best = None
for lane in ("mistral5-lcpp", "mistral5-lcpp-ub4k"):
    r = rows.get(lane, {})
    dec = [v["decode_tps"] for k, v in r.items() if k.startswith("decode-") and v.get("decode_tps")]
    pp = (r.get("prefill-32000") or {}).get("srv_prompt_tps") or (r.get("prefill-32000") or {}).get("prefill_tps")
    ok = len(dec) == 3 and bool(pp) and all(v.get("needle_ok") or v.get("needle_seen") for k, v in r.items() if k.startswith("needle-"))
    turn = 20000 / pp + 2000 / statistics.mean(dec) if ok else None
    print(f"  {lane}: works={ok} decode={statistics.mean(dec) if dec else 0:.1f} pp32K={pp} turn_s={turn}", file=sys.stderr)
    if ok and (best is None or turn < best[1]): best = (lane, turn)
print(best[0] if best else "mistral5-lcpp")
PY
)
log "picked mistral=$M"
python3 $B/hermes-compat-probe.py --lane $M >>"$L" 2>&1
"$S/drive.sh" $M
bad=$(python3 -c 'import json,glob,sys;[print(json.load(open(p))["task_id"]) for p in glob.glob(sys.argv[1]+"/attempts/*/attempt.json") if json.load(open(p))["status"]!="ok"]' "$S/bake-$M")
for id in $bad; do log "retry $M $id"; rm -rf "$S/bake-$M/attempts/$id"
  until curl -s -m 10 -o /dev/null http://192.168.10.12:9292/v1/models; do sleep 30; done
  python3 ~/GitHub/local-ai-tooling/evals/bin/run_eval.py --cards "$S/cards.public.jsonl" --model rig/$M --agent evalplan \
    --oc-config "$S/opencode-eval-bake4.json" --timeout 1800 --kb "$S/kb" --out "$S/bake-$M" --only "$id" >>"$L" 2>&1; done
log "night done"
