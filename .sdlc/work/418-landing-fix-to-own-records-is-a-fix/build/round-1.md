I fixed bug 2026-12-17-8: a train of one whose landing fix edits only the change's own `checks.md` now takes the fixed commit as stacked, runs the gate once and lands. The whole `tests/test_train.py` passes (288 passed, 1 skipped). I didn't run the full gate (`./check.sh`); the script runs it next.

**What I built.** Tier 1, two files, so no `plan.md`.
- `_tree_changed()` in `plugins/factory/scripts/landing.py` now takes an optional change name. If the two commits are the same outside `.sdlc/work/` and a name is given, it asks git a second time about only that change's `checks.md`, `plan.md` and `intent.md`. It has to be a separate call, because git ignores a path named beside an exclude that covers it.
- `_train_reading()` now passes the change name into `_tree_changed()`, so a fix to those three files counts as a change and the fixed commit becomes the stacked one.
- Any other difference under `.sdlc/work/` still counts as no change: run records, another change's folder, the `Close` commits' removals.

**Test added.** `test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate` in `tests/test_train.py`, beside `test_a_train_fix_that_removes_a_check_reaches_the_gate`. A one-change train's stored fix shortens its `checks.md`. The test checks that the train lands with nothing ejected or stopped, the gate runs exactly once after the fix and before the checks are judged, the approver judges only that change, and the `Close` commit has the shorter `checks.md`.
- **Before the fix** it failed as the bug describes: `train: gate 001-aa` then `stopped at gate: train named gate for 001-aa twice in a row with nothing changed`.
- **After the fix** it passed alongside the existing two-change fix test (2 passed).

**Tests run.** Ruff check failed once on a line that was too long in the new test. I rewrapped it, and ruff check and format check then passed on both files.

`notes.md`: nothing left.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_train.py -q -n 1
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
```
