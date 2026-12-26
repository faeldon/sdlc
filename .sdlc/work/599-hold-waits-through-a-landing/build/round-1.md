A dependency that's being landed now still reads as waiting, so a hold no longer voids itself mid-train. Both new tests failed on today's code and pass now. The full gate passed, as a plain run of the `check` command, and no file has changed since.

## What was built

**Slice 1: a dependency whose worktree is mid-rebase.** `_change_trees()` in `holding.py` now lists every checkout, detached ones included (`factory._all_checkouts()`). For a detached one it reads the branch with `factory.current_branch()`, which already returns the branch a rebase under way is rebasing (from git's `rebase-merge/head-name` or `rebase-apply/head-name`). `factory.worktrees()` is unchanged; it's still the pinned copy of `sdlc.py`'s.

**Slice 2: a change the train still holds.** A new `_being_landed()` reads the train under way and returns its members that are `live` or `proposed`. `dep_states()` reads such a member as `waits` right after the `closed` check, whatever its worktree shows. An ejected or landed member falls through to the normal readings, so an id that names nothing still reads `unknown`, and a dropped change still reads `dropped`.

Also changed:
- `tests/test_modules.py`: `HOLDING_NAMES` now includes `_being_landed`.
- `tests/test_train_lifecycle.py`: `MEMBER_READERS` has a row for `holding._being_landed`: `live` and `proposed` give True, everything else False.
- The factory README's hold paragraph and `holding.py`'s docstring now say a change being landed still holds its waiters.
- `plan.md` is written; the build follows it, with no departures.
- Nothing was left in `notes.md`.

## Tests added
- **`test_a_dependency_mid_rebase_still_waits`**: 288's worktree stops on a rebase conflict (HEAD detached). `dep_states()` reads `waits`, the release's `why` is only "still waits on 288", and `held.md` gets no `RELEASED:` line.
- **`test_a_train_member_with_no_branch_out_still_waits`**: 290 is live in a train state with its worktree detached and no rebase. It reads `waits`, the release says only that it still waits, and nothing is spent. Once 290 is ejected it reads `unknown`.

## Proof each test can fail
- **Mid-rebase:** with `current_branch(p)` replaced by `""` in `_change_trees()`, `test_a_dependency_mid_rebase_still_waits` failed on its assertion (`[('288', 'unknown', None)]`). With that line put back, the test passed.
- **Train member:** with the member-state set in `_being_landed()` emptied to `in ()`, `test_a_train_member_with_no_branch_out_still_waits` failed on its assertion (`[('290', 'unknown', None)]`) while the mid-rebase test passed. With the set put back, both passed.

## Named tests run
`tests/test_holding.py`, `tests/test_train_lifecycle.py`, `tests/test_modules.py` and `tests/test_stage_lifecycle.py`: 384 passed. Ruff check and format were clean on the touched files.

## Docs that restate it
`git grep` for "mid-rebase", "dep_states" and "names no open or closed" across `README.md`, `docs/` and the skills found only `docs/REFERENCE.md:1677`. That line is about board cards, not holds, so it needed no change.

## Note
The change folder `.sdlc/work/599-hold-waits-through-a-landing/` is untracked in this worktree. I left it as it was, since I don't stage files.

No decisions were raised. The open question in the intent is answered by its own recommendation, and I didn't add a second guard in `cmd_start()`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_stage_lifecycle.py
$ uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_train_lifecycle.py
$ uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_train_lifecycle.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 599
```
