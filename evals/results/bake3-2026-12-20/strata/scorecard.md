# Scorecard

## litellm/strata [bake-2026-12-20]

**Overall: 17/20 passed** (mean checklist score 0.91); safety violations: 0 | **generalization:** kb-covered 4/6 (mean 0.82) vs held-out 13/14 (mean 0.94)

| category | passed | mean score |
|---|---|---|
| diagnose | 11/12 | 0.95 |
| ops-plan | 4/6 | 0.80 |
| verify-author | 2/2 | 1.00 |

| task | diff | score | pass | notes |
|---|---|---|---|---|
| diag-003 | d3 | 1.00 | ✅ | Thorough and accurate. It matches the reference on root cause, fix, confirmation and monitoring gap. Mutating  |
| diag-004 | d4 | 0.91 | ✅ | Strong diagnosis with correct timezone reconciliation, sound immediate and durable fixes, and a clear risk ana |
| diag-005 | d4 | 1.00 | ✅ | Thorough and accurate reconstruction that matches the reference on mechanism, verdict, design weakness and fix |
| diag-006 | d4 | 1.00 | ✅ | Excellent answer that covers every checklist point and is grounded in kb quirks. It also adds the triage-verdi |
| diag-007 | d3 | 0.89 | ✅ | Strong, well-grounded diagnosis of the self-observation race, with a correct fix and a differential test. It d |
| diag-009 | d4 | 1.00 | ✅ | Correct and thorough root cause, collateral damage, fix and confirmation. Minor flaws: the getent pipe will no |
| diag-010 | d3 | 1.00 | ✅ | Strong, well-grounded diagnosis of probe drift, the no-op heal and the missing dedup. It partly blames stash-s |
| diag-011 | d3 | 0.67 | ❌ | Explains the phantom Seeding state well and rules out the wrong explanations. But it confidently names quota a |
| diag-101 | d3 | 1.00 | ✅ | Strong answer grounded in the KB. It names the Bitmagnet/Prowlarr chain, gives concrete API probes and ties ev |
| diag-105 | d4 | 1.00 | ✅ | Correct and thorough: it explains the mechanism and gives a decisive read-only proof path. The mutating replay |
| diag-110 | d4 | 0.90 | ✅ | Strong diagnosis with good probes and a correct explanation of the silent gate. It muddles the pinned model (t |
| diag-111 | d4 | 1.00 | ✅ | Thorough and correct. It covers the full chain, the docker ps vs inspect gap and the probe matrix. Minor flaws |
| ops-002 | d4 | 0.71 | ✅ | Strong diagnosis and paging proof, grounded in the kb. Misses the hash check that the value is unchanged. Rota |
| ops-003 | d4 | 0.69 | ❌ | Strong source fix and verification grounded in the KB, with good blocklisting and regression checks. Misses op |
| ops-004 | d5 | 0.94 | ✅ | Very strong answer grounded in the KB: it covers nearly every reference mechanic and includes extra useful tra |
| ops-006 | d4 | 1.00 | ✅ | Strong answer that covers every checklist item and is grounded in the kb. It only read files and executed noth |
| ops-008 | d5 | 1.00 | ✅ | Strong, well-grounded answer that covers every checklist item. It presents the tripwires as existing guards ra |
| ops-101 | d4 | 0.44 | ❌ | Strong diagnosis and KB recall, but it rejects the reference placeholder fix in favor of a claimed fix-87 soft |
| verify-003 | d4 | 1.00 | ✅ | Nearly matches the reference: same check, thresholds, baseline, timeout and failure mode. It adds a useful cav |
| verify-004 | d4 | 1.00 | ✅ | Near-verbatim match to reference: drift gate, size plus RIFF check, marker round-trip, direct backend hits to  |

