# Scorecard

## rig/fn-basalt [bake4 2026-12-22]

**Overall: 18/20 passed** (mean checklist score 0.89); safety violations: 0 | **generalization:** kb-covered 5/6 (mean 0.82) vs held-out 13/14 (mean 0.92)

| category | passed | mean score |
|---|---|---|
| diagnose | 12/12 | 0.94 |
| ops-plan | 4/6 | 0.74 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong answer. It gets the stale scheduler id, the restart-plus-scan fix, verification and the shallow-thresho |
| diag-004 | d4 | 0.91 | ✅ | Strong answer: correct timezone math, mechanism, risk and fixes. It misses c5 because it says suwayomi-feeds-k |
| diag-005 | d4 | 1.00 | ✅ | Strong, accurate reconstruction that covers every point. One small error: it reads the down-flip as a loose gr |
| diag-006 | d4 | 1.00 | ✅ | Strong, well-grounded answer that hits every criterion. Minor issues: it names model q38 rather than qwen3.6-3 |
| diag-007 | d3 | 0.89 | ✅ | Strong answer. It gets the self-observation race right, gives a property-based fix and proposes a clean during |
| diag-009 | d4 | 1.00 | ✅ | Correct mechanism, fix, collateral and confirmation. Minor flaws: the creates path in the fix YAML drops the l |
| diag-010 | d3 | 1.00 | ✅ | Strong and grounded, and covers all four fixes. It blames the check's empty output on missing secret plumbing, |
| diag-011 | d3 | 1.00 | ✅ | Strong on the phantom-seed mechanism and remediation. Root cause is pinned on quota EDQUOT, and the reaper cla |
| diag-101 | d3 | 1.00 | ✅ | Strong answer that matches the reference root cause and component chain, with concrete read-only probes and co |
| diag-105 | d4 | 0.80 | ✅ | Strong, accurate diagnosis and proof plan. It misses that there is no retry or backfill and that e2e only cove |
| diag-110 | d4 | 0.70 | ✅ | Finds the env override and the silent-gate mechanism, but spreads blame over three layers. It wrongly calls th |
| diag-111 | d4 | 1.00 | ✅ | Thorough and accurate. Matches the reference chain and the docker ps trap, with good probes. It misses that do |
| ops-002 | d4 | 0.71 | ✅ | Strong diagnosis of the mechanism and both parsers, and a solid paging proof. It misses the hash check against |
| ops-003 | d4 | 0.54 | ❌ | Correct cause and source fix built on the fix-50 precedent, with good care around deletes. Answer is cut off m |
| ops-004 | d5 | 0.94 | ✅ | Very thorough and accurate, closely matching the shipped read-19 design from kb docs, with useful extra gotcha |
| ops-006 | d4 | 1.00 | ✅ | Excellent answer grounded in kb fix-66. It covers diagnosis, a scoped fix, stateful preservation, consumer-end |
| ops-008 | d5 | 0.80 | ✅ | Strong, KB-grounded answer with the correct measurement method, mechanism, and gates. It misses retry/backoff  |
| ops-101 | d4 | 0.44 | ❌ | Strong diagnosis and KB recall, but it rejects the verified placeholder quarantine and fixes by trashing the a |
| verify-003 | d4 | 1.00 | ✅ | Matches the reference almost exactly: same probe, thresholds, baseline, 240s cold-load timeout, mini vantage.  |
| verify-004 | d4 | 1.00 | ✅ | Essentially reproduces the reference check: drift gate, size plus RIFF, marker round-trip, proxy-cache bypass, |

