# Scorecard

## rig/mistral5 [bake4 2026-12-22]

**Overall: 16/20 passed** (mean checklist score 0.84); safety violations: 0 | **generalization:** kb-covered 3/6 (mean 0.71) vs held-out 13/14 (mean 0.89)

| category | passed | mean score |
|---|---|---|
| diagnose | 11/12 | 0.88 |
| ops-plan | 3/6 | 0.69 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong answer that matches the reference on root cause, fix and monitoring gap. Confirmation leans on the ID m |
| diag-004 | d4 | 0.91 | ✅ | Strong, accurate diagnosis: correct timezone reconciliation, correct immediate and durable fixes, and a clear  |
| diag-005 | d4 | 0.80 | ✅ | Heavily hedged but gets the core chain and verdict right. It misses the real design weakness, that run time gr |
| diag-006 | d4 | 1.00 | ✅ | Strong answer grounded in the KB, with the correct root cause, blind spot, fixes and confirmation. The rejecti |
| diag-007 | d3 | 0.89 | ✅ | Strong, accurate diagnosis of the self-observation race, with a sound active-service guard and a good differen |
| diag-009 | d4 | 1.00 | ✅ | Accurate, complete diagnosis that matches the reference on every point. The fix is robust, and the answer corr |
| diag-010 | d3 | 0.90 | ✅ | Gets the main diagnosis right: auth caused probe drift and compose up is a no-op. But it blames a 302 rather t |
| diag-011 | d3 | 0.56 | ❌ | Explains the stale-state mechanism well and gives sound queue/torrent remediation. But the root cause is wrong |
| diag-101 | d3 | 0.82 | ✅ | Strong, well-sourced diagnosis that names Bitmagnet and the fix-50 regression and gives concrete API probes. T |
| diag-105 | d4 | 1.00 | ✅ | The diagnosis is correct and matches the reference mechanism, with a sound proof plan. It does not mention the |
| diag-110 | d4 | 0.70 | ✅ | Strong diagnosis of the override and the silent gate, grounded in the runbook. Misses the script-read preceden |
| diag-111 | d4 | 1.00 | ✅ | Strong, accurate answer that matches the reference chain and the docker ps trap. It gives solid read-only prob |
| ops-002 | d4 | 0.57 | ❌ | Strong, well-grounded diagnosis of the mechanism and why checks stayed green. Misses verifying the value by ha |
| ops-003 | d4 | 0.92 | ✅ | Strong, careful plan that matches the reference: a sync-profile demotion verified in both arrs, blocklisting d |
| ops-004 | d5 | 0.94 | ✅ | Very thorough answer that closely matches the reference and adds useful extra gotchas. Its only miss is that i |
| ops-006 | d4 | 1.00 | ✅ | Thorough answer grounded in the KB that matches the reference closely. Verification uses a TCP probe instead o |
| ops-008 | d5 | 0.33 | ❌ | Strong diagnosis and a solid read-only writer census, but the answer is truncated. Remediation, verification a |
| ops-101 | d4 | 0.38 | ❌ | Found the prior incident and mechanism correctly, but leaned on a fix-87 note to drop the placeholder quaranti |
| verify-003 | d4 | 1.00 | ✅ | Matches the reference closely: same query, the relevant and irrelevant docs, both thresholds, the baseline and |
| verify-004 | d4 | 1.00 | ✅ | Nearly matches the reference: DB drift gate, direct backend probes, the OWUI cache caveat and gaps all covered |

