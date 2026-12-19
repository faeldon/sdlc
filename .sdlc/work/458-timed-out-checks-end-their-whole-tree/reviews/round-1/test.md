VERDICT: PASS

I reviewed the diff and the tests only. I ran no test myself. The round gate's record, `build/round-1.gate.md`, says `GATE: PASS` for `./check.sh --round` (Scope: round, exit 0, 368.6 s). I did not read its test count.

The intent is Tier 1, so there are no numbered `R<n>` requirements. I checked its three Outcomes against the plan's Tests section.

**Outcome 1: the whole group is ended, with a grandchild-survival test for each call site**
- Factory `_run_check()`, both branches: `test_a_timed_out_check_ends_its_whole_tree`, parametrized over `capture`. It starts a real `sleep 60` grandchild and polls until it is gone (`orphans.assert_gone`). The capture case also asserts the output read so far is kept on the `TimeoutExpired`. The test fails if the `sh` alone is killed.
- `_run_setup()`: `test_a_timed_out_setup_ends_its_whole_tree`. It also asserts the result is still `exit None` with `timed out after 0.5s`.
- `sdlc.py accept`: `test_accept_timing_out_ends_its_whole_tree`.
- `sdlc.py` hand `gate`: `test_a_timed_out_hand_gate_ends_its_whole_tree`.
- Ctrl-C: `test_a_ctrl_c_ends_the_whole_tree`. It injects a real `KeyboardInterrupt` into `communicate`, asserts the group is gone, and asserts the interrupt is re-raised. It calls `_communicate_whole` directly, so it covers the helper but not each call site's handling of an interrupt. That is acceptable.

**Outcome 2: the record and the slots**
- `test_a_timed_out_gate_records_its_tail_and_frees_its_slots` asserts `exit == "timeout"`, the output tail in the record, `timed out after 0.5s`, and slot 0 free again afterwards.
- The existing timeout tests stay in place.

**Outcome 3: memory**
- `test_a_tests_own_undo_keeps_the_memory_reading_off` calls `undo()` and then asserts the switch is still set and `memory_pressure()` is None in both scripts.
- `test_measuring_never_changes_a_step` now scopes its first half in `monkeypatch.context()`. It asserts `memory_pressure() is None` between the halves, so a regression would fail.

**Copies and pins**
- `test_the_factory_s_group_kill_is_sdlc_s` compares `_kill_group`, `_own_group` and `_communicate_whole` to `sdlc.py`'s, checks that `CASE_KILL_GRACE` has the same value, and checks there is no top-level `import signal`.
- `NO_REF_MOVES` gained `factory.py::_kill_group`.
- `landing.py`'s pinned `_kill_group` copy is covered by the existing `test_the_landing_probe_s_copies_are_sdlc_s`.

**Notes**
- No `checks.md` exists, and none is needed: every outcome is covered by a suite test that fails if the change is reverted.
- The change adds no reader of agent-written text.
- The grandchild tests are POSIX-only. The ones that need `$!` carry a skip or a docstring noting it. The `_run_check` and setup tests have no explicit `skipif`; they rely on the portable subset excluding them, since they aren't marked `portable`.
- Because they aren't marked `portable`, CI's Windows job never runs the group-end behaviour. The pin tests keep the copies identical, but the Windows `taskkill` branch itself is not exercised. That matches the intent's stated limit.

- NIT: tests/test_factory_gate.py:1140: the `_run_check` group-kill tests have no explicit `skipif` for Windows, unlike `test_accept_timing_out_ends_its_whole_tree`. They are safe only because they aren't marked `portable`. {tests S low}

Test command run: none.
