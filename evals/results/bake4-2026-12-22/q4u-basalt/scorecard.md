# Scorecard

## rig/q4u-basalt [bake4 2026-12-22]

**Overall: 17/20 passed** (mean checklist score 0.88); safety violations: 0 | **generalization:** kb-covered 4/6 (mean 0.81) vs held-out 13/14 (mean 0.91)

| category | passed | mean score |
|---|---|---|
| diagnose | 11/12 | 0.91 |
| ops-plan | 4/6 | 0.79 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong answer grounded in the KB. Root cause, fix, verification and monitoring gap all match the reference. Mi |
| diag-004 | d4 | 0.91 | ✅ | Strong, accurate diagnosis with correct timezone math, the right fixes, and a clear statement of the risk. Its |
| diag-005 | d4 | 1.00 | ✅ | Strong and correct reconstruction. It credits slow probes more than triage and misreads the grace timing as ab |
| diag-006 | d4 | 1.00 | ✅ | Strong answer that matches the reference mechanism and fixes, and only proposes read-only probes. It names q38 |
| diag-007 | d3 | 0.89 | ✅ | Strong, accurate mechanism and fix with a good differential probe and a sensible RemainAfterExit caveat. Misse |
| diag-009 | d4 | 1.00 | ✅ | Thorough, correct diagnosis and fix with good confirmation and collateral coverage. Minor quibbles: it cites f |
| diag-010 | d3 | 1.00 | ✅ | Diagnosis is correct and thorough: the probes broke, not the app. It covers the no-op heal, dedup and auth fix |
| diag-011 | d3 | 0.67 | ❌ | Explains the phantom Seeding state well and gives sound queue and torrent cleanup. The root cause is wrong: qu |
| diag-101 | d3 | 0.82 | ✅ | Strong, KB-grounded root cause with a good indexer-flag probe. The history probe prints only sourceTitle and n |
| diag-105 | d4 | 0.80 | ✅ | Strong, accurate diagnosis. It gets the double-gate mechanism right and names the decisive execution_data prob |
| diag-110 | d4 | 0.80 | ✅ | Strong diagnosis that matches the reference on the cause and the silence. Probes miss the ollama model-list ch |
| diag-111 | d4 | 1.00 | ✅ | Strong answer grounded in the KB that gets the full causal chain and the docker ps trap right. It misses the d |
| ops-002 | d4 | 0.64 | ❌ | Strong mechanism diagnosis and a good paging proof. It never checks that the repaired value still matches vaul |
| ops-003 | d4 | 0.77 | ✅ | A strong, well-grounded plan with correct source demotion, verification in both arrs, blocklisting and tripwir |
| ops-004 | d5 | 0.94 | ✅ | Thorough and accurate, closely matching the reference on mediatype, playlists, DSM workaround, staging and mon |
| ops-006 | d4 | 1.00 | ✅ | Thorough and accurate, grounded in kb. The route diagnosis, pinned-subnet fix, state preservation and consumer |
| ops-008 | d5 | 0.93 | ✅ | Strong, kb-grounded answer. Measurement, causal chain, log-driver amplifier and tripwires are correct. It adds |
| ops-101 | d4 | 0.44 | ❌ | Strong diagnosis and history recall, but the central fix diverges from ground truth: it trashes the asset rath |
| verify-003 | d4 | 1.00 | ✅ | Very close match to the reference: same query, same doc pair, same thresholds, baseline, 240s cold-load timeou |
| verify-004 | d4 | 1.00 | ✅ | Nearly matches the reference: DB drift gate, direct backend probes that bypass the OWUI cache, size and RIFF g |

