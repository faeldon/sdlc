VERDICT: PASS

The change has no CHANGE findings. Every outcome in the intent has a test that fails without the fix.

- **Symlinked parent, nothing removed first:** `test_a_put_back_never_removes_through_a_symlinked_parent` makes `a` a symlink out of the worktree and `a/b` a left path. Against the old `unlink` loop, `a/b` would have been unlinked through the link and the outside file deleted. The test asserts three things:
  - `_clear()` returns a `why` that names `a/b`.
  - `0.txt` is still there, so the check runs before any removal.
  - The file outside the worktree survives.
- **`_give_back()` and a symlink at the path itself:** the same test asserts the "couldn't give them all back" message names `a/b`. It also checks that a symlink at the left path itself is removed as a link, and the file it pointed at survives.
- **Left path turned into a directory:** `test_a_left_path_turned_directory_gives_a_why_not_a_traceback` covers it. The old code would have raised `IsADirectoryError` or `PermissionError`. The new code returns a `why`, `_give_back()` says it couldn't give them all back, and the directory's contents are left in place.

## Notes
- The two new tests passed in the foreground: `pytest tests/test_train.py -k "put_back_never_removes or turned_directory"`, 2 passed. The gate's record, `build/round-1.gate.md`, is PASS for both attempts under `./check.sh --round --remote`.
- Two branches have no test. They are the `OSError` catch in `_remove_left()` and the parent that isn't a directory (the `isn't a directory` message). Both are small. I didn't raise them as a CHANGE, because the intent's tests name the symlinked-parent and directory cases only.
- No `checks.md` exists for this change, and I expect none to be needed.
- NIT: tests/test_train.py:7782: add a case for a left path whose parent is a regular file, and one that forces an `OSError` {tests S low}
