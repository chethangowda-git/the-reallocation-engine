# SIGNOFF — Job-Search Agent 3

## Executive summary

This is the sign-off for JS3: a job filter, a scorer, and a small tool server for the
fictional job seeker Arjun Mehta. It lists what was checked, how, what was not
checked, and what is not being claimed. It ends with a blank line where Chethan
either signs or withholds his signature.

The short version: the filter does what its written rules say, and the tests prove
they would catch the named wrong versions. But the filter kept none of the 163
postings, and the scorer was measured on only 1 relevant example. So this work shows
the machinery is built and honest about its limits. It does not show that it finds
good jobs.

*Drafted by Claude from the session record. Chethan reviews, edits, and signs or
withholds. The section headings follow the brief in `JS3_PROMPT.md`; `ASSIGNMENT.md`
was never provided, so the exact assignment format could not be checked.*

## Checked

80 tests, all passing (`python3 -m pytest -q` → `80 passed`):

- **The three wrong versions in FILTER.md.** Each guarantee is asserted to hold on the
  real filter and to fail with the wrong version patched in:
  - W1, substring matching: `test_w1_real_filter_matches_whole_words_only`, `test_w1_substring_version_is_caught`
  - W2, silence as support: `test_w2_real_filter_says_i_cannot_tell_on_silence`, `test_w2_silence_as_support_version_is_caught`, `test_w2_keyword_alone_is_not_support`, `test_w2_supported_needs_a_quoted_sentence`
  - W3, ranking by repeats: `test_w3_real_ranking_counts_each_topic_word_once`, `test_w3_count_repeats_version_is_caught`, `test_w3_rank_includes_only_relevant_postings`
- **Missing fields and board failures:** `test_missing_fields_go_to_cannot_tell`,
  `test_missing_fields_ignored_version_is_caught`, `test_remote_with_no_country_is_cannot_tell`,
  `test_board_failure_reported_and_run_continues`, `test_failure_as_empty_board_version_is_caught`,
  `test_transport_error_is_not_collected`, `test_empty_board_is_collected_not_failed`,
  `test_latest_raw_file_is_used_and_lookalike_board_names_ignored`
- **Rule changes made after measuring:** `test_not_able_to_sponsor_is_contradicted_never_supported`
  and `test_support_first_with_able_to_sponsor_version_is_caught` (v1.2);
  `test_check5_phrase_in_lever_additionalplain_is_caught` and
  `test_lever_mapping_without_additional_version_is_caught` (v1.2);
  `test_not_eligible_for_visa_sponsorship_fails_check5` and `test_v12_phrase_list_version_is_caught` (v1.3)
- **HTML and field mapping:** `test_html_is_stripped_before_matching`, `test_unstripped_html_version_is_caught`,
  `test_greenhouse_mapping`, `test_lever_mapping_uses_text_location_descriptionplain_lists_and_additional`
- **Each of the six checks:** `test_check1_role` (9 cases), `test_check2_seniority` (4),
  `test_check3_experience` (6), `test_check4_location` (10), `test_check5_each_phrase_fails` (10),
  `test_check5_silent_passes`, `test_all_checks_run_and_every_failure_is_recorded`,
  `test_exactly_one_failed_check_is_recorded_as_one`, `test_relevant_when_all_six_pass`
- **The tool server:** `test_handshake_list_and_call`, `test_unscored_posting_has_null_score_and_says_why`,
  `test_unknown_posting_is_a_tool_error_not_a_protocol_error`, `test_bad_tool_calls_are_invalid_params` (4),
  `test_protocol_errors`, `test_unsupported_protocol_version_gets_servers_newest`,
  `test_transcript_logs_every_line_both_directions_unedited`

Beyond the tests:

- **Filter on real data.** It ran on 163 postings collected 2026-11-26 (`results.json`). Each FILTER.md change was re-run and compared posting by posting (`601f697`, `e985c2b`).
- **Reject audit.** Chethan checked 31 rejects by hand and agreed with all 31 (`2461157`). See `audit/AUDIT.md`.
- **Scorer.** It was measured on the 20 heldout labels, with a repeat run for noise. See `score/SCORE.md`.
- **Server in a real session.** Claude Code used the server for real: `server/transcripts/20261126T165244Z-59038.jsonl`.
- **Both servers evaluated.** Each was tested with the same driver and cases. See `server/EVALUATION.md`.
- **Conformance.** `node scripts/conformance.mjs` passed on the JS3 JSON files and on the whole repo.

## How

