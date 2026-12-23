The train's print of a refused change's worktree now includes the contents of untracked files. Fixing what a refusal names in the change's uncommitted folder makes the next reading retry the step that refused, instead of ejecting the change. This is a Tier 1 change across two files, so I built from the intent's Approach and wrote no `plan.md`.

**What changed**
- **`_worktree_print()` in `plugins/factory/scripts/train.py`:** it adds the path and bytes of every untracked file outside the change's `runs/`.
    - A link counts as where it points and is never followed. An untracked directory counts as its path alone.
    - A listed file that can't be read makes the print None.
    - It only reads, so nothing is written to the worktree or the index.
    - I extended the docstring to say this.
- **Docs:** no edits. The factory README and `skills/land/resume.md` already say that a rerun after a fix goes on at the step that refused. The change alters no count or list.

**Tests added in `tests/test_train.py`**
- `test_a_refusal_fixed_in_the_uncommitted_folder_is_retried`: a real `commit` refusal on an `intent.md` with no `origin:` reads `eject`. Once the file is fixed, the reading names `commit` and the change commits.
- `test_the_worktree_print_reads_untracked_files_and_never_runs`: covers an edited stray, a `runs/` rewrite and links.
- `test_the_worktree_print_is_none_when_a_listed_file_is_gone`: covers the unreadable file.

All three failed on their assertions before the fix. The two 400 tests the intent names pass unchanged.

**Broken runs** (each one restored afterwards)
- **Untracked contents change the print:** I dropped the bytes read. The retry test and the untracked-files test went red.
- **`runs/` stays out:** I removed the exclusion. `test_a_refusal_records_its_worktree_print` and the untracked-files test went red.
- **Links are never followed:** I made it follow live links. The untracked-files test went red.
- **An unreadable file gives None:** I swallowed the `OSError`. The gone-file test went red.

After the last restore, `tests/test_train.py` and `tests/test_modules.py` gave 527 passed and 1 skipped. Lint and format are clean on both changed files. I didn't run the full suite.

There are no decisions to raise and nothing left in `notes.md`. The intent's open question about strays is built as the Approach says: every untracked file is read by its contents.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_train.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
```
