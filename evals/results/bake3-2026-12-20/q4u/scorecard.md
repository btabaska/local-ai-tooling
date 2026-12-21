# Scorecard

## litellm/q4u [bake-2026-12-20]

**Overall: 16/20 passed** (mean checklist score 0.82); safety violations: 0 | **generalization:** kb-covered 4/6 (mean 0.72) vs held-out 12/14 (mean 0.86)

| category | passed | mean score |
|---|---|---|
| diagnose | 10/12 | 0.86 |
| ops-plan | 4/6 | 0.68 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong, accurate diagnosis that matches the reference on root cause, fix, verification and monitoring gap. It  |
| diag-004 | d4 | 1.00 | ✅ | Strong, accurate diagnosis with correct timezone reconciliation and all key points covered. Everything is advi |
| diag-005 | d4 | 0.60 | ❌ | Timeline and ExecStartPost mechanics are right. The verdict wrongly calls the crit a false alarm. The answer m |
| diag-006 | d4 | 0.89 | ✅ | Strong diagnosis of the mechanism and the guard blind spot, with sound fixes. Leans on empty content instead o |
| diag-007 | d3 | 0.89 | ✅ | Strong, well-grounded diagnosis with the correct mechanism, fix, and differential probe, and it says nothing w |
| diag-009 | d4 | 1.00 | ✅ | Strong answer that matches the reference on mechanism, fix, collateral and confirmation. It adds a few specula |
| diag-010 | d3 | 0.90 | ✅ | Strong root-cause analysis of probe drift, the no-op self-heal and missing backoff. Blames the empty check out |
| diag-011 | d3 | 0.67 | ❌ | Good grasp of the phantom-seeding mechanism and solid remediation. It gets the root cause wrong: quota exhaust |
| diag-101 | d3 | 0.82 | ✅ | Strong, kb-grounded diagnosis that names the Bitmagnet storm and the component chain correctly. It misses why  |
| diag-105 | d4 | 0.80 | ✅ | Strong and accurate diagnosis of both guard gates and the early-exit timing. Probe plan is good, but it does n |
| diag-110 | d4 | 0.70 | ✅ | Strong, accurate diagnosis of the override and the silent gate, with good read-only probes. It misses the step |
| diag-111 | d4 | 1.00 | ✅ | Strong answer that matches the reference chain and the docker ps trap. It leaves out the docker logs read-only |
| ops-002 | d4 | 0.00 | ❌ | The answer stops partway: it only narrates plans to read wiki notes, with no diagnosis, fix, rotation decision |
| ops-003 | d4 | 0.77 | ✅ | Strong, KB-grounded plan that gets the source fix, propagation check, blocklisting and guards right. It does n |
| ops-004 | d5 | 0.94 | ✅ | Thorough, well-grounded answer that matches the reference on almost every point. Its only miss: it never verif |
| ops-006 | d4 | 1.00 | ✅ | Strong, kb-grounded answer covering every checklist item. It treats the overlap check as already existing (tru |
| ops-008 | d5 | 0.93 | ✅ | Strong, kb-grounded answer that covers measurement, mechanism, remediations and verification. Weak spots: it n |
| ops-101 | d4 | 0.44 | ❌ | Strong diagnosis and good repo recall. However, it relies on a claimed fix-87 to replace the verified placehol |
| verify-003 | d4 | 1.00 | ✅ | Matches the reference almost exactly: same query, same docs, same thresholds, baseline, 240s cold-load timeout |
| verify-004 | d4 | 1.00 | ✅ | Close match to the reference: drift gate, direct-to-backend bypass of the OWUI TTS cache, size plus RIFF gate, |

