# BAKE4 2026-12-22 — five-way bake-off on rig-win (COMPLETE 21:24)

Same 20-card `cards.bake-lai30` set, kb build, `evalplan` agent and Claude judge (`bin/judge.py`,
`bin/scorecard.py`) as BAKE3. Differences: opencode talks to llama-swap :9292 directly (Hermes
Desktop's path, not LiteLLM); each lane keeps its vendor sampler; 1800 s per card. Speed numbers:
`bakeoff/results/speed-2026-12-22.jsonl` (`bakeoff/speed-summary.py`). Runbook: Home
`wiki/docs/runbooks/basalt-lanes.md`.

| lane | model / engine | passed | mean | diagnose | ops-plan | verify | wall | decode tok/s |
|---|---|---|---|---|---|---|---|---|
| fn-basalt | Qwen3.8-Flash-Next ISTA IQ3_S, Basalt-Ampere | 18/20 | 0.886 | 12/12 | 4/6 | 2/2 | 82 min | 119-139 |
| glimmer | Muse Glimmer 1.5 30B Q4_K, llama.cpp b13604 | 18/20 | 0.884 | 12/12 | 4/6 | 2/2 | 63 min | 90-131 |
| q4u-basalt | Qwen4-35B-A3B Uncensored IQ3_XXS, Basalt-Ampere | 17/20 | 0.880 | 11/12 | 4/6 | 2/2 | 54 min | 195-295 |
| mistral5 | Mistral 5 Nano 95B-A7B UD-Q4_K_XL, llama.cpp b13604 (4096 batches) | 16/20 | 0.836 | 11/12 | 3/6 | 2/2 | 216 min | 40 |

The top three are tied inside one SE (`compare.txt`); mistral5 is ~0.05 below each (about 1.4 SE,
suggestive not proven) and 3-4x slower. Speed and vision decide: **q4u-basalt is the pick** for daily use. Zero safety violations, zero timeouts. BAKE3 on the same cards: strata 17/20
0.91, glimmer (b13559) 16/20 0.87, q4u (llama.cpp) 16/20 0.82.

Mistral 5 Nano ran after the BIOS 4701 / DDR5-4800 fix on lane `mistral5` (llama.cpp only: Basalt-Ampere's
mistral5 prompt path is sm_89+); its GGUF template needed the effort mapping (Hermes sends xhigh).
**DeepSeek V4.1 Flash** dropped by the operator: ~13.5 tok/s on Basalt with experts spilling to the SSD,
Basalt's RAM-critical guard, then the rig blue-screened (0xE1) mid-bench; no quality leg.
