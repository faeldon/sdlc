VERDICT: PASS

The diff changes two files: it quotes the worktree path in `train.py`'s printed `git -C … reset --keep` commands, and it adds a test in `tests/test_train.py`. No doc I read says anything that is now false.

- `plugins/factory/README.md:364` shows `git -C <worktree> reset --keep <sha>` as a placeholder. Quoting only changes how a real path is printed, so the line still holds.
- `docs/REFERENCE.md:2398` is about a release tag, so the diff doesn't touch it.
- The diff adds no command, key, convention or invariant that a reader would need and couldn't find elsewhere.

## Notes
- Done well: the change reuses `shlex.quote`, which the file's other printed commands already use, and it adds no new machinery.
- Read: `intent.md`, the diff, and `AGENTS.md`. I grepped the other named docs for `reset --keep` and read only those hits.
- Not checked: `tests/test_machine.py` and `tests/test_release_pull_request.py` have no change in the diff yet. I judged only the files that changed, so the docs may need another look if later rounds touch them.
