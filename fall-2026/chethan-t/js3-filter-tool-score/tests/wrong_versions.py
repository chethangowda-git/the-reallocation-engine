"""Deliberately wrong implementations, one per guarantee in FILTER.md.

Each test in test_filter.py patches one of these into filter.py and asserts the
guarantee no longer holds — proof that the test would catch that wrong version.
These are standalone (they never call the function they replace).
"""

import json
import re


# W1 — topic words match inside other words ("UI" matches "build").
def count_words_substring(words, text):
    t = (text or "").lower()
    return {w: t.count(w.lower()) for w in words if w.lower() in t}


# W2 — silence counts as support.
_NEGATIVE = ["unable to sponsor", "will not sponsor", "not able to sponsor",
             "no sponsorship", "without sponsorship"]


def label_claim_silence_is_support(claim, text):
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text or ""):
        if any(p in sentence.lower() for p in _NEGATIVE):
            return {"claim": claim, "label": "contradicted", "quote": sentence.strip(), "say": None}
    return {"claim": claim, "label": "supported", "quote": None, "say": None}  # the bug


# W3 — ranking counts every repeat of a topic word.
def topic_score_counts_repeats(result):
    return sum(result["topic_counts"].values())


# Missing description/location is not routed to the cannot-tell list.
def missing_fields_ignored(posting):
    return []


# A board that fails to load is treated as "0 postings" instead of "not collected".
def load_board_failure_as_empty(path, board):
    try:
        with open(path, encoding="utf-8") as f:
            body = json.load(f)["attempts"][-1].get("body")
    except Exception:
        return [], None
    if isinstance(body, dict):
        return body.get("jobs") or [], None
    return (body if isinstance(body, list) else []), None


# HTML is not stripped before matching.
def strip_html_noop(s):
    return s
