I've checked the round's diff and run its new test. The test passes, and I found no Critical or High issue.

VERDICT: PASS

## Notes

**What the round changed.** All four git calls in `train._set_aside()` now pass `--literal-pathspecs` (the constant `LITERAL`). They are `ls-tree`, `checkout`, `rm --cached` for untracked paths that are put back, and `rm -f --cached --ignore-unmatch` for added paths. That makes the fix decided in D2. A path holding `*`, `?` or `[`, or starting with `:(`, now names only that one file. This matches how `landing._stage()` and `closing.py` already call git. The flag goes before the git subcommand (`git -C <tree> --literal-pathspecs <verb> …`), where git expects it.

**Trust boundary.** The paths come from `diff-tree` between the round's base tree and the worktree's current tree. That makes them repo-relative paths the builder wrote. Git won't store `..` or absolute paths in a tree, so `(tree / p).unlink()` can't reach outside the worktree. That code is unchanged by this round anyway. Each list of paths still follows `--`, so a path starting with `-` can't be read as an option. Every path in the undo line goes through `shlex.quote`, and `held` is a tree hash.

**Side effect on git's memo (Info, no fix needed).** `factory._git_class()` sorts each git call by its first word. With `--literal-pathspecs` first, the `ls-tree` read now counts as a `write`. So it clears the memo and is never cached. That is the safe direction: an answer can't be stale, and the only cost is two extra git runs per set-aside. The `checkout` and `rm` calls already counted as writes. Nothing here can serve a wrong cached answer.

**The new test.** `test_setting_aside_reads_each_path_literally` covers the damage that actually happened. An added `app/*.tsx` matched as a glob and staged deletions of the other `.tsx` files in `app/`. The test checks the index (`git status --porcelain -- app`) as well as the files. The builder says the test went red when `LITERAL` was taken off the `rm --cached` call. Its finding is also accurate: git matches an exact path before trying it as a pattern, so the real harm was in the added-path removal.

**What I checked and ran**
- Read the round's diff against `ef64b9ea`, the records `build/patch-1.md`, `patch-1.ask.md` and `patch-1.gate.md`, plus `decision.md` and `decisions.md`.
- Read the git helpers `_git_call`, `_git_z` and `_git_class` in `factory.py`, and `patch_round._patch_diff`.
- Read the gate record `patch-1.gate.md`: `./check.sh --round --remote`, Scope: round, Exit: 0, a PASS.
- Ran `pytest tests/test_train.py::test_setting_aside_reads_each_path_literally` on one core: it passed.
