VERDICT: CHANGES

- CHANGE: tests/test_machine.py: R4, R5 and R13 have no test that a waiting step's ticket carries its real `kind` and `weight`. If `machine_slots()` called `_take_ticket()` without `kind, need` (every ticket then `gate`, weight 1), or `_hand_slot()` passed weight 1, the starvation guard would be gone and the tests would still pass, since `take_plan()` is tested only on hand-built queues and the real waits read no ticket weight above 1. Add a test in a pool of several slots that reads the ticket of a waiting gate, accept, agent and hand gate, or shows a light step staying behind a really waiting heavy one.
- CHANGE: tests/test_machine.py: R4 and R11: no test fails if `cmd_autopilot_agent()` or `cmd_seed_spec()` took no hold, because `STEPS["agent"]` covers only `cmd_agent(..., "build")`. Add both to the full-pool test (nothing starts or is written, and a `problem` names the machine's slots) and to the share test.
- CHANGE: tests/test_machine.py: R4 requires a UI role's hold to weigh 2 and start before its screenshots, but `ui-agent` is only tested by calling `agent_hold()` directly. Passing `"agent"` in `cmd_agent()`, or running `shots()` before the hold, would pass. Add a `cmd_agent()` UI review with a stand-in `shots()`: with only one slot free it must not shoot, and once free it shoots while the hold is 2.
- CHANGE: tests/test_machine.py: R8 says an agent past the wait leaves no landing step and no mend record, and names slots or memory. The test runs only task `build`, which records neither, so moving `_record_land()` or `_record_mend()` above the hold would pass, and the memory wording of `_agent_wait_problem()` is never run. Parametrize over a land task and a mend (or reask), and add a memory-pressure case that asserts `problem` names memory.
- CHANGE: tests/test_machine.py: R6 and R7: nothing fails if `machine_slots()` passed `strict=False` instead of `held > 0` to `_take_place()`. `strict` is tested only on `take_plan()`, and both nested-check tests have no ticket ahead. Add one with the agents' slots held and a live gate ticket ahead that can't fit whole, where a `check` with `SDLC_MACHINE_HELD` set still starts.
- CHANGE: tests/test_machine.py: R11: the acceptance checks' `SDLC_CPUS` is never tested through the real `_sdlc()`. The tests replace it with a stand-in (`tests/test_machine.py`'s `sdlc`, and `tests/in_process.py`'s copy, which sets the variable itself), so dropping `env[SDLC_CPUS] = str(cpus)` in `factory._sdlc()` would pass. Stub `subprocess.run`, call the real `_sdlc(..., cpus=12)` with `SDLC_CPUS=77` set, and assert the child's environment holds 12.
- CHANGE: .sdlc/work/355-machine-budget/checks.md: *The docs name the machine budget* greps the two-word phrase `[machine] slots` as one line of two prose files, so a rewrap breaks it while the text is still there. Join each file's lines and squeeze its spaces before the grep, for example `tr '\n' ' ' < docs/REFERENCE.md | tr -s ' ' | grep -qF '[machine] slots'`, and the same for the README.

## Notes

- NIT: tests/test_machine.py: nothing asserts the level a heavy step queues at for `accept` (`land`), `precheck` (`normal`) or a land-task agent (`land`); `test_each_gate_asks_its_level` covers only gate and check {tests S med}
- NIT: tests/test_machine.py: no test fails if `MACHINE_HELD` left `UNSET_FOR_SDLC`, which would hand an agent's hint to the acceptance checks `sdlc.py accept` runs {tests S low}

**Well covered**
- The weights table and the bad-`slots` values.
- The `gate_jobs` bound and the agents' room, both with real locks.
- Memory pressure across all four kinds.
- The full-pool wait and the share for gate, check, accept, precheck and the build agent.
- The "wait not counted" tests, which use a ticking clock.
- The factory and records copies of the parser, weights and `take_plan()`.

**`checks.md`, *The docs name the machine budget*** (read, not run): I expect it to pass on this build and to fail without the change, since `.sdlc/factory.toml` would still set `gate_jobs`. It leaves the tree unchanged. Its only fault is the line-bound phrase above.

**The run**
- The gate record (`build/round-1.gate.md`) says `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Seconds: 550.7`. Its last 80 lines show only plugin validation, so it gives no test count to quote.
- The builder reports 5685 passed and 61 skipped from its own `factory.py check 355`.
- I ran `uv run --group dev pytest -q -n auto tests/test_machine.py`: `86 passed in 9.75s`.
- The gaps above come from reading the code against the tests. I edited nothing, so I did not try any of those breakages.
