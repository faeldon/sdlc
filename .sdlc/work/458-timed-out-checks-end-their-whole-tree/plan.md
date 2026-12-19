# Plan — 458 A timed-out check ends its whole process tree

## Files to change

- `scripts/sdlc.py`: a new `_communicate_whole(proc, timeout)` beside `_kill_group()`: the
  process's `communicate()`, and on any exception (a timeout, a Ctrl-C) `_kill_group(proc)` before
  re-raising; a `TimeoutExpired` gets the output the group's last read gave, so the record keeps
  its tail on Windows too. `_kill_group()` returns that read (`(stdout, stderr)`, or None); its
  existing callers ignore it. `_own_group()` gives `Popen` the process-group start
  (`start_new_session`, `CREATE_NEW_PROCESS_GROUP` on Windows); `_host_scope()` takes it in place of
  its inline dict. `cmd_accept()` and `cmd_gate()` move from `subprocess.run(..., timeout=)` to
  `subprocess.Popen(..., **_own_group())` and `_communicate_whole()`, keeping `_sh()`,
  `host_env()`, `SDLC_CPUS` and their `except subprocess.TimeoutExpired` exactly as they are.
- `plugins/factory/scripts/factory.py`: copies of `_kill_group()`, `_own_group()`,
  `_communicate_whole()` and `CASE_KILL_GRACE`; `_run_check()` (both `capture` and pass-through)
  and `_run_setup()` move onto them, `child_env()` still given in the `Popen` call itself, so
  `tests/test_modules.py`'s check of every host child's `env=` still reads it. `_run_check()`
  still returns a `CompletedProcess` and raises what `subprocess.run` raised. Each empties the
  git memo again once its child has ended (`finally: _git_forget()`), as the probe does, which
  `tests/test_git_reads.py`'s rule for a `Popen` child asks.
- `plugins/factory/scripts/landing.py`: its pinned `_kill_group()` copy takes the same return;
  `run_probe()` is left as it is.
- Pins: `tests/test_windows.py` pins factory's copies to `sdlc.py`'s (and `CASE_KILL_GRACE`'s
  value, and no top-level `import signal`); `tests/test_modules.py`'s `OWN_ENV` already names
  `_kill_group`; `tests/test_git_reads.py`'s `NO_REF_MOVES` gets `("factory.py", "_kill_group")`.
- `tests/conftest.py`: `SDLC_NO_MEMORY_READING=1` set once a session beneath every test's own
  patches, as `git_identity` sets git's config, so no test's `monkeypatch.undo()` can turn the
  memory reading back on (`memory_pressure()` reads that switch in-process). The per-test stub
  stays; `real_memory` tests still `delenv` it on their own monkeypatch.
- `tests/test_machine.py`: `test_measuring_never_changes_a_step` scopes its first half's patches
  with `monkeypatch.context()` rather than `undo()`.
- `tests/orphans.py` (new): the shared grandchild command and the poll that it is gone.

## Work order

1. **Factory `_run_check()`**: red test (a check whose `sh` backgrounds a `sleep` and waits;
   `GATE_TIMEOUT` 0.5; after the `TimeoutExpired`, the `sleep` is gone), then the copies and the
   move. Same for the pass-through branch, and the `gate` record still `Exit: timeout` with the
   output's tail.
2. **Factory `_run_setup()`**: red test with `SETUP_TIMEOUT` patched, then the move.
3. **`sdlc.py accept` and hand `gate`**: red tests beside their timeout tests, then the move.
4. **Ctrl-C**: a test that a `KeyboardInterrupt` in `_communicate_whole()` ends the group and is
   re-raised.
5. **Pins** of the copies.
6. **Memory**: red guard test (a test's own `undo()` leaves `SDLC_NO_MEMORY_READING=1` and
   `memory_pressure()` None), then conftest; then `monkeypatch.context()` in the machine test.

## Tests

- Outcome 1 (group ended): `test_a_timed_out_check_ends_its_whole_tree` (factory, both
  branches), `test_a_timed_out_setup_ends_its_whole_tree`,
  `test_accept_timing_out_ends_its_whole_tree`, `test_a_timed_out_hand_gate_ends_its_whole_tree`,
  `test_a_ctrl_c_ends_the_whole_tree`.
- Outcome 2 (record and slots): the existing timeout tests (`Exit: timeout`, `timed out after`)
  stay green, and the factory gate test also asserts every slot is free afterwards.
- Outcome 3 (memory): `test_a_tests_own_undo_keeps_the_memory_reading_off`, plus the rewritten
  `test_measuring_never_changes_a_step`.
- Copies: `tests/test_windows.py::test_the_factory_s_group_kill_is_sdlc_s`, and
  `test_the_landing_probe_s_copies_are_sdlc_s` for landing's `_kill_group()`.

## Rollback

Nothing written outside the repo: `git revert` undoes it all.
