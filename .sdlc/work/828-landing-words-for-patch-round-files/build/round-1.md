Change 828 is built and left uncommitted in its worktree. The full `check` ran green (ruff, the static and parallel pytest runs, `claude plugin validate --strict`), and no code has changed since.

## Slices

1. **The landing check now names an unreadable patch-round record at a first landing.** Before, a change at `stage: test` whose patch round git couldn't read showed a clear batch with no signals, and then `land` refused it. Now `land_signals()` adds an `unreviewed` signal in `ROUNDS_UNREAD`'s words, the same words `land` refuses with. It doesn't repeat itself where "no snapshot" already names the same cause. A change with no patch round asks git nothing more.
   - To keep the rule that a first landing reads the rounds once (`test_a_first_landing_reads_the_rounds_once`), `_land_readiness()` now reads `round_owners()` once before the first commit and returns it as `owners`. `cmd_land()` reuses that reading instead of reading again.
   - I first wrote a `_before_commit()` helper. It broke the two stage-lifecycle tests, so I took it out and the rule reads no stage of its own.
2. **New words for a file that was there before a round opened and that the round changed.** `round_owners()` now returns a third key, `before` (path → the round). Only the landing's words use it; it never counts as the round's own, so which files each landing takes in is unchanged. On a put-back, `unmade_said()` words these paths with `BEFORE_SAID` and `BEFORE_WAY`: keep a copy outside the worktree, remove it here and have a patch round add it back, or leave it out. Any other path still gets "remove each", and the refusal itself is unchanged.
3. **The difference between the two landings is written down** in the docstrings of `_ship_args()` and `unmade_edits()`, the `round_edits` module docstring, the factory README and `skills/build/patch-round.md`. A first landing takes in an edit made after the build or a round ended, because its question names it first. A put-back refuses the same edit, because an amend commits whatever is staged.

## Tests
- `test_a_round_tree_git_cant_read_is_never_clean`: at a first landing, the batch is not clear and `ROUNDS_UNREAD` is named with kind `unreviewed`.
- `test_a_file_there_before_a_round_opened_is_none_of_its[changed]`: on a put-back the refusal uses the new words, and `before == {"scratch.txt": 1}`.
- New `test_following_the_words_for_a_file_there_before_a_round_lands_it`: it follows the words (copy, remove, a second round adds the file back), and the change lands with the file as round 1 left it.
- New `test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back[tracked|untracked]`: covers a first landing without a patch round, a first landing with one, and a put-back.
- In `tests/test_land.py`, `_checked_alone` builds a folder that isn't a git repo and stubs every other reader. It now also stubs `round_owners` as read and empty. Without that, the new signal correctly flagged its made-up `BASE-TREE`, which `land` would already have refused.

## Prove it can fail
- **Approach 1:** I flipped `round_owners(...) is None` to `is not None` in the new branch of `land_signals()`. Both `[*-test]` cases of `test_a_round_tree_git_cant_read_is_never_clean` went red on their assertions. I restored it and they went green. I ran this break on the first version and again on the reworked one.
- **Approach 2:** I turned off the `elif p in before` branch in `unmade_said()`. The `[changed]` case went red on its refusal assertion, and the follow-the-words test went red on its signal assertion. Restored, both green.
- **Approach 3:**
  - Dropping `owners["after"]` from `made` in `_ship_args()` turned `[untracked]` red: the round case was refused as a stray.
  - Adding `owners["after"]` to `made` in `unmade_edits()` turned both parameters red: the put-back batch read as clear.
  - Restored, both green.
- **Approach 4:** covered by the test edits above.

## Lists in the docs
The dict `round_owners()` returns gained a key. I searched with `git grep` for `{owned, after}` and `"owned": {}, "after": {}}`, and the only other hit is a `_ship_args` call in a test, which never reads `before`. A search of the READMEs, `docs/` and `plugins/factory/skills` for `remove each` found nothing else restating the words. The only doc lines about these rules were the factory README passage and `patch-round.md`, both updated.

`notes.md`: nothing left. There is no `plan.md`.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean or there_before_a_round or following_the_words"`: before the code, 5 failed and 2 passed (the batch read clear with `[]`; `BEFORE_SAID` was missing). After it, 7 passed.
- Each break above was run by name with `-k` and failed on its assertion; each restore ran green (9 passed across the four named tests).
- The first full `factory.py check 828` went red on 4 tests: `test_land_check_signals_or_excludes_a_kept_change`, `test_no_function_that_decides_by_a_stage_is_left_out`, `test_a_function_names_the_stages_its_entry_says` and `test_a_first_landing_reads_the_rounds_once`. All four are fixed as described above.
- `uv run --group dev pytest -q -n 4 tests/test_land_base.py tests/test_stage_lifecycle.py tests/test_land.py`: 286 passed and 1 failed, the fixture fixed after. `tests/test_land.py` then gave 96 passed.
- `ruff check plugins tests`: clean. `ruff format --check`: 317 files already formatted.
- The final `factory.py check 828` ended with `✔ Validation passed`. Running it again said this code had already passed a check and ran nothing.
