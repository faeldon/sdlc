I fixed both bugs that cost 262 its place in the 261–268 train, and the tests pass. I reran the docs and agent tests without a pipe, so every command in the evidence below now has its own exit record.

**What I built** (`plan.md` written first, Tier 1 touching 4 files; the build matches it):

1. **Sed backups are named as such.** When `resolve --continue` finds a stray file, it now checks whether it's an untracked backup beside a conflicted file: the file's name plus `-E`, `-e` or `.bak` (`_sed_backups()` in `landing.py`). The refusal then calls it a sed backup and gives the way on: `rm -- <path>`, then `factory.py resolve <n> --continue`, or eject. Any other stray gets the same refusal as before, and a mix of the two gets both in one refusal.
2. **A fixed refusal lets the train go on.** A new `_train_cleared()` clears the change's `failed` in the train's state, plus any fault the train's reading took from it, so the next reading moves on instead of naming `eject`.
   - It runs when `resolve --continue` finishes the rebase, and when `land` makes a commit (including on a rerun after a failed commit).
   - It doesn't run when `land` finds the commit already made and writes nothing.
   - It only touches changes still in the train, so an ejection you chose is never undone.
3. **Briefs.** `resolver.md` and `builder.md` each gained one sentence: edit with the Edit tool, never `sed -i`, because BSD `sed` reads the flag after `-i` as a backup suffix.

**Tests added** (`tests/test_train.py`):
- `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on`, run for both `-E` and `.bak`: the refusal names the backup as a sed backup with the `rm` way on, and the train reads `eject`. With the backup deleted, `resolve --continue` resolves, `failed` is cleared, and the next reading isn't `eject`. Before the fix it failed because the refusal didn't say "sed backup".
- `test_a_rerun_commit_that_lands_clears_the_trains_refusal`: a hook refuses the landing commit and the train reads `eject`. With the hook removed, `land` commits, `failed` is cleared, and the train goes on. Before the fix it failed because `failed` was still set.

**Test runs:**
- The new tests plus four existing stray-file resolution tests, by name: 10 passed.
- `test_factory_docs.py`, `test_factory_agent.py` and `test_nothing_local.py`: 148 passed.
- Ruff check and format on the two changed Python files: clean.

**`checks.md`:** one acceptance check, a grep for the new sentence in both briefs, since only a revert could remove it. It passes.

**Left in `notes.md`** (unticked): the refusal for leftover conflict markers gives `sdlc.py resolve --continue` or `--abort` as its way on. In a train, the way on that works is `factory.py resolve --continue` or eject, as the other refusals already say.

- DECISION: [default] Only name a recognised sed backup in the refusal, never delete it from the script. Going ahead unless told otherwise.
  - OPTION: name only — the resolution check never deletes a file in a change's worktree; the person, or the train run, runs one `rm`
  - OPTION: delete it automatically — no stop on a `-E` file; but the script would delete a file it only guessed is a backup, and a real `foo-e` beside `foo` would be lost
  - WHY: the intent's Outcome says "naming the backups to delete", and the script has never deleted files in a worktree

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py -k "sed_backup or rerun_commit_that_lands or outside_its_files or outside_the_moved or staged_path_the_replayed or moved_file_the_resolution"
$ uv run --group dev pytest -q -n 4 tests/test_factory_docs.py tests/test_factory_agent.py tests/test_nothing_local.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
$ grep -q 'Edit with the Edit tool, never `sed -i`' plugins/factory/agents/resolver.md && grep -q 'Edit files with the Edit tool, never `sed -i`' plugins/factory/agents/builder.md