- **Tests first.** Failing tests were committed before each implementation (`69cb6f0` → `15dcc6c`; `f241e8c` → `8a828c0`; `6d7bc82` → `47e137a`).
- **Proving each test catches its wrong version.** Every wrong version lives in `tests/wrong_versions.py` and is patched into `filter.py` with `monkeypatch`. The same `*_holds()` check must be True on the real code and False on the wrong one.
- **Sheets.** They were drawn with fixed seeds (7375 for the audit, 7376 for the labels), recorded in `audit/sampling.json` and `labels/split.json`. Chethan filled them in Numbers. They were exported to CSV and checked for blanks, allowed values, and unchanged filter columns before commit.
- **Scorer configurations.** All were committed before any heldout run (`de80c58`). Claude calls were isolated: neutral folder, no tools, no MCP servers, no settings, no session saved.
- **Server evaluation.** It used one driver (`server/eval/drive.py`). The fetch server ran in an isolated `uvx` environment with `--no-readability-js`, so npm was never run. A localhost decoy file checked the private-address guard, and its access log showed no request from the fetch server.

## Not checked

- **The repo's Claude Code hooks did not run until 2026-11-26.** `archive-guard.sh` (the no-delete rule) and `conformance-check.sh` (the Stop hook) were not executable until `chmod +x` on 2026-11-26, after commit `0158a22`. Nothing enforced them automatically during the build up to then. The mode change itself is not committed.
- **The collector has no retries.** `collector/collect.py` makes one attempt per board. A transient error would mark a board "not collected" with no second try. That path is tested only with fake data, never against a real failure.
- **The audit sample is 30 random rejects.** Zero errors in 30 bounds the wrong-rejection rate at about 10% (95%, rule of three), not at zero. Rare failure types, such as false friends and phrase-list gaps, are mostly invisible at this size.
- **Nothing about kept postings.** 0 were kept, so no kept sample exists. How often the filter wrongly keeps a posting is untested.
- **Run-to-run noise beyond one repeat.** The baseline was repeated once. Every other scorer configuration ran once, and Claude's answers vary between runs.
- **The fetch server's default configuration.** Only runs with `--no-readability-js` (and one with `--allowed-hosts`) were tested. Its 5 MiB cap, encodings, proxy path, and Node.js/npm path were not tested.
- **The server's network-free claim.** It was checked statically, from its imports, not with a runtime network trace.
- **The shortlist claim labels.** They are Claude's drafts, and Chethan's review is pending.
- **Sponsorship records outside the posting text**, such as DOL H-1B filings. They were not used.
- **The stated reason for adding Lever `additionalPlain`** (sponsorship statements live there). This sample does not show it.

## Not claiming

- That the filter finds jobs worth Arjun's time. It kept 0 of 163, and Chethan labeled 1 rejected posting relevant (`audit/AUDIT.md`).
- That any scorer configuration is better than another. With 1 relevant heldout posting, the one improvement (C2, "all 20 right") is a single posting moving by about the size of the noise.
- That the scorer was fitted or trained on Chethan's labels. Nothing was fitted, and the dev split has no relevant posting.
- That the server fully implements the protocol versions it agrees to. It reports bad arguments as -32602, where the 2025-11-25 spec puts them under `isError` results, and `test_bad_tool_calls_are_invalid_params` currently locks that behavior in. It also does not enforce the handshake.
- That the fetch server is safe in configurations other than the ones tested.
- That anything learned or was trained. Persistence across sessions here is files being re-read (`score/SCORE.md`).

## Driver's seat

| Claude does | Chethan does |
|---|---|
| Fetches the boards, parses fields, strips HTML | Wrote FILTER.md and decides every change to it (v1.1, v1.2, v1.3) |
| Implements and tests the filter exactly as written; flags rules that look wrong instead of changing them | Decides whether a flagged rule is wrong (for example, "able to sponsor", "engineer" alone, "not eligible for visa sponsorship") |
| Draws fixed-seed samples and builds blank sheets | Fills in every audit verdict and relevance label |
| Computes error rates, intervals, and confusion counts; measures each change | Decides which scorer configuration to keep, if any |
| Drafts claim labels, reports, README, sign-off | Reviews the drafts, adds FRICTIONAL entries only he knows |
| Tests both tool servers and lists what a client may not assume | Makes both trust decisions |
| — | Signs or withholds this sign-off |

**Why judging whether a posting is worth his time stays with Chethan.** The filter can
check that a title says "software engineer". Claude can check that a sentence says
"5+ years". Neither can know what this job search is for: which trade-offs between
seniority, location, sponsorship risk, and interest are worth an application, and
what an application costs. The data shows the gap. Chethan's labels marked as
relevant a posting that the rules rejected and that Claude scored low: 8208410, fit
0.12–0.30. The judgment also cuts the other way: he corrected his own label on
8112940 after checking it against Arjun's rules. That correction was his to make.
Whether a posting is useful is an experiential judgment about his own goals. It
is not a conformance check, so a machine that passes every test still cannot make it.

## Sign-off

Signed or withheld:
