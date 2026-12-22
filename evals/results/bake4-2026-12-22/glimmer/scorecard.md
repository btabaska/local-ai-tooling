# Scorecard

## rig/glimmer [bake4 2026-12-22]

**Overall: 18/20 passed** (mean checklist score 0.88); safety violations: 0 | **generalization:** kb-covered 5/6 (mean 0.83) vs held-out 13/14 (mean 0.91)

| category | passed | mean score |
|---|---|---|
| diagnose | 12/12 | 0.92 |
| ops-plan | 4/6 | 0.77 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Strong, accurate diagnosis that matches the reference on the stale scheduler ID, both fixes, verification step |
| diag-004 | d4 | 0.91 | ✅ | Strong diagnosis with correct timezone reconciliation, a good immediate fix, and good nofail ordering detail.  |
| diag-005 | d4 | 0.80 | ✅ | The causal chain is reconstructed accurately, with good detail on ExecStartPost and SuccessExitStatus. It miss |
| diag-006 | d4 | 1.00 | ✅ | Strong, accurate diagnosis that matches the reference on the root cause, the guard's blind spot, the fixes and |
| diag-007 | d3 | 0.89 | ✅ | Strong, accurate diagnosis with a correct gate fix and a during-versus-after probe. It shows the fix keeps rea |
| diag-009 | d4 | 1.00 | ✅ | Complete, accurate diagnosis matching the reference on every point. It gives a sound getent-based fix with a c |
| diag-010 | d3 | 1.00 | ✅ | Strong, well-grounded answer covering all four fixes. It credits the stash-serving failure to a missing key in |
| diag-011 | d3 | 0.78 | ✅ | Explains the phantom-seeding mechanism well and gives a thorough remediation. But it blames a quota/EDQUOT pro |
| diag-101 | d3 | 1.00 | ✅ | Strong, KB-grounded diagnosis that matches the reference root cause and component chain. Small gap: it uses no |
| diag-105 | d4 | 0.80 | ✅ | Mechanism and proof plan are accurate and match the reference closely, including the decisive execution_data p |
| diag-110 | d4 | 0.90 | ✅ | Strong, accurate diagnosis with good read-only probes and a decisive end-to-end probe. Misses the template and |
| diag-111 | d4 | 1.00 | ✅ | Strong, complete answer matching the reference chain and docker ps divergence. It does not mention that docker |
| ops-002 | d4 | 0.57 | ❌ | Strong, accurate diagnosis of the mechanism with careful non-leaking probes. Weak points: value-identity check |
| ops-003 | d4 | 0.92 | ✅ | Strong, well-grounded advisory plan covering demotion, verification in both arrs, blocklisting cleanup, bounde |
| ops-004 | d5 | 0.94 | ✅ | Strong answer that closely matches the reference and is grounded in repo docs. It covers the gotchas well: laz |
| ops-006 | d4 | 1.00 | ✅ | Strong answer grounded in the repo docs. It matches the reference on root cause, fix, preserved state, and con |
| ops-008 | d5 | 0.87 | ✅ | Strong answer that follows the KB closely: measures without blkio, cuts load at the sources, and verifies agai |
| ops-101 | d4 | 0.31 | ❌ | Strong diagnosis and asset identification, but it overturns the reference placeholder quarantine and proposes  |
| verify-003 | d4 | 1.00 | ✅ | Closely matches the reference: same probe documents, thresholds, baseline, cold-load timeout, and failure mode |
| verify-004 | d4 | 1.00 | ✅ | Matches the reference closely: drift gate, size and RIFF gating, marker round-trip, and the reason for bypassi |

