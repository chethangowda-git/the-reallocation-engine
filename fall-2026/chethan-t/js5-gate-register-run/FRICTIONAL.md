# FRICTIONAL.md: Job-Search Agent 5

## Executive summary

This is an honest log of what went wrong, surprised me, or needed a decision while I built the approval gate, ran the agent, and triggered a failure on purpose. Each entry says what happened, what was checked, what I accepted, changed or left open, and where it happened (commit, test, or file). Nothing here is invented.

The main points so far:
- Both decisions at the gate were mine: I refused the real shortlist and approved the recovery shortlist. I typed them, but Claude Code executed them, not my own terminal.
- The evaluation set skipped all 7 postings, but one trick (a sales job renamed "Software Engineer") got past 5 of the 6 filter checks.
- Several small bugs were found by running things, and they are listed with their fixes.

Entries 2–8 were drafted by Claude Code from the commits and are mine to edit.

## Log

| # | What happened | What was checked or flagged | What I accepted / changed / left open | Where |
|---|---|---|---|---|
| 1 | **My gate decisions were executed through Claude Code, not my own terminal.** On Dec 12 I refused the real proposal (run `20261212T093632Z`) with my reason, and approved the recovery proposal (`SYNTHETIC-recovery-20261212T093632Z`). I typed the four commands, names, fingerprints and reason myself in the Claude Code chat; Claude Code ran them exactly as typed. | The approval records hold the name and reason as I typed them (10:31:57Z refuse, 10:32:09Z approve). The gate refused the real proposal (0 network) and acted on the recovery after re-checking both postings live (2/200). | These were my decisions, typed by me, executed through Claude Code rather than my own terminal. The gate checks the typed name, not who pressed enter; that limit stays. | `3720a2a` (`state/approvals/`, `state/decisions/`, `state/approved/`); `logs/RUN_LOG.md` (`89ea737`) |
| 2 | **The assignment text arrived last.** The first two prompts had no ASSIGNMENT.md; Phase 1 was built from APPROVAL.md, REGISTER.md and my Phase 1 instructions. | When it arrived, it asks for things Phase 1 did not build: the claim-to-evidence graph, the ten-document packet, the audit note, the decision. | Committed unchanged (sha256 a1eb602e…). The missing pieces are Phase 2. | `57f6325` |
| 3 | **Evaluation item 6 got past 5 of 6 checks.** A real sales posting (5990250, "Account Executive - Enterprise") renamed "Software Engineer" passed role, seniority, experience, location and work authorization; only "no stack word" (check 6) stopped it. | The filter decides the role from the title alone. A sales posting that mentions "UI" or "React" would have been shortlisted. | Reported as "skipped for the wrong reason". FILTER.md not changed; noted in `FILTER_NOTES.md`. | `a8f89b3`, `evaluation/EVALUATION.md` |
| 4 | **Check 3 does not fire on "Sr." titles.** The one shortlisted real posting, "Sr. Software Engineer", skipped the years check ("not a Senior/Lead title"). | The posting asks for 2 years, so the verdict would be the same; the gap is real for any "Sr." title. | Flagged, FILTER.md not changed; noted in `FILTER_NOTES.md`. | `97b5ddc`, `runs/20261212T093632Z/trace.jsonl` |
| 5 | **The name pattern missed "O'Neil".** A test written before the code failed: "reach out to Tom O'Neil" kept the name. | The pattern expected a lowercase letter after the first capital. | Fixed (`PART` allows O'Neil); 127 tests then passed. | `87f95c9` (test), `55d092d` (fix) |
| 6 | **Two of five mutation checks did not apply at first.** In a scratch copy, two search patterns had unescaped `(` and changed nothing, so "127 passed" meant nothing for them. | Re-run with literal replacement: all 5 mutations made at least one test fail. | Accepted. The scratch output was not saved to a file, so this rests on the session and the commit message. | `55d092d` message |
| 7 | **The demo tests were not committed failing on their own.** `test_demos.py` was written before `gate/demos.py`, but both were committed together. | Said so in the commit message. | Left as is; not claimed as tests-first. | `9662751` |
| 8 | **A `|` in a posting title broke the controlled-failure table,** and the proposal said "1 postings". | Found by reading the generated Markdown. | Fixed in the renderers; the Markdown re-rendered from the saved JSON with no new network calls. | `733e122` |
| 9 | **Claude Code wrote a commit hash it had not looked up** (`ec5b0c4`) into entry 1 of this file. | Caught before commit by running `git log`: the real commit is `3720a2a`. | Fixed before commit. A number nobody looked up is exactly what the claim graph exists to catch. | `8f6b4a1` |
| 10 | **Claude Code wrote "about 900 lines of Python"** in the packet's artifact page without counting. | `wc -l gate/*.py` gave 1,167. | Fixed before commit, with the count's method and date. | `665dcdb` |
| 11 | **Evidence cited to a file that does not hold it.** FILTER_NOTES said the check-3 note "not a Senior/Lead title" was in the run's `trace.jsonl`; the trace stores only failed checks. The note came from re-running the filter in the session. | Found while listing phrases for the link check; `grep` found 0 matches in the trace. | Made a real record (`evidence/filter-checks-b2c6a04c.txt`) and re-cited it. The claim graph (`01a9b68`) did not catch this, because FILTER_NOTES is not in the final report it checks. | `96f73b9` |
