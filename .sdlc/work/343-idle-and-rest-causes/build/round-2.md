I've added the reviewer's case, and it now catches a missing clamp: close's idle split starts at `max(first, opened)`.

- KEPT (test): `test_close_splits_a_factory_changes_idle` now also builds a change opened at 10:25, after its first run at 10:00. In its own repo, with the `IDLE_ASKED` dialog (10:22 to 10:25), it asserts `idle=10` and the five fields exactly as the reviewer gave them (decide 5, asked 0, gate 2, slot 1, rest 2). To let `_idle_shipped()` open the change at another time, I gave it an `opened` argument, defaulting to 09:00 as before.

To show the test can fail, I swapped `max(first, opened)` for `first` for one run, then restored it. The new case failed as the reviewer predicted: `idle_asked=3` and `idle_rest=0`, because the dialog before `opened` was counted as idle. With the clamp, the three idle tests (R4–R6) pass, and ruff is clean on the test file.

I didn't change `plan.md`, which already describes the clamp, or `notes.md`. I raised no decisions.

## Evidence

$ uv run --group dev pytest -q tests/test_archive.py -k "idle"
$ uv run --group dev ruff format --check tests/test_archive.py && uv run --group dev ruff check tests/test_archive.py
