VERDICT: PASS

The kept change was made in `plugins/factory/scripts/landing.py`.

- **Stage `test` path:** `_land_step()` now reads `owners = factory.round_edits.round_owners(root, folder)` before `_ship_args()` runs. When it is `None`, the step refuses with `ROUNDS_UNREAD` ("git couldn't read its worktree's status or a patch round's records") and no plain line.
- **Rerun path:** the `_commit_failed` branch (line 3604) has the same guard.
- **Difference from the fix I described:** the refusal doesn't also check `patch_unamended()`. An unread reading is refused outright. That is safe because `None` means the reading is unreadable, and a change with no rounds doesn't give `None`.

`test_a_round_tree_git_cant_read_is_never_clean` now has a `where == "test"` case. It starts from an untracked round file, `kept.txt`, and an unreadable `DONE-TREE:`. It then asserts these things:
- `cmd_land` refuses with exactly the unread line.
- HEAD is unchanged.
- `UNSNAPPED`'s advice to remove the file is nowhere in the change folder's `.md` files.
- `kept.txt` is still on disk.

Without the guard, that file would be refused as a stray, which the test asserts against.

## Notes

- The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, exit 0).
- I ran `tests/test_land_base.py -k round_tree_git_cant_read`: 4 passed.
