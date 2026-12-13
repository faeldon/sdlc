- KEPT: code: C1: plugins/factory/scripts/factory.py:4893: a gate may lock only slots 0 to 6 on a pool of 10, so one agent left on slot 6 holds it off with 9 slots free, although the spec's Design lets a gate or accept lock any slot; fix it, keeping the `gate_jobs` bound, in `factory_records.py`'s copy too, and test one agent on slot `gate-1`
- KEPT: code: C2: tests/conftest.py:43: with `SDLC_MACHINE_HELD=1`, as in every agent session, four slot and memory wait tests fail; clear the variable in an autouse fixture
- DROPPED: test: C3: tests/test_machine.py: no test reads a waiting step's ticket kind and weight — `take_plan()` takes as many slots as the step's own ticket says, so a ticket left at weight 1 fails 7 tests (I ran that mutation in memory), and `test_the_hand_gate_takes_a_gates_weight` would by its assertions catch the hand gate's
- KEPT: test: C4: tests/test_machine.py: nothing fails if `cmd_autopilot_agent()` or `cmd_seed_spec()` took no hold; add both to the full-pool test (nothing starts or is written, `problem` names the machine's slots) and to the share test
- KEPT: test: C5: tests/test_machine.py: no `cmd_agent()` test of a UI review shows it holds weight 2 and takes it before `shots()`; add one with a stand-in `shots()`
- KEPT: test: C6: tests/test_machine.py: the past-the-wait agent test runs only `build`, so the "no landing step, no mend record" part of R8 and the memory wording are untested; add a land task, a mend or reask, and a memory case
- KEPT: test: C7: tests/test_machine.py: nothing fails if `machine_slots()` passed `strict=False`; add a nested `check` that still starts behind a live gate ticket that can't fit whole
- KEPT: test: C8: tests/test_machine.py: the real `_sdlc()` setting `SDLC_CPUS` for the acceptance checks is untested, since both stand-ins replace it; stub `subprocess.run` and assert the child's value over an existing one
- DROPPED: test: C9: checks.md: the docs check greps `[machine] slots` on one line, so a rewrap could break it — each file names it on more than one line, a rewrap would have to split every one, and the check is run only for this change's landing
- KEPT: ux: C10: plugins/factory/scripts/factory.py:5225: a full agents' share prints `waiting for an agent slot (4 of 10 in use)`, which doesn't say the agents' room is full or how big it is; say both
- KEPT: docs: C11: plugins/factory/README.md:306: "none records anything" is wrong for a build round's gate, which writes a vouched `runs/parked.md`; separate it from the landing's gate, which stops the train, and from `check`, `agent`, `precheck` and `accept`
- KEPT: docs: C12: plugins/factory/README.md:326: *The gate queue* still speaks only of gates for the 30-minute rise, pre-emption, the place line and `urgent`, which now apply to every waiting step, agent sessions included

## Notes

- **C1:** confirmed by reading `slot_range()` and `take_plan()`. With slot 6 held, a gate has 6 available slots and needs 7. New agents take the top slots and can keep starting meanwhile. For whoever fixes it: the fallback of returning `range(slots)` when `gate*(gate_jobs+1) > slots` keeps the gate bound, but leaves the fragmentation the change itself names for `gate_jobs = 2`.
- **C2:** I ran the four named tests from `test_factory_park.py` and `test_factory_gate.py`. All 4 pass with the variable unset and all 4 fail with it set to 1. It is in `untouched`, but kept, because this change introduces the variable that breaks them.
- **C3:** I ran `tests/test_machine.py -k "bounds_the_gates or never_fill or waits_for_its_weight"` with `_take_ticket` patched in memory to drop `kind` and `weight`: 7 failed, 8 passed. The hand-gate half I settled by reading the test, without running it.
- **C4 to C8:** settled by reading `tests/test_machine.py` and searching the other test files. I didn't run a mutation for any of them.
- **C9:** settled by reading the check and the docs diff. I didn't run the check's command.
- **Gate:** I didn't run it. `build/round-1.gate.md` records PASS with `./round-check.sh` (scope: round). Its tail shows no test count.
