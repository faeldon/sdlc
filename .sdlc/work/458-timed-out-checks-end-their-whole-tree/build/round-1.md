The build is done and left uncommitted. A check that times out now ends its whole process tree, not just the `sh` it started. The suite can no longer stall on the machine's real memory. The new tests and the affected ones pass, and so do ruff check and ruff format --check.

**Slices built** (`plan.md` written first; Tier 1, but it touches more than a couple of files):

1. **The factory's gate, `check` and worktree setup.** `factory.py` gets copies of `sdlc.py`'s `_kill_group()`, plus two new helpers that I put in both scripts:
   - `_own_group()` starts the command in its own process group (`start_new_session`, or `CREATE_NEW_PROCESS_GROUP` on Windows).
   - `_communicate_whole()` ends the whole group on a timeout or a Ctrl-C, then raises the same exception as before. A timeout still carries the output read so far.

   `_run_check()` (both the captured and the pass-through path) and `_run_setup()` now use `Popen` with these. `child_env()` is still passed in the `Popen` call itself, and `_run_check()` still returns a `CompletedProcess`. After the child ends, each also clears the git memo again (`finally: _git_forget()`), as the landing probe does; `test_git_reads` requires this for any `Popen` child.
2. **`sdlc.py`'s `accept` and hand `gate`** use the same path. `_sh()`, `host_env()`, `SDLC_CPUS` and the existing timeout handling are unchanged. `_kill_group()` now returns its last read of the output, so the record keeps the output's tail on Windows too. Landing's pinned copy changed the same way; its callers ignore the return value. `_host_scope()` now uses `_own_group()` instead of building the dict itself.
3. **Ctrl-C.** A `KeyboardInterrupt` ends the group, then is raised again.
4. **Pins.** Factory's three copies and `CASE_KILL_GRACE` are pinned to `sdlc.py`'s, and `signal` is imported only inside `_kill_group()`. Factory's `_kill_group` is added to `NO_REF_MOVES`.
5. **Memory.** `conftest.py` now sets `SDLC_NO_MEMORY_READING=1` once per session, beneath each test's own patches, the same way `git_identity` sets git's config. `memory_pressure()` checks that switch in-process. So a test's own `undo()` can't turn memory reading back on. This covers all eight tests that call `undo()` partway, not just the one that stalled. `test_measuring_never_changes_a_step` also now scopes its first half with `monkeypatch.context()` and asserts the stub is still there afterwards.

**Tests added:**
- `test_a_timed_out_check_ends_its_whole_tree[gate|check]`: `_run_check` ends the grandchild, and the captured path keeps its partial output.
- `test_a_timed_out_gate_records_its_tail_and_frees_its_slots`: the gate still records `Exit: timeout` with the output's tail, and every slot is free afterwards.
- `test_a_ctrl_c_ends_the_whole_tree`
- `test_a_timed_out_setup_ends_its_whole_tree`
- `test_accept_timing_out_ends_its_whole_tree`
- `test_a_timed_out_hand_gate_ends_its_whole_tree`
- `test_the_factory_s_group_kill_is_sdlc_s`: the copies match.
- `test_a_tests_own_undo_keeps_the_memory_reading_off`

The new `tests/orphans.py` holds the shared command that leaves a grandchild behind and the poll that waits for it to be gone. The tree-kill tests are POSIX-only, because Git for Windows' `sh` gives no `$!` to signal. The memory test and the pin are marked `portable`.

**What I saw fail first:** all seven tree-kill tests failed for the reasons expected. The grandchild outlived the timeout, and `_own_group` didn't exist yet. The memory guard failed on `SDLC_NO_MEMORY_READING` being unset after `undo()`. My first run of the affected modules then failed `test_every_child_process_empties_the_memo` (1 of 835), which is how I found the missing `_git_forget()` after a `Popen` child. All are green now.

**Named tests:** the 16 named tests below ran, 20 passed (the gate test runs twice, and `test_each_outcome_is_recorded` is parametrized). Earlier, the eight affected modules passed in full: 834 passed plus the memo-rule failure above, then 1154 passed after the fix (different module sets).

**Changes to `plan.md` during the build:** I added the memo clearing in `_run_check` and `_run_setup`. Landing's `run_probe()` is left as it was, and I named where the pin test lives.

**`notes.md`:** nothing.

- DECISION: [default: scope] Leave the agent's per-command wrapper (`command-run`) out of this change, the intent's open question. Going ahead with leaving it unless told otherwise.
  - OPTION: leave it — `command-run` sets no timeout of its own, so only the Bash tool's own timeout ends it; this change stays the four call sites the intent names
  - OPTION: give it the same process-group start — it would end its tree if the harness kills only the wrapper, but it changes how every agent command is started, which no test here covers
  - WHY: the intent's Outcome names only the four commands that run under a timeout of their own, and `command-run` has none

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_a_timed_out_check_ends_its_whole_tree tests/test_factory_gate.py::test_a_timed_out_gate_records_its_tail_and_frees_its_slots tests/test_factory_gate.py::test_a_ctrl_c_ends_the_whole_tree tests/test_factory_gate.py::test_a_check_past_the_timeout_is_killed tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree tests/test_acceptance.py::test_accept_times_out tests/test_hand_gate.py::test_a_timed_out_hand_gate_ends_its_whole_tree tests/test_hand_gate.py::test_each_outcome_is_recorded tests/test_windows.py::test_the_factory_s_group_kill_is_sdlc_s tests/test_windows.py::test_the_landing_probe_s_copies_are_sdlc_s tests/test_suite_shape.py::test_a_tests_own_undo_keeps_the_memory_reading_off tests/test_machine.py::test_measuring_never_changes_a_step tests/test_git_reads.py::test_every_child_process_empties_the_memo tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_every_core_host_command_gets_host_env
$ uv run --group dev pytest -q -n 4 tests/test_machine.py tests/test_suite_shape.py tests/test_git_reads.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_hand_gate.py tests/test_modules.py tests/test_windows.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
