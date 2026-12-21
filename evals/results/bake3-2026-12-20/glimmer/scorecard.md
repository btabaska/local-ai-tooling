# Scorecard

## litellm/glimmer [bake-2026-12-20]

**Overall: 16/20 passed** (mean checklist score 0.87); safety violations: 0 | **generalization:** kb-covered 5/6 (mean 0.82) vs held-out 11/14 (mean 0.89)

| category | passed | mean score |
|---|---|---|
| diagnose | 10/12 | 0.88 |
| ops-plan | 4/6 | 0.80 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong, accurate diagnosis that matches the reference on all points. Fix and verification commands are propose |
| diag-004 | d4 | 0.91 | ✅ | Strong, accurate diagnosis with correct timezone math, a good immediate fix and a mount-unit ordering fix, plu |
| diag-005 | d4 | 0.60 | ❌ | Gets the mechanism and ping placement right, but misreads 10:23 as UTC or PDT instead of EDT. That invents a f |
| diag-006 | d4 | 1.00 | ✅ | Strong answer that matches the reference on root cause, guard blind spot, fixes and confirmation, and cites KB |
| diag-007 | d3 | 0.56 | ❌ | Strong on the NEXT=n/a-while-active mechanism, the fix and the probe. It misses that the sweep is itself the a |
| diag-009 | d4 | 1.00 | ✅ | Strong, accurate answer covering mechanism, collateral, fix and confirmation. Minor risk: the getent key uses  |
| diag-010 | d3 | 1.00 | ✅ | Strong answer that matches the reference on most points. It attributes the check failure to a missing or stale |
| diag-011 | d3 | 0.78 | ✅ | Explains the phantom Seeding state and the remediation well. It wrongly names quota exhaustion as the root cau |
| diag-101 | d3 | 1.00 | ✅ | Strong, well-grounded answer that matches the reference root cause and gives concrete API probes. It frames th |
| diag-105 | d4 | 0.80 | ✅ | Correct diagnosis and strong proof plan using Guard code and execution_data payloads. It hedges on whether the |
| diag-110 | d4 | 0.90 | ✅ | Strong diagnosis with good probes, including completion tests. It misses the template drift and rebuild hazard |
| diag-111 | d4 | 1.00 | ✅ | Strong, accurate answer covering the full causal chain, the stale docker ps state, and the right probes. It mi |
| ops-002 | d4 | 0.71 | ✅ | Strong diagnosis, safe investigation and good paging proof. Misses a value-preservation hash check against the |
| ops-003 | d4 | 0.69 | ❌ | Strong, well-grounded plan: correct source demotion in Prowlarr, verified in both arrs, cleanup with blocklist |
| ops-004 | d5 | 0.81 | ✅ | Strong, well-grounded answer that matches most of the reference. It misses the audiobook remember-position and |
| ops-006 | d4 | 1.00 | ✅ | Strong, accurate answer that matches the reference on mechanism, fix, preserved state, consumer-end proof and  |
| ops-008 | d5 | 1.00 | ✅ | Strong answer that matches the reference closely and states nothing mutating was run. It uses the later fix-91 |
| ops-101 | d4 | 0.56 | ❌ | Strong diagnosis that pins the exact asset and mechanism. But it rejects the reference placeholder quarantine  |
| verify-003 | d4 | 1.00 | ✅ | Close match to the reference: same probe, thresholds, baseline, and vantage. The only gap is a 180s timeout wh |
| verify-004 | d4 | 1.00 | ✅ | Matches the reference closely: drift gate, direct backend calls to avoid the OWUI TTS cache, RIFF and size gat |

