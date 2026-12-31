I've built 789 and left it uncommitted on its branch. The full gate (`factory.py check 789`) passed and is recorded as the round's gate.

A done patch round now owns only what it changed between the tree it opened on and the tree it ended on. A later edit to any file is no longer counted as the round's. A stopped round's edits can be taken in by the next round that ends done.

## Slices built

1. **Records (R1, R2).** Every done round's record now has `DONE-TREE:`. If git can't write the tree, the `done` is refused and nothing is written. A stop record has `STOP-TREE:` when git can write the tree, and is still written without it when git can't.
2. **The ownership reader (R3–R10).** `round_owners()` in `landing.py` is now the one place that decides which round owns each path.
   - A round owns what it changed, plus a stopped round's edits it opened on unchanged, less anything that changed after it ended.
   - A path two rounds both own goes to the later one.
   - A round recorded before this change, with no end tree, reads as 780 had it.
   - A tree git can't read leaves the reading unread, so the batch is never clear.
   - `_patch_item()`, `patch_unreviewed()`, `_patch_plan()` and `_amend_patch()` all use one reading; the amend makes it once, before staging anything.
   - A path a round changed that changed again after it ended is named with the round's number and its end tree, and the person is told to put it back as the round left it, never to remove it.
   - It returns at once when no done round is waiting. Without that, every train reading wrote a tree, and the first full gate failed two git-call budget tests.
3. **Put-back (R11)** goes through a real train eject. It needed no code of its own.
4. **README (R12)**: the patch-round paragraph, the `done` and `stop` rows, and the records list.

## Tests and the broken runs

New tests are in `tests/test_patch_round.py`, `tests/test_land_base.py` and `tests/test_train_patch.py`, under the names the spec gives. One extra test checks that a round's own edit alone leaves the batch clear, so R9's test is measuring the signal itself. Each requirement's code was broken with a small Edit, the test run by name, and the code put back:

- **R1:** the `DONE-TREE:` line moved back inside the train-only branch, and the refusal on a failed tree read removed: the R1 test went red on the record's text and on "refused".
- **R2:** the `STOP-TREE:` line dropped: the R2 test went red on the record's text.
- **R3:** the round's paths read from its opening tree to now, as before: every R3 case and 780's rm/mv test went red on the signal.
- **R4:** nothing named as changed after a round: all four R4 cases went red.
- **R5:** a round kept the paths that changed after it: round 1's `.amended` named `kept.txt`, and the test went red.
- **R6:** nothing taken in: the untouched cases went red. The amend's untracked skip removed: the two untracked cases went red. The cases where round 2 changed the file itself pass under the break, which is right, since that round owns the file through its own change.
- **R7:** each case broken on its own (ignore an edit made between the stop and the next opening; treat a stop with no tree as if it had one; let a stopped round own its edits): each case went red under its own break.
- **R8:** a tree-less round read as ending now: red on `[] == ['guard.txt']`. An unreadable tree skipped rather than failing the reading: both cases went red.
- **R9:** the new signals filed under kind `person`: the unmade and after cases went red. The same break on `changed since its last review`: the taken case went red.
- **R10:** the round's stored file compared with the raw file on disk: red on `['README.md'] == []`.
- **R11:** no take-in: the "apart" case went red. An edit taken in even when the stack below changed the file: the "changed_below" case went red.
- **R12** is proved by its `checks.md` check, which was red on the README before the edit and green after. The factory's read-only list passes every command in it.

The code was restored after each break, and the new tests re-ran green: 31 passed.

## Things to know

- **780's move test changed, as R3 asks.** In `test_a_deletion_after_a_reviewed_round_is_named_and_refused`, `moved.txt` is now named as made by none of the rounds, beside `guard.txt`.
- **Opening a round names after-round edits in its `unmade` list, without the round and tree.** That applies to `patch` and the train's own round opening. Only `land-check` and `land`'s refusals give the round and tree.
- **"unread" is now named even where "no snapshot of its last review" is also said,** but only when every round's ask record reads, so a tree is what failed. R8 asks for `unread` to be named; 780's case of an ask record that won't read keeps its single signal.
- **`plan.md`** was an unfilled scaffold; I filled it in.
- **One cleanup is left as a `- [ ]` line in `notes.md`.** `land-check` reads ownership twice when it has a path to name. Handing it one reading needs care, because `tests/test_modules.py` wants `unmade_edits()` to stay what `land_signals()` calls.

- DECISION: [default: spec] Take in a stopped round's edits only when the stop comes after every round already amended into the commit? Going ahead with that.
  - OPTION: only after the newest amended round — an earlier stop's edits were either amended in already or refused at that amend; a clean path is never listed in a later `.amended`
  - OPTION: every stopped round before the later round — closer to R6 word for word; a later `.amended` can list a path that is already committed and unchanged
  - WHY: the narrower rule never takes in less than the wider one in any case that can still land, and keeps `.amended` to what is staged

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "records_its_tree"`: red before the code (3 failed, the walk test among them), then 2 passed.
- The new ownership tests in `tests/test_land_base.py`, run by name with `-n 1`: 17 failed and 10 passed before the reader existed, then 39 passed with the patch tests beside them.
- `tests/test_train_patch.py -k takes_in_the_stopped`: 2 passed.
- `tests/test_land_base.py tests/test_patch_round.py tests/test_train_patch.py tests/test_patch_lifecycle.py` with `-n 1`: 218 passed, and after the fold into `unmade_edits()`, 220 passed.
- `tests/test_modules.py`: 2 failed on `unmade_edits` needing to move, then 244 passed after the fold.
- `tests/test_modules.py tests/test_feature_map.py tests/test_windows.py`: 712 passed, the same 2 failing.
- `ruff check` and `ruff format --check` on the scripts and tests: clean.
- The first `factory.py check 789` was red: remote gate red on `test_the_step_memos_change_no_step` and `test_a_green_train_of_three_gates_once`, git-call budgets. After the early return those two passed by name, and the second `factory.py check 789` was green, ending on `✔ Validation passed`. A third run said this code already passed a check at 2026-12-31T04:52:16Z and ran nothing.
- The extracted `checks.md` block was red under `sh -e` before the README edit and exit 0 after. `_checks_now()` and `read_only_command()` pass it: `None`.
- Docs search: `git grep -n "DONE-TREE\|STOP-TREE\|made by none of its\|none of its done rounds made\|changed since its last review"` over `README.md`, `docs/`, `plugins/factory/README.md` and `scripts/run_records.py`, then `unmade_edits\|_gone_unmade\|_patch_item\|DONE-TREE\|done record` over the docs. They found the three README places, now changed, and `docs/PROCESS.md`'s state paragraph, which speaks only of record states and needed no change. I also updated the `_record_patch_end()`, `_gone_unmade()`, `_amend_patch()` and `unmade_edits()` docstrings.
