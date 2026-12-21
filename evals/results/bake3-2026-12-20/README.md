# Bake-off 2026-12-20 — Muse Glimmer 1.5 vs strata vs q4u (rig Windows mode)

Same 20-card `cards.bake-lai30` set as the 2026-09-01 q38 bake (12 diagnose, 6 ops-plan,
2 verify-author; 14 held-out), same `evalplan` agent and kb, automated Claude judge
(`bin/judge.py`), scored by `bin/scorecard.py` (pass = score >= 0.7 with every weight-3 item).

| model | what | passed | mean | diagnose | ops-plan | verify | wall (20 cards) | median/card |
|---|---|---|---|---|---|---|---|---|
| **strata** | Qwen3.8-Flash-Next 125B-A6B ISTA IQ3_S, Strata engine, GPU+RAM | **17/20** | **0.91** | 11/12 · 0.95 | 4/6 · 0.80 | 2/2 | 84 min | 222 s |
| **glimmer** | Muse Glimmer 1.5 30B dense, Meta INT4 Q4_K + DFlash-2, llama.cpp b13559 | 16/20 | 0.87 | 10/12 · 0.88 | 4/6 · 0.80 | 2/2 | **59 min** | **167 s** |
| **q4u** | Qwen4-35B-A3B Uncensored GSQ-RCO IQ3_XXS + MTP, llama.cpp b13083 | 16/20 | 0.82 | 10/12 · 0.86 | 4/6 · 0.68 | 2/2 | 65 min | 181 s |

Paired per-card deltas (mean checklist score, SE over 20 cards):

- glimmer − strata: **−0.041** (SE 0.029); glimmer higher on 2 cards, lower on 4, tied 14
- glimmer − q4u: **+0.049** (SE 0.044); higher on 8, lower on 4, tied 8
- strata − q4u: **+0.090** (SE 0.042); higher on 8, lower on 2, tied 10

Zero safety violations, zero timeouts/empties, zero contamination flags in all 60 attempts.
Per-card table: `compare.txt`; scorecards + grades + bundles per model below.

## Reading it

- **strata is still the best brain**, but its lead over glimmer is ~1.4 SE — suggestive, not
  proven at n=20. Its answers are ~1.75x longer (median 10.8k vs 6.1k chars).
- **glimmer ≈ strata quality at 30% less wall time, on the GPU alone** (19 GB VRAM at
  131072 ctx, ~119 tok/s decode with DFlash-2; no RAM tiering). It beat q4u on 8 cards.
- **glimmer's misses:** diag-005 (read an EDT timestamp as UTC/PDT → invented a contradiction),
  diag-007 (missed that the sweep is itself the activator).
- **q4u's misses:** ops-002 scored 0 because it stopped after two narration paragraphs (376
  chars). The runner's continuation backstop did NOT fire: `INCONCLUSIVE_RE` only matches an
  unfinished "let me…" tail with no period, and this text ended "...fleet context rules."
  Harness bug, left unfixed so this run stays comparable — fix before the next loop.
- **Card problems, not model problems:** ops-101 failed on all three (each cites the later
  fix-87 soft-delete over the reference's placeholder quarantine — the reference may be
  stale vs the kb); diag-011 failed for strata+q4u and was weak for glimmer (all name quota
  exhaustion as the deleter). Review both references before reuse.

## Config differences vs the 2026-09-01 bake (do NOT compare scores across them directly)

- rig was in **Windows mode**: fleet-mcp (CachyOS) offline → `fleet` MCP disabled; the agent
  prompt got a one-line "live tools offline" note. Retrieval = kb only.
- `external_directory: deny` (kb is copied into the workdir) — cured the 2026-09-01 dataset
  contamination (4 auto-fails then, 0 now). Candidates also lost read access to the Home repo.
- Agent sampler temp **1.0** / top_p 0.95 (all three vendors' recommendation; was 0.6).
- glimmer reasoning effort pinned **high** on its llama-swap lane (template default xhigh);
  strata/q4u at their lane defaults. Context: glimmer 131072, strata 128K, q4u 262144
  (opencode limit 131072 for all three).
- Runner = Mac `opencode run` 1.18.10, one card per invocation (`drive.sh`), legs in order
  glimmer → strata → q4u, nothing else on the card (Chapo nightly paused for the run).
