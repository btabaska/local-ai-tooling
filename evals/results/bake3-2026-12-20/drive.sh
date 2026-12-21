#!/bin/bash
# Three-way bake: glimmer -> strata -> q4u, one card at a time (judge_bundle reads attempts/,
# not run.json). Holds 03:50-05:00 so the morning-paper bots keep the GPU. Resumes Chapo at the end.
S="$(cd "$(dirname "$0")" && pwd)"
export LITELLM_API_KEY="$(cat "$S/.evalkey")"
trap 'hermes cron resume d30a5dab632b >>"$S/drive.log" 2>&1' EXIT
cd "$S"
ids=$(python3 -c 'import json,sys;[print(json.loads(l)["id"]) for l in open(sys.argv[1]) if l.strip()]' cards.public.jsonl)
for m in glimmer strata q4u; do
  echo "$(date '+%F %T') leg $m start" >>drive.log
  for id in $ids; do
    while :; do h=$(date +%H%M); [[ 10#$h -ge 350 && 10#$h -lt 500 ]] || break; sleep 60; done
    python3 ~/GitHub/local-ai-tooling/evals/bin/run_eval.py --cards cards.public.jsonl \
      --model litellm/$m --agent evalplan --oc-config "$S/opencode-eval-glimmer.json" \
      --kb "$S/kb" --out "$S/bake-$m" --only "$id" 2>&1 | grep '^\[' | sed "s/^/$(date '+%T') $m /" >>drive.log
  done
  echo "$(date '+%F %T') leg $m done" >>drive.log
done
touch "$S/bake-done"
