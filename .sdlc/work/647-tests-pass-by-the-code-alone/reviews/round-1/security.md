VERDICT: PASS

## Notes

The code change is small and makes things safer. In `plugins/factory/scripts/train.py`, three places print a `git -C <worktree> reset --keep <sha>` command: `_left_way_on()`, `_rounds_way_on()` and the `undo` that `_bring_up_behind()` records. Each now quotes the worktree path with `shlex.quote`. Without the quotes, a person who pasted one of these commands would have it split at a space in the path. Worse, any shell metacharacter in the path would be read by their shell.

**Trust boundaries.** The worktree path comes from the train's state, built from `.claude/worktrees/NNN-slug` in the main repo. The text goes to a person's terminal, not to a shell the factory runs. I traced the recorded `undo`: `_moved_undo()` puts it into `out["moved_undo"]` and the `put_back` entries, which are only printed. Nothing passes it to `subprocess` or `_sh()`, so no command injection is reachable here. The quoting matches `train.py`'s other printed commands, and `shlex` was already imported.

**Not quoted, but not this change.** In `_bring_up_behind()`, the undo that `factory.fresh_branch()` returns replaces the quoted default (`undo or moved["undo"]`). That undo comes from sdlc's `base` and `resolve` reports. Its form is `sdlc.py resolve {branch} --abort`, and a branch name from `names_change()` can't hold a space. It is also printed text only, so it isn't worth a PREEXISTING entry.

**Tests and evidence.** `test_a_printed_reset_quotes_a_tree_holding_a_space` checks all three sites with a path holding a space: it looks for the `shlex.join` form and splits the undo back. The build report says it failed on each of the three reverts.

**No new dependency, secret or destructive step.** The loops ran with a throwaway pytest plugin and a container, both outside the repo; nothing was added to the repo. The change folder holds no tokens and no home paths. The one `secret.env` line in `round-1.evidence.md` is an existing test fixture, quoted with its value already redacted.

**What I checked:**
- Read `intent.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`. The gate passed, `Scope: round`, `./check.sh --round --remote`.
- Read the diff from `git diff` and `git status`.
- Ran `grep` to find who reads the `moved`/`undo` keys and where `_moved_undo()` output goes.
- Scanned the change folder for secrets and home paths.
- I didn't run the gate.
