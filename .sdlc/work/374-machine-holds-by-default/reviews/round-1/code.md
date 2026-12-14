VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:7565: `hook_settings()` puts `str(hook)` into the hook's `command` without quoting it, and a `command` hook is run by a shell. The wrapper lives in the git common dir, so a repo path containing a space (or `(`, `&`, `$`) makes the hook fail with "not found". The call's own timeout is then silently not raised, so R7 and R8 have no effect on that host, and per-command holds are now the default. The hook also passes through the session's prefix to `_run_unheld()`, which runs it with `bash -c`, so it splits there too. Fix: use `"command": shlex.quote(str(hook))`. In `tests/test_machine.py`, make `_hook_of` return the command string and have `test_a_per_command_session_raises_its_calls_timeouts` run it as `["sh", "-c", command]` rather than `[str(hook)]`, with a git common dir whose path contains a space. Today the test runs the file directly, so it can't catch this.

## Notes

**Requirements.** I found code for each of R1–R17. R1–R16 have tests, and R17 is covered by `checks.md`. R7 works only for paths that need no quoting, which is the finding above.

**Done well**
- The three prefix fixtures were captured from a real `claude`, and `notes.md` records how. They confirm that the old regex missed heredoc and redirect calls.
- The hand gate's hold and cause copies are pinned by behaviour against the factory's own readers and dead-hold clearer.
- With holds on by default, a UI reviewer's screenshots still take their own weight, because the session holds none.

**What I ran**
- I did not run the gate or any pytest test. I read `build/round-1.gate.md`: PASS, `./round-check.sh`, `Scope: round`.
- To check the finding, I made a script in a directory named `q a` under `$TMPDIR`, ran `sh -c "$TMPDIR/q a/h.sh"` and got exit 127 ("No such file or directory"). I then removed the directory.
- I did not observe Claude Code itself launching the hook. That it runs a `command` hook through a shell is from my knowledge of the harness. `notes.md` also records that hooks pass through the prefix.
