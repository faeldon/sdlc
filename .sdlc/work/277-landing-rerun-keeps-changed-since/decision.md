DECISION: READY

**Why:** The fix is a one-condition change in `_unreviewed_at_test()`. It now also reads the changed-since-review paths at `stage: shipped` when `_commit_failed()` is true. A rerun after a failed commit therefore carries those lines and `unreviewed=<n>`, as the first attempt would have. All five reviewers returned PASS in round 1 with no Critical or High findings. The test reviewer reran the new test and saw it pass with the fix and fail with the fix reverted, and the gate record is green. The security reviewer judged the change fail-safe, since it only brings back signals the rerun used to lose.

**Open items:** none. Two NITs, both low:
- code: the "(277)" ticket reference in the docstring at `landing.py:1253` may not match local style.
- test: the new test reads a private function, `_unreviewed_at_test`, for its last assertion.

**Decisions to confirm:** none. There is no `decisions.md`, so no blocking decision or open default exists.

**For the person at ship:**
- Look first at `_unreviewed_at_test()` in `plugins/factory/scripts/landing.py`, and at the new test `test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read` in `tests/test_land.py`.
- `landing.py` is `[review] sensitive`, and the change got the full review.
- No published interface changed. No flag, command, key or path changed, and the docs already describe the behaviour this fix delivers.
- The intent's open question about waiting for 268 no longer applies, because 268 is already closed on the base branch.

- IMPACT: patch — a landing rerun after a failed commit now records the changed-since-review paths and `unreviewed=<n>`, which it silently dropped before.

**Undone items:** `notes.md` has no unticked `- [ ]` items, so there is nothing to disposition.
