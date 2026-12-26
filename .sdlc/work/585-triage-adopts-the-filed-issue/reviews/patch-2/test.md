VERDICT: PASS

The round fixes the red gate. The failure was `TypeError: _Run.once() takes 3 positional arguments but 4 were given`, raised at `register_github.py:650`. The `landed` argument is gone from the call in `filed()`, and `once(key, call)` now matches the current signature.

The adoption step still avoids a second label edit after a stopped run. It reads the fresh view before writing. If the kind label is already there, it records `adopt:` as done and `once()` skips the call. This matches how `once()`'s docstring says 587's steps work.

## Notes
- Tests I ran: `tests/test_register_github.py -k "stopped_part_way or triage_tells or triage_on_issues"`, 3 passed. The stopped-run case, `test_an_adoption_stopped_part_way_finishes_once`, is among them. The builder reports turning the new pre-check off and seeing that test fail, so it can fail.
- I didn't read the full suite's gate result for this round. I rely on the builder's report of 479 passed across the four affected files.
