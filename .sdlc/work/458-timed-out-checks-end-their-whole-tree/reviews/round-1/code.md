VERDICT: PASS

## Notes
- NIT: tests/orphans.py:30: `assert_gone` kills the grandchild on failure with a bare `os.kill(pid, 9)`. Use `signal.SIGKILL`, or guard it with `contextlib.suppress(ProcessLookupError)`, in case the process exits between the `alive()` check and the kill. {tests S low}
- Done well:
  - Every requirement has code behind it. All four host-command call sites (`_run_check`, `_run_setup`, `cmd_accept`, `cmd_gate`) now start the command in its own process group and end the whole group through `_communicate_whole()` on a timeout or Ctrl-C.
  - The `TimeoutExpired` is re-raised carrying the output read, so the existing `Exit: timeout` and `timed out after` records keep working.
  - `child_env()` is still passed in the `Popen` call itself, and `_git_forget()` runs in a `finally`.
  - The memory-stub fix works in two layers: a session-scoped switch beneath each test's own patches, and `monkeypatch.context()` in place of `undo()`. The test also asserts the stub is still in place afterwards.
  - The copies of `_kill_group`, `_own_group` and `_communicate_whole` are pinned by `tests/test_windows.py`, and `NO_REF_MOVES` in `tests/test_git_reads.py` was updated.
- D1 is an open `[default]` (leave the `command-run` wrapper out of this change), and I agree with it.
- I read the diff and `build/round-1.gate.md`, which shows the round gate green (`Scope: round`, exit 0). I ran no tests and none of `checks.md`.
- I did not open the new tests themselves; I judged them from the diff stats and the plan's test list.
