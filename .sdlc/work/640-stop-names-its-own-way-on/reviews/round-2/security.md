VERDICT: PASS

## Notes

**The change kept last round was made.** README lines 362–370 now match the code:
- When a round's code won't apply, `--eject` refuses and `--stop` reports it. Each names the `git -C <worktree> reset --keep <sha>` that puts the branch back by hand, and only `--eject` then names `--eject` again. This is `_rounds_way_on`.
- When the left edits won't apply, `--eject` names only "change or discard, then `--eject` again". After `--stop`, the person sets the edits aside or discards them before the same reset by hand. This is `_left_way_on`.

`skills/land/resume.md` says the same.

**Trust boundaries.** This change only rewords the refusal and problem text that `train --eject` and `train --stop` print. No new input is read, and nothing new runs or is written.
- **Text from outside the change:**
  - The worktree path, which is the person's own clone plus a slug that sdlc generates.
  - Commit shas, read from git.
  - The tail of git's stderr, up to 300 characters, which was already embedded before this change.

  All of it ends up in JSON output and on the terminal. None of it is passed to a shell, `eval` or a template.
- **The reset the person is told to run:**
  - It is suggested, never run.
  - `reset --keep` refuses rather than lose uncommitted work.
  - In the patch-rounds case, the text names `head[:12]` as the commit that holds the rounds' code, so the code can be recovered after the reset.
  - In the left-edits case under `--stop`, it tells the person to set the edits aside first.

  So the suggested command can't destroy anything without the person seeing it first.
- **Destructive operations:** none added. `_put_back` still fails closed: a carry that won't apply moves nothing, and the tests assert HEAD is unchanged.
- **Caller choice:** `caller` is passed as a fixed `"eject"` or `"stop"` at the two call sites. It is required as a keyword in `_round_diffs` and taken by position in `_put_back`. It controls only the wording.

**Checked:**
- Read the diff of `train.py`, the factory README, `resume.md` and `tests/test_train.py`.
- The tests now assert:
  - Each caller gets its own way on.
  - `--stop` never suggests an eject.
  - The left-edits eject refusal has no reset by hand.
- The round 2 gate record shows `GATE: PASS`, with Scope: round and exit 0.
- I ran no tests beyond reading the gate record.

**Still true from round 1:** the same unquoted path now appears in two printed commands, at lines 731 and 740. The older `undo` field at line 1030 already prints it unquoted.

- NIT: plugins/factory/scripts/train.py:729: the printed `git -C {tree} reset --keep …` doesn't quote the worktree path. If the repo root contains spaces or shell metacharacters, a pasted command breaks or does something unexpected. `shlex.quote(str(tree))` (POSIX) would fix it. The risk is low because the path is the person's own clone plus a slug that sdlc generates {robustness S low}
- PREEXISTING: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above.
