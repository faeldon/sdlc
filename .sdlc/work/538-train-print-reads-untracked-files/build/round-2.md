The one kept change is done: the directory branch in `_worktree_print()` now has a test. Only `tests/test_train.py` changed this round; `train.py` is as round 1 left it.

- **KEPT C1 (untracked directory):** `test_the_worktree_print_reads_untracked_files_and_never_runs` now runs `git init` on a nested directory with a file in it, before `first = now()`.
    - It asserts that git lists the directory as `?? nested/`, which confirms the behaviour the arbiter took from git's documentation.
    - `now()` then asserts the print isn't None.

**Broken run:** I removed the `is_dir()` branch so the directory went to `read_bytes()`. That test went red on `assert None`, and I put the branch back.

The five tests on the print and on refusals pass, and lint and format are clean on both files. I didn't rerun the rest of `tests/test_train.py` or the full suite this round.

The change alters no count or list the docs restate. There are no decisions to raise and nothing in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "worktree_print or uncommitted_folder or nothing_changed"
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
```
