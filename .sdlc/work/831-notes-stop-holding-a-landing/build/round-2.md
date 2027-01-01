I've fixed the one KEPT change: the train's report now takes each change's notes from its landing commit's message, not from `decision.md`. The full gate passed on the fix (remote run 53175094527, and `claude plugin validate --strict` passed).

## The kept change

**code, `landing.py:3718`: notes were recorded only when the commit step ran, and read from `decision.md`.** The reviewer was right on both counts:
- A change whose landing commit already existed never got its notes recorded. That covers a put-back relanded in a new train, and a rerun after a crash between the commit and the record.
- On the amend path, the report could disagree with the commit.

The fix:
- `_train_notes()` is removed.
- A new `train.commit_notes(tree, commit)` reads `{shown, unchecked}` from the landing commit's message, by the two headings `land_message()` writes. The headings are now constants in `landing.py` that both use.
- `_train_reading()` records `mine["notes"]` at the point where it first meets the change's landing commit, where it sets `pre`. That happens in every train, whether the commit was made in this train or before it, and after any `_amend_patch` (which runs before `pre` is set). So the report always reads the message the change lands with.
- `commit_notes()` sits in `train.py`, not `landing.py`: the first gate run failed `test_the_line_between_landing_and_its_modules_holds[train]` because only `train.py` calls it.

**Tests added:**
- `test_the_loops_end_reports_the_notes_of_a_commit_made_before_it` (`tests/test_train.py`) is the reviewer's scenario:
  - The change is committed `by=auto` outside the train, then a plain note is added to `decision.md`.
  - An auto train lands it and the loop's stderr shows no `commit` step.
  - `notes` must equal the commit's paragraphs and must not include the later note.
  - Against the old code it went red: `[] == [{'change': '001-aa', …}]`.
  - Breaking the fix to read `decision_shown()` again turned it red on the later note.
- `test_shown_notes_are_asked_shown_and_committed` now also asserts that `commit_notes(tree, "HEAD")` gives back both kinds the commit carries. With the unchecked heading mapped to `shown`, it went red; restored, green.

**Other edits:** `tests/test_train_lifecycle.py` no longer lists `landing._train_notes`, and `plan.md` names the file each function is in. R8's other tests (the `auto`/`person` loop-end test and the marshal-joined case) still pass.

## Evidence

- `pytest -q tests/test_train.py -k commit_made_before_it`: 1 failed before the fix, then 1 failed with the break described above.
- `pytest -q tests/test_train.py tests/test_train_marshal.py -k 'loops_end_reports or marshal_adds_a_change_that_became'`: 4 passed.
- `pytest -q tests/test_land_question.py -k shown_notes_are_asked`: 1 failed with the broken heading map, passed once restored.
- `pytest -q tests/test_modules.py -k line_between_landing`: 3 passed after the move.
- `ruff format --check .` reported 577 files already formatted; `ruff check .` passed.
- `factory.py check 831`:
  - First run: remote gate red, 1 failed (the module-line test) and 2,497 passed.
  - Second run: exit 0, with the remote gate passing (run 53175094527).
- After the second run I edited only `plan.md`, in the change folder, so that green run stands as the gate.
