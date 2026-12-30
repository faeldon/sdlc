I built all three fixes. They're uncommitted in the worktree, and the full gate (`factory.py check 733`) passed.

## Slices built

1. **The commit decides whether a patch is in it.** `patch_unamended()` now counts a done round as amended only when its vouched `.amended` record is in `HEAD`'s tree, at the same path with the same text. When git can't read the commit, the round counts as not amended. `patch_amended()` still reads the record alone, as the intent requires.
   - **One addition beyond the Approach:** while a rebase is stopped on a conflict, the check reads `REBASE_HEAD` (the change's own commit being replayed) instead of `HEAD`. The Approach says a rebase keeps the record, but mid-conflict `HEAD` is the base being replayed onto, not the change's commit. With `HEAD` alone, `test_a_restack_conflict_after_a_pair_resolves_as_serial` failed in the first full gate: the train named `patch-end` again mid-rebase, `land --patched` amended in the middle of the rebase, and `resolve` was then refused (`edited outside its conflicted files: README.md`).
2. **The ask record decides what was there before.** A new `_patch_strays()` in `landing.py`, which `_ship_args()` calls, drops from what the patch rounds vouch for any path a round's ask record lists under `UNTRACKED:` that the newest build snapshot doesn't name and no earlier round wrote. A done round wrote a path when its own ask doesn't list it and its snapshot names it; a round that stopped or was set aside, when its ask doesn't list it. A stray is refused with today's words. `_amend_patch()`'s own refusal is unchanged.
3. **A reply counts for the build it read.** `review_build()` now gives a person's running round its build too, so `cmd_agent` writes the `.build` mark beside each reply and each mend of one. In a person's round, `patch_verdicts()` treats a due reviewer as missing unless `_reply_current()` holds.

Docs: the factory README's *The patch round* prose, its `review` step row and its records list (`<role>.build`); the docstrings of `patch_round.py`, `patch_unamended()`, `patch_verdicts()`, `review_build()`, `record_review_build()`, `_reply_current()` and `_ship_args()`; and the `cmd_agent` comment in `factory.py`.

## Tests added
- `test_land.py::test_a_refused_amend_is_made_by_the_next_landing`: four cases, a refusing commit hook or a held `index.lock`, for `land` and for `land --patched`. It needs a train holding the change live, so the test stubs `train_names`/`_train_fail` for that step. It was red on today's code: `patch_unamended` gave `[]`. Now the rerun makes one amend with one `Patched (patch-1)` paragraph and leaves the worktree clean.
- `test_land.py::test_a_stray_there_as_a_patch_round_opened_is_refused[before|between]`: a scratch file there before round 1, or dropped between rounds 1 and 2. Red on today's code (it was committed); now refused by name.
- `test_land.py::test_a_file_an_earlier_patch_round_wrote_lands[done|stop]`: a file round 1 wrote (done or stopped) is still committed after round 2. These passed before and after; they stop the fix from refusing too much.
- `test_patch_round.py::test_a_persons_round_reviews_again_only_after_an_edit`: with no edit the round ends done with no second review; an edit asks for `code` again once the gate passes. Red on today's code: `review_build` was None for a person's round.

## Fixtures updated to the new rules
- `test_patch_lifecycle.py::_amended` now commits the record it writes.
- Two tests in `test_patch_round.py` (the round walked to done and to each stop, and a stopped review's changes offered as kept) and `_patched` in `test_train.py` now record each reply as `agent` does, through the new `_replied` helper or `record_review_build`.

## Proof each requirement's test can fail
Each broken with Edit, the named test run red on its assertion, then the code put back and the test run green:
- **The commit decides:** made `_amended_in_head` return true once vouched; `test_a_refused_amend_is_made_by_the_next_landing` went red on `patch_unamended == [1]`. Then always read `HEAD`, even mid-rebase; `test_a_restack_conflict_after_a_pair_resolves_as_serial` went red with the resolve refusal.
- **The ask record decides:** three breaks, each red on its assertion:
  - Never adding a stray turned both `test_a_stray_there_as_a_patch_round_opened_is_refused` cases red: the stray was committed, not refused.
  - Having every round "write" every file turned the `[between]` case red.
  - Having no round write any file turned both `test_a_file_an_earlier_patch_round_wrote_lands` cases (`done`, `stop`) red: `made.txt` was refused as a stray.
- **A reply counts for its build:** put the old `is_file()` test back for `missing`; `test_a_persons_round_reviews_again_only_after_an_edit` went red, `('done', []) != ('review', ['code'])`.

No `plan.md`, no `notes.md` and no `checks.md`. Every requirement has its test.

- BUILT: none (the round was given no answers)

## Evidence
- Named runs in `test_land.py`: `-k test_a_refused_amend_is_made` 4 passed; `-k "stray_there_as_a_patch or earlier_patch_round_wrote"` 4 passed.
- `test_patch_round.py -k "walks_a_round_to_done or stopped_reviews_changes or reviews_again"`: 3 passed.
- `test_patch_lifecycle.py`: 14 passed.
- `test_train.py -k "test_a_fix_the_green_build_cant_cover_runs_it_in_full or test_a_restack_conflict_after_a_pair_resolves_as_serial"`: 5 passed after the fixes, both sides of the old-rule comparison run.
- A wider run of `test_patch_round.py`, `test_land.py`, `test_patch_lifecycle.py` and `test_modules.py`: 687 passed, 2 failed; both were the hand-written-reply tests updated above.
- The first `factory.py check 733` was red on the two train tests above. The second was green, and a third run said the code had already passed and ran nothing (exit 0).
- `ruff check` and `ruff format --check`: clean.
- `git grep` for `reviews/patch-`, `patch-<k>.amended` and `<role>.build` across `README.md`, `docs/`, the factory README and `run_records.py` found nothing else restating what changed.
