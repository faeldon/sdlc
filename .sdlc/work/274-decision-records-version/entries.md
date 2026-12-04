# 274-decision-records-version — entries

## [2026-12-04-62] [nit] `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`.

Raised by the test review of 274-decision-records-version, round 1: tests/test_prompts.py: `_task_prompt()`'s review branch picks reviewers from `(state.get("answered") or state)["reviewers"]`. The "answered" state path is never exercised in a test, so a reviewer could be told twice or not at all in that state without a test failing

Theme: tests
Paths: tests/test_prompts.py
Cost: S
Value: med
Raised by: 274-decision-records-version (correctness)
