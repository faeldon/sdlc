The change is built and every claim below now rests on a run with a readable exit. I reran each cited command on its own, with no pipe, and all exited 0. No file has been edited since the green `factory.py check 580`, so that run still stands as this round's gate.

A far-behind change whose conflict git can't settle at `train --begin` now stays in the train. The landing agent resolves its conflict at its first stack, and the landing round reviews it again before it closes. I made no commit, and the tree is left uncommitted for the landing.

## What was built
- **`fresh_branch()`** (`factory.py`) now tells a real conflict it aborted cleanly (`"conflict"`) apart from every other refusal (`"refused"`, which includes an abort that failed). `cmd_fresh()` adds the old "left as it was, for the person…" ending back on, so `fresh`'s output is unchanged.
- **Begin** (`train.py`): `_bring_up_behind()` now returns a third group, `kept`. A kept change gets no `ejected` entry and no `ejections` row, and its `moved` record still reads `state: "refused"`, `undo: None`. Begin lists it under a new `to_resolve` key. Every other refusal is still left out and ejected as before. Nothing in the stack or resolver path changed.
- **The question** (`landing.py`): `BEHIND_SAID` now says such a conflict is "resolved at that stack by the landing agent and reviewed again".
- **Nit 2026-12-25-25** (`landing.py`): `closed_on_base()` no longer trusts a matching subject alone. It needs one parent and `Sdlc-LandedVia: way=pr commits=<n>`, with `n` matching the train's `proposed.commits` when that is recorded. The stop when none is found now says "no Close <name> that close proposed".
- **Docs:** the land skill (Step 1's signal list, and Step 3 now names `to_resolve`), the factory README, the docstrings, and the comment above `BEHIND_SAID`. `checks.md` carries R9's check. The search of the docs for `to_resolve`, `left_out` and `brought_up` finds only the land skill's Step 3 and an unrelated `left_out` in the review skill.

## Tests, and the break that turned each red
- **R1:** `test_a_far_behind_change_git_cant_bring_up_stays_in_the_train` replaces the old left-out test. Sending a conflict to `left` again made begin refuse, and the test went red.
- **R2:** same test. Skipping the abort in `fresh_branch()` left the worktree mid-rebase, and it went red on "never moved".
- **R3:** `test_a_far_behind_conflict_is_reviewed_again_before_it_closes`. Making `--continue` write `land-{n+1}` into the marker turned it red. It lands `--by auto`, because under `--by person` only the train's reading holds `close` back.
- **R4:** `test_a_begin_move_refused_otherwise_is_left_out`. Keeping every refusal instead of only conflicts turned it red (`to_resolve` was not empty). The lifecycle test's `conflicts` way is now `refused`, and I added a `conflict` way that checks a kept change starts `live`.
- **R5:** `test_fresh_refuses_a_real_conflict_for_the_person`, in `tests/test_factory_gate.py` beside the other `fresh` tests. Dropping the ending in `cmd_fresh` turned it red.
- **R6:** `test_a_kept_far_behind_change_stops_where_it_was`. Recording the move as made, with its undo, made `--stop` offer `moved_undo`, and it went red.
- **R7:** the four existing 415/422 tests pass unchanged.
- **R8:** the new asserts in `test_a_far_behind_change_signals_behind` went red against the old `BEHIND_SAID`.
- **R9:** an acceptance check in `checks.md`, not a test. With the old phrase put back in the README it exited 1.
- **R10:** `test_a_close_subject_alone_never_finishes_a_proposed_change`. Removing the one-parent check turned it red, and so did removing the count check. The lifecycle test's stand-in `Close` now carries the trailer; without it that test went red.

Runs by name: the 8 new or changed tests passed, 8 of 8. The five touched test files passed together, 1018 passed and 1 skipped. The skills' budget and rule tests passed, 105. Ruff check and format are clean.

## Two things worth knowing
- My first full gate run was red: my skill edits put the land skill's `SKILL.md` at 33,230 bytes, past its 33,000 budget. I reworded both edits more tightly (now 32,973 bytes) rather than raising the budget. Step 3 no longer says "the rest begin".
- `plan.md` now gives R5's test file, R3 landing `--by auto`, and the added lifecycle `conflict` way. Nothing is left in `notes.md`.

No decisions raised.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_fresh_refuses_a_real_conflict_for_the_person tests/test_land_pr.py::test_a_close_subject_alone_never_finishes_a_proposed_change tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_stays_in_the_train tests/test_land.py::test_a_far_behind_conflict_is_reviewed_again_before_it_closes tests/test_land.py::test_a_begin_move_refused_otherwise_is_left_out tests/test_land.py::test_a_kept_far_behind_change_stops_where_it_was tests/test_land.py::test_a_far_behind_change_signals_behind tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_train.py tests/test_land.py tests/test_factory_gate.py
$ uv run --group dev pytest -q tests/test_skills.py -k "budgets or allowed or wait"
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ sh -c '! grep -rnE "can'"'"'t settle left out|left out of the train, as it was|leaves out one whose conflict git can'"'"'t settle|never resolved by an agent" plugins/factory scripts docs README.md AGENTS.md && grep -q "to_resolve" plugins/factory/skills/land/SKILL.md'
$ git grep -n "to_resolve\|left_out\|brought_up" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts AGENTS.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 580
```
