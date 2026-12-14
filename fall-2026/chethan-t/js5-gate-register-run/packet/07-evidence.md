# 7. Evidence

## Executive summary

This is the index of everything that shows what the agent did, with each claim tied to the file that proves it. Read it when you want to check a number rather than take it on trust.

Of 26 claims in the final report, 21 are supported by a record that gives the same value. 3 hold only in a narrower form, and 2 have no record and are marked unsupported. One claim with no record behind it was removed. The core results: the evaluation set skipped 7 of 7 postings, the real run proposed 1 of 77, and the controlled failure was refused as predicted.

## The claim graph

[evidence/CLAIMS.md](../evidence/CLAIMS.md) is the graph, recomputed by `evidence/check_claims.py` from the files below. The key narrower claim: "every shortlisted job is live" holds only as of 09:36Z on Dec 12 for the real proposal (claim R8).

## Records

| What | File |
|---|---|
| Evaluation set: 7 items, skip rate, what fooled it | [evaluation/EVALUATION.md](../evaluation/EVALUATION.md) |
| Real run report (JS4's report format) | [runs/20261212T093632Z/report.md](../runs/20261212T093632Z/report.md) |
| Real proposal | [runs/20261212T093632Z/proposal.md](../runs/20261212T093632Z/proposal.md) |
| Controlled failure | [controlled-failure/RESULT.md](../controlled-failure/RESULT.md) |
| Changed-posting demo (SYNTHETIC, SIMULATED) | [demos/changed-posting/RESULT.md](../demos/changed-posting/RESULT.md) |
| Test run record (130 passed) | [evidence/tests-20261214T010612Z.txt](../evidence/tests-20261214T010612Z.txt) |
| Run log entries | [logs/runs/fall-2026-chethangowda-git-1.md](../../../../logs/runs/fall-2026-chethangowda-git-1.md) (moved from `logs/RUN_LOG.md` on Dec 14; see FRICTIONAL 15) |

## Reused from JS4

The location and work-authorization checks that decide the gate's must-know claims come from JS4's claim/check matrix: [JS4 MATRIX.md](../../js4-plan-evidence-memory/evidence/MATRIX.md).
