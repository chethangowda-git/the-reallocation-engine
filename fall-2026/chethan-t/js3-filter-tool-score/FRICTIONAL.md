# FRICTIONAL.md — Job-Search Agent 3

## Executive summary

An honest log of what went wrong or needed correcting while building this agent:
what was tried, what was flagged, and what was accepted or changed. Each entry
points to the commit or test where it happened. Nothing here is invented; entries
come only from what actually happened.

Entries marked *[drafted by Claude]* are Claude's record of an event, for Chethan
to review. Chethan adds the entries only he knows.

## Log

| # | What happened | What was flagged | What was accepted / changed | Where |
|---|---|---|---|---|
| 1 | *[drafted by Claude]* **Wrong commit message.** After the first filter run, Claude wrote that the only posting passing check 1, "Principal Software Engineer" (HubSpot 8112940, Flex - Dublin, Ireland), "fails check 2". | When asked to list every posting that passed check 1, Claude found it fails checks **2, 4 and 6**: "Principal" in the title, a non-US location, and no topic word. The message was incomplete, and Claude repeated the incomplete wording in its Phase 1 report. | History not rewritten. The correct record is here and in `results.json` (`failed_checks: [2, 4, 6]`). | commit `2307ae0` (message), corrected in conversation and this entry |
