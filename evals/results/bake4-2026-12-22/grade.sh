#!/bin/bash
# Grade one finished BAKE4 leg: judge bundle -> Claude judge -> scorecard.   grade.sh <lane>
set -eu
S="$(cd "$(dirname "$0")" && pwd)"; m="$1"; E=~/GitHub/local-ai-tooling/evals
CARDS=$E/datasets/round3-2026-08-14/cards.bake-lai30.jsonl
python3 $E/bin/judge_bundle.py --cards $CARDS --results "$S/bake-$m"
python3 $E/bin/judge.py --bundle "$S/bake-$m/judging.json" --model-label "rig/$m [bake4 2026-12-22]" --out "$S/bake-$m/grades.jsonl" --workers 3
python3 $E/bin/scorecard.py --cards $CARDS --grades "$S/bake-$m/grades.jsonl" --out "$S/bake-$m/scorecard.md"
