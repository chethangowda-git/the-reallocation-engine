# Rule changes after measuring

## Executive summary

This page records every change to the job filter's rules that was decided after
the filter had been run on real postings, and every change that was considered and
turned down. For each one it gives the decision, who made it, the reason, and what
the data actually showed.

Read it to see why the filter's rules are what they are, and how much each change
mattered. Three decisions were made. One phrase was removed from the list that
counts as evidence of visa sponsorship, because it also matches "not able to
sponsor". One extra text field was added to one job board's descriptions. One
proposed widening of the job-title rule was rejected, because it would let
sales-engineer roles through the title check.

On the 163 postings collected on 26 November 2026, none of these changes altered
a single result: the same 0 postings were kept and the same 163 rejected. The
changes protect against cases this sample does not contain.

## Record

- Filter version: FILTER.md v1.1 -> v1.2 (commit `01393c9`)
- Code: `filter.py` updated in `8a828c0`; tests in `f241e8c` (66 pass)
- Data: the 2026-11-26T03:43:43Z collection, 163 postings (ATLAS SP 0, HubSpot 141, Analytic Partners 22)
- Re-run: `601f697`. Compared posting by posting with the v1.1 run (`2307ae0`):
  0 differences in verdict, failed checks, or matched words. The audit and label
  sheets are unchanged.
- Decisions: Chethan. Measurements: Claude (read-only scripts over `jobs/raw/` and `results.json`).

| Change | Status | Decided by |
|---|---|---|
| "able to sponsor" as a support phrase for "sponsors visas" | **CUT** | Chethan |
| Lever `additionalPlain` in the description | **ADDED** | Chethan |
| "engineer" alone as a role word (check 1) | **REJECTED** | Chethan |

The years-of-experience parsing (check 3) and the "Remote with no country" rule
(check 4) were Claude's interpretations in v1.1. Chethan approved them unchanged
and v1.2 writes them into FILTER.md. That is a change of status, not of behavior.

## CUT: "able to sponsor" from the "sponsors visas" support phrases

**Reason (Chethan):** "able to sponsor" matches inside "not able to sponsor". It is a false friend.

**Evidence:**

- Under whole-word matching, "able to sponsor" does match inside "We are not able
  to sponsor visas": "not" is a separate word, so nothing blocks the match. (Inside
  "unable to sponsor" it does not match, because "un" is joined to "able".)
- In the v1.1 code a contradiction was already checked before support, so "not able
  to sponsor" was labeled *contradicted*, not *supported*. The phrase was a latent
  risk: any version that checked support first would have read a refusal as support.
  The wrong version `label_claim_support_first` in `tests/wrong_versions.py` shows this.
  `test_support_first_with_able_to_sponsor_version_is_caught` catches it.
- 0 of 163 postings contain "able to sponsor" anywhere, so the cut changed no result here.
- Side effect: a sentence like "We are able to sponsor visas" is now *insufficient* ("I cannot tell"), not *supported*.

## ADDED: Lever `additionalPlain` to the Analytic Partners description

**Reason (Chethan):** Lever postings often put sponsorship statements in
`additionalPlain`, so check 5 could miss them.

**Evidence:**

- All 22 Analytic Partners postings have `additionalPlain` (11 distinct texts). It
  holds company-culture and diversity statements.
- On this sample, none of the 22 contains a check-5 phrase, a topic word that is not
  already in the rest of the description, or any wording about sponsorship,
  citizenship, clearance, visas, or work authorization. **This sample does not show
  the reason; the change is kept as a precaution.**
- The one Analytic Partners sponsorship statement in this sample, "This position is
  not eligible for visa sponsorship" (posting `006928a3…`, Data Science Co-Op), is in
  the main description, not `additionalPlain`. Check 5 does not catch it under v1.2
  either: none of its eight phrases match that wording. This gap is still open and
  is Chethan's decision.
- One `additionalPlain` sentence is relevant to the persona and is now part of the
  description: "Additionally, Analytic Partners participates in the E-Verify program
  in certain locations, as required by law." No filter rule reads it.
- Test: `test_check5_phrase_in_lever_additionalplain_is_caught`. It catches the v1.1
  mapping (`normalize_lever_without_additional`).

## REJECTED: "engineer" alone as a role word

**Reason (Chethan):** it would let the 10 Solutions/PreSales Engineer sales roles on
HubSpot pass the title check.

**Evidence:** with "engineer" added to check 1, these 10 HubSpot titles would pass
check 1:

| Posting | Title | Location |
|---|---|---|
| 8223099 | Lead PreSales Engineer - German Speaking | Flex - Berlin, Germany |
| 6887348 | Lead PreSales Engineer - German Speaking | Remote - Germany |
| 7666937 | Lead PreSales Solutions Engineer - Benelux and Nordics | Dublin, Ireland |
| 8222830 | Lead Solutions Engineer - German Speaking | Flex - Berlin, Germany |
| 7873690 | Lead Solutions Engineer \| Upmarket, ANZ | Sydney, Australia |
| 8401399 | Lead Solutions Engineer \| Upmarket, ANZ | Remote - Australia |
| 7953436 | Senior Solutions Engineer (IC), Tokyo-Japan (P) | Tokyo, Japan |
| 8223123 | Senior Solutions Engineer - Polish speaking | Remote - Ireland |
| 8066767 | Senior Solutions Engineer - Polish speaking | Remote - Spain |
| 7741758 | Senior Solutions Engineer - Polish speaking | Flex - Dublin, Ireland |

- Each of the 10 would still fail checks 3, 4 and 6, so on this sample none would be
  kept. The rejection keeps check 1 meaning what it says: the title names a
  software role.
- Two more titles would also pass check 1. Senior AI Engineer (8208410, Remote - USA)
  would then fail only check 3. Staff Analytics Engineer (7988079, Remote - USA) would
  then fail only check 2.
- "Manager, Analytics Engineering, Data & AI Foundations" would not pass: "Engineering"
  is not the whole word "engineer".
