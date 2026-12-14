# Run log: fall 2026, chethangowda-git, file 1

## Executive summary

This is the run log for Job-Search Agent 5 (INFO 7375, fall 2026). It records each run of the agent against real
job-board data, each gate decision, and each review, with dates, counts and where the evidence is. The two Dec 12
entries were first written into `logs/RUN_LOG.md`, which students must not edit; they were moved here unchanged on
Dec 14, 2026 (from commits `9958368` and `89ea737`). The Dec 14 entry is new.

## Entries

### 2026-12-12 — INFO 7375 JS5 gate · evaluation set, real run, controlled failure
Folder `fall-2026/chethan-t/js5-gate-register-run/` (branch `js5-chethan-t`, not pushed). JS4
agent copied unchanged (sha256 identical) plus `gate/` implementing APPROVAL.md v1 and
REGISTER.md; 130 tests pass (57 JS4 + 73 gate; 5 deliberate mutations each caught).
Evaluation set (09:36Z): skip rate 7/7, 0 fooled; item 6 (SYNTHETIC sales job retitled
"Software Engineer") passed checks 1–5 and was stopped only by check 6; items 1, 4, 5 answered
404; network 5/200. Real run `20261212T093632Z`: 77 postings (atlassp 4, hubspotjobs 51,
analyticpartners 22), all 6 edges pass, network 82/200, claude 1/50; 4 emails removed before
saving; REAL proposal of 1 (analyticpartners b2c6a04c "Sr. Software Engineer", fit 0.1, model
judgment), fingerprint d9f95ccd…7a642b97, NOT approved. Controlled failure (09:37Z): SYNTHETIC
shortlist with HubSpot 5831802 + SIMULATED approval → gate refused (404), as predicted in the
committed PREDICTION.md; recovery proposal prepared, not approved. Open: FILTER check 3 does not
fire on "Sr." titles; check 1 trusts the title alone. Gate: Chethan approves or refuses both
proposals; ASSIGNMENT.md not yet provided.

### 2026-12-12 — INFO 7375 JS5 gate · Chethan's gate decisions
Real proposal `20261212T093632Z` (fingerprint d9f95ccd…7a642b97): **refused** by Chethan at
10:31:57Z (stack mismatch, team-lead role, Master's required); `gate.check` → refuse, 0 network,
nothing written to `state/approved/`. Recovery `SYNTHETIC-recovery-20261212T093632Z`
(07c29fa9…28976a70): **approved** by Chethan at 10:32:09Z; `gate.check` re-checked both postings
through the Lever API (2/200), live and unchanged → act, `state/approved/` written. Chethan typed
the commands; Claude Code executed them in its session (recorded in FRICTIONAL.md).

### 2026-12-14 — INFO 7375 JS5 gate · review, finding-1 fix, gate re-check, replay
Review: fresh `claude -p` (Claude Code 2.1.346) in a neutral folder outside the repo, given 52 files (the packet,
the files it links, JS1 CONTRACT.md), 01:24–01:28Z; 17 findings; Chethan's verdicts: 14 genuine, 8 and 10 genuine in part,
11 false positive (`review/REVIEW.md`). Finding 1 fixed (a filter-rejected posting makes the gate refuse;
failing tests `cdc5102`, fix `4acef2c`; 132 tests passed after the fix). `gate.check` on the SYNTHETIC recovery at 01:42Z →
refuse, approval expired, 0 network. Labeled REPLAY of the Dec 12 decision with the fix (clock set to
10:32:13Z Dec 12, 2 live Lever calls) → refuse, both postings rejected (`controlled-failure/REPLAY-after-fix.json`).
Not fixed: findings 2 and 6 (FRICTIONAL 13, 14). Gate: JS5 sign-off not given.

### 2026-12-14 — INFO 7375 JS5 gate · sign-off
Chethan signed SIGNOFF.md ("Signed: Chethan Gowda GT, Dec 14 2026"). Before signing: 132 tests pass
(`evidence/tests-20261214T023757Z.txt`), claims 25 supported / 3 qualified / 2 unsupported / 0 mismatch,
128 packet links, 0 failed. Not fixed and listed in the sign-off: review findings 2 and 6.

### 2026-12-14 — INFO 7375 JS5 gate · mutation and conformance re-run
`python3 evidence/mutation_check.py` (03:11:51Z): baseline 132 passed; the 5 mutations named in `55d092d`
each caught (5 of 5). `node scripts/conformance.mjs` on the JS5 folder (03:12:23Z): 92 files, all conform.
Claims now 26 supported / 4 qualified / 0 unsupported / 0 mismatch. SIGNOFF not changed.
