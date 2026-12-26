VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` shows PASS for both attempts (the full `check` and the round check). I didn't rerun it.
- Intent items:
  - **`check_seconds()`:** it now returns `None` for a job that isn't a dict, steps that aren't a list, a step that isn't a dict, and an aware time beside a naive one. The subtraction sits inside the `try`, and `TypeError` is caught.
  - **`_pr_propose()`:** it stops with a message naming `/sdlc:close NNN` when the proposal is stale, the train is resuming and `shown["unfinished"]` is not set. `closing._close_pr` sets `unfinished` only when the stale comes from close's own unfinished push or text, and not from a moved tip, a moved commit or a fold. That matches the intent's rule that any stale the record can't explain is a stop.
  - **`keep_times()`:** it prunes to `suite_files()`, which is what `split()` reads. It writes only when the merged result differs from what was there, and any failure leaves the file as it was.

## Evidence
I read the diff against the merge base for `tests/remote_gate.py`, `landing.py` and `closing.py`. I ran the new and related tests with `pytest -k "seconds or times or stale or unfinished"` across `tests/test_remote_gate.py`, `tests/test_land_pr.py` and `tests/test_pull_request.py`. All 23 passed, with `-n 2` to stay within my share of the machine. The tests cover the malformed shapes, both stale cases and the pruning. The spec names no end-to-end command beyond these paths, so these tests are the closest path the change itself exercises.
