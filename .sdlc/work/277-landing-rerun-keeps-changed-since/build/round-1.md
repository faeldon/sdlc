I fixed it: when a landing's commit fails and `land` is rerun, the commit it makes now carries the "Changed since its last review: …" lines and `unreviewed=<n>`, the same as a first attempt would have. Run again without pipes, the new test passes, and so do the three landing-related test files.

**The fix** (`plugins/factory/scripts/landing.py`, `_unreviewed_at_test()`): it used to read the paths changed since the last review only at `stage: test`. It now also reads them for a change at `stage: shipped` whose commit was never made. I computed the list again at that point rather than saving a copy, which was the second option in the intent's Approach. That is safe because the work is identical: with no commit made, no rebase has moved anything, so the files on disk and the newest review round's snapshot are the same ones the first attempt compared. A change whose commit was made still reads nothing.

Because the same function also feeds `land-check` and the landing's readiness check, a rerun now raises the same "changed since its last review" warning the first attempt did. So an `auto` rerun with such paths is refused, just as the first attempt would have been. That is the intended consistency, not a new rule.

**Test** (`tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read`): it edits a file by hand after review and makes the commit fail with a refusing hook, which leaves the change at `stage: shipped`. It then checks three things:
- `land-check` still names the edited path.
- The rerun's commit lists it and carries `unreviewed=1`.
- Once the commit is made, nothing is read any more.

Before the fix it failed at the first of these: `land-check` showed no warning at `shipped`. That red run was piped, so it isn't cited below.

**Runs:** the new test passes (1 passed). `tests/test_land.py`, `tests/test_autopilot.py` and `tests/test_register_lands.py` together gave 231 passed. Ruff check and format are clean on both files. I didn't run the whole suite; the gate does that.

**Other notes:**
- There's no `plan.md`, since this Tier 1 change touches only two files, and nothing went into `notes.md`.
- The intent's open question, whether to wait for 268, no longer applies: 268 is already closed on the base branch (`Close 268-train-retries-index-lock`).
- `landing.py` is `[review] sensitive`, so this gets the full review.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_register_lands.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
