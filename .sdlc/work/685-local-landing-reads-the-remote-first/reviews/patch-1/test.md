VERDICT: PASS

D4 is covered. A close whose pull changes the deploy or cleanup command the question named is now refused, with nothing landed.

## Notes
- **D4 test:** `test_a_pull_that_changes_a_command_the_question_named_refuses_the_close` runs once for the deploy command and once for the cleanup command, and each case can fail.
  - It runs `--check` and sees `echo one`. It then moves the remote's base to `echo two` and rebases the branch.
  - The run must exit 1 with `done` empty. The refusal must name the command, both the old and new text, and `--check`. The local base must sit at the remote's tip, and the worktree must remain.
  - A second `--check` must then name `echo two`, and the next run must land. This covers the no-loop case.
  - The builder reports the cases red before the fix and red again with `_commands_changed()` forced to return `None`. I did not rerun that.
- **Gate:** `build/patch-1.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, scope round). I did not look up its test count, and I ran no tests myself.
- **No `checks.md` change needed:** the new test is a behaviour test, not an acceptance check.
- **Guard when the local base has no ref:** `before` is empty, so the check is skipped. That is sound, since there is no earlier base for a question to have named.
- **Docs:** the `docs/REFERENCE.md` sentence matches the behaviour.
