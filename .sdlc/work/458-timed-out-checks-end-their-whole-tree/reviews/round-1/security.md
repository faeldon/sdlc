VERDICT: PASS

## Notes

**Trust boundaries.** The commands involved are the host's `[commands] check` and `round_check`, `worktree_setup`, the acceptance checks in `checks.md`, and the hand gate's `check`. Each was a host command run through `_sh()` before this change, and it still is. The change doesn't alter what runs, its argv, its working directory or its environment (`child_env(cpus)` plus `extra`, `host_env()` with `SDLC_CPUS`, `child_env()`). It changes how the process starts and what happens on a timeout or a Ctrl-C. No new input reaches a shell, a path or `eval`. No secret, dependency or model output is involved.

**STRIDE on what changed:**
- **Tampering and elevation of privilege:** none new. The new session or process group only isolates the command's own children. `os.killpg(proc.pid, SIGKILL)` targets the group that `start_new_session` created, and its id equals the `sh`'s pid. That pid stays reserved while the `sh` is unreaped, which is always the case after a `TimeoutExpired`. On Windows, `taskkill /T /F /PID` runs while Popen still holds the process handle, so the pid can't be reused.
- **Denial of service:** this change reduces it. Before, a timed-out check left its `uv`, pytest and xdist children running, holding memory and CPU. Now the whole group is ended. The slots the check held are freed, which `test_a_timed_out_gate_records_its_tail_and_frees_its_slots` checks.
- **Repudiation:** the timeout record is kept. `Exit: timeout` and the output's tail still appear, and `_communicate_whole()` copies the output read so far onto the re-raised `TimeoutExpired`, as `subprocess.run` did.
- **Destructive operations:** the kill reaches only the group the script started itself. A host command that calls `setsid` to leave the group can escape the kill, which only matters for cleanup. It isn't a security boundary, since the host's command is trusted by contract.

**Low / Info:**
- **Low (theoretical):** on the `BaseException` path of `_communicate_whole()` (a Ctrl-C), the interrupt can land after `communicate()` has already reaped the `sh`. `_kill_group()` would then call `killpg(proc.pid)` on a group whose leader is gone. If no member of that group is left, the pid could in principle belong to a new, unrelated process-group leader. The window is microseconds and needs a pid wrap on top. The same exposure already exists in `_host_scope()` and in `landing.py`'s probe, so this change doesn't widen it. Not worth a fix here.
- **Info:** a Ctrl-C now ends the host's command with SIGKILL, where before the terminal sent SIGINT. The command gets no chance to clean up its own temp files or locks. This is a behaviour change the intent accepts. It isn't a security issue.
- **Info:** D1, which leaves `command-run` out of this change, has no security cost. The Bash tool's own timeout bounds it, as before.

**Done well:**
- The three helpers live once per script. `test_the_factory_s_group_kill_is_sdlc_s` pins the copies and checks that `signal` is imported only inside the function.
- `landing.py`'s copy was kept in step with the others.
- `_git_forget()` runs in a `finally`, so a ref moved during a timeout is still forgotten.
- The memory switch now sits under a session-scoped `MonkeyPatch`, so a test's own `undo()` can't remove it.

**What I checked and ran:**
- Read `intent.md`, `decisions.md` and `build/round-1.gate.md`. The round gate passed: `./check.sh --round`, exit 0.
- Read the full diff and the new `tests/orphans.py`.
- Grepped for every caller of `_kill_group`, `_own_group` and `_communicate_whole`, and for every use of `SDLC_NO_MEMORY_READING`. The switch predates this change.
- Ran the new tests in the foreground with one worker (`SDLC_CPUS=1`, `-p no:xdist`). All 7 passed in 4.82 s: the gate and `check` timeouts, the Ctrl-C case, the setup timeout, the hand-gate timeout, the accept timeout, and the copy pin.
