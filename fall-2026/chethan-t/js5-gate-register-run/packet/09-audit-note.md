# 9. Audit note (STUB: needs Chethan)

## Executive summary

This will record what Chethan expected a reviewer to find, what the reviewer actually found, his verdict on each finding, and what a reviewer of that kind could never reach (the Gap Account). It is a stub: none of it has happened yet. Chethan's predictions come first, before any review runs.

## 1. Chethan's predictions (before the review)

Written by Chethan on Dec 13, 2026, before the review ran. Reviewer chosen: a fresh Claude given only the packet.

1. Claude wrote both the gate code and its tests, so a shared misunderstanding of
   APPROVAL.md would pass its own tests.
2. runs/, evaluation/, demos/ and controlled-failure/ are written outside the write
   policy, which only covers state/ and jobs/.
3. The gate trusts the typed name "Chethan" and can't verify who typed it, and name
   removal only catches names after cue words like "Recruiter:".
4. The evaluation set is too easy: most items already failed several checks, and
   item 6 nearly passed, so the 7/7 skip rate looks better than the filter really is.

## 2. The review

[TODO: who reviewed (classmate, TA, or Claude), when, what they were given, the prompt if any.]

## 3. Findings and verdicts

| # | Finding | Genuine or false positive (Chethan's verdict) | Why | Action |
|---|---|---|---|---|
| | [TODO] | | | |

## 4. Gap Account

[TODO: Chethan — what a reviewer of this kind could never reach.]

## Inputs a reviewer would start from

[The packet brief](01-brief.md) · [the claim graph](../evidence/CLAIMS.md) · [FRICTIONAL.md](../FRICTIONAL.md) · [FILTER_NOTES.md](../FILTER_NOTES.md)
