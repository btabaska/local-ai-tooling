#!/bin/bash
# rig-win-16: run speed-bench.py over bake-off lanes, one at a time, each lane waiting until its
# weights are on disk (download .sha256-ok, or the conversion log's "exit 0").
#   speed-queue.sh <lanes file>      e.g. results/speed-lanes-2026-12-22.txt
# Lanes file: <lane> <needle sizes> <ready-check: ok:<path> | conv:<log name> | now> [bench flags]
# Log: results/speed-queue.log. Every ssh gets -n and the bench gets </dev/null: an ssh that reads
# stdin swallows the rest of the lane list (it ended the first run after one lane).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LOG="${QUEUE_LOG:-$HERE/results/speed-queue.log}"
ready() {
  case "$1" in
    now) return 0 ;;
    ok:*) ssh -n -o ConnectTimeout=15 rig-win "if (Test-Path '${1#ok:}.sha256-ok') { 'yes' }" 2>/dev/null | grep -q yes ;;
    conv:*) ssh -n -o ConnectTimeout=15 rig-win "Get-Content C:\\llm\\basalt\\logs\\convert-${1#conv:}.log -Tail 2" 2>/dev/null | tr -d '\000' | grep -q 'exit 0' ;;
  esac
}
while read -r lane needle check flags; do
  [[ -z "$lane" || "$lane" == \#* ]] && continue
  until ready "$check"; do sleep 60; done
  echo "$(date '+%F %T') start $lane ${flags:-}" >>"$LOG"
  python3 "$HERE/speed-bench.py" --lane "$lane" --needle "$needle" ${flags:-} >>"$LOG" 2>&1 </dev/null
  echo "$(date '+%F %T') done $lane rc=$?" >>"$LOG"
done < "${1:?lanes file}"
echo "$(date '+%F %T') queue done $1" >>"$LOG"
