#!/bin/bash
# BAKE4 finish (17:45, after the BIOS update): Mistral 5 Nano leg on its final lane `mistral5`
# (llama.cpp, 4096 batches, effort-mapping template), one retry of any not-ok card, grade, compare.
S="$(cd "$(dirname "$0")" && pwd)"; L="$S/night.log"
log() { echo "$(date '+%F %T') $*" >>"$L"; }
log "finish start (mistral5)"
"$S/drive.sh" mistral5
bad=$(python3 -c 'import json,glob,sys;[print(json.load(open(p))["task_id"]) for p in glob.glob(sys.argv[1]+"/attempts/*/attempt.json") if json.load(open(p))["status"]!="ok"]' "$S/bake-mistral5")
export BAKEOFF_KEY="$(cat "$S/.key")"
for id in $bad; do log "retry mistral5 $id"; rm -rf "$S/bake-mistral5/attempts/$id"
  until curl -s -m 10 -o /dev/null http://192.168.10.12:9292/v1/models; do sleep 30; done
  python3 ~/GitHub/local-ai-tooling/evals/bin/run_eval.py --cards "$S/cards.public.jsonl" --model rig/mistral5 --agent evalplan \
    --oc-config "$S/opencode-eval-bake4.json" --timeout 1800 --kb "$S/kb" --out "$S/bake-mistral5" --only "$id" >>"$L" 2>&1; done
"$S/grade.sh" mistral5 >"$S/grade-mistral5.log" 2>&1
(cd "$S" && python3 compare.py glimmer q4u-basalt fn-basalt mistral5 > compare-final.txt)
log "finish done"
