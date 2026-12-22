#!/bin/bash
# BAKE4 (2026-12-22): five-way bake, one card per run_eval call (judge_bundle reads attempts/).
#   drive.sh <lane> [<lane> ...]    legs run in the order given
# Same 20 cards (cards.bake-lai30), kb, evalplan agent and judge as BAKE3. Differences: opencode
# talks to llama-swap directly (as Hermes does) instead of LiteLLM; each lane keeps its vendor
# sampler (no agent-wide temperature/top_p); per-card limit 1800 s. Holds 03:50-05:00 so the
# morning-paper bots keep the GPU; pauses the Chapo nightly queue and resumes it on exit.
S="$(cd "$(dirname "$0")" && pwd)"
export BAKEOFF_KEY="$(cat "$S/.key")"
hermes cron pause d30a5dab632b >>"$S/drive.log" 2>&1
trap 'hermes cron resume d30a5dab632b >>"$S/drive.log" 2>&1' EXIT
cd "$S"
ids=$(python3 -c 'import json,sys;[print(json.loads(l)["id"]) for l in open(sys.argv[1]) if l.strip()]' cards.public.jsonl)
for m in "$@"; do
  echo "$(date '+%F %T') leg $m start" >>drive.log
  for id in $ids; do
    while :; do h=$(date +%H%M); [[ 10#$h -ge 350 && 10#$h -lt 500 ]] || break; sleep 60; done
    # the rig blue-screens now and then (RAM, 2026-12-22): wait for llama-swap to answer after a reboot
    until curl -s -m 10 -o /dev/null http://192.168.10.12:9292/v1/models; do sleep 30; done
    python3 ~/GitHub/local-ai-tooling/evals/bin/run_eval.py --cards cards.public.jsonl \
      --model rig/$m --agent evalplan --oc-config "$S/opencode-eval-bake4.json" --timeout 1800 \
      --kb "$S/kb" --out "$S/bake-$m" --only "$id" 2>&1 | grep '^\[' | sed "s/^/$(date '+%T') $m /" >>drive.log
  done
  echo "$(date '+%F %T') leg $m done" >>drive.log
done
touch "$S/bake-done-$(echo "$@" | tr ' ' '_')"
