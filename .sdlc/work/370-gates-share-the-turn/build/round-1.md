I built 370 and left it uncommitted for the landing. A gate admitted by measured fit no longer waits for a gate turn, so with the default `gate_jobs = 1` two gates whose cores fit together now run at once. A gate on its fixed weight still takes a turn as before. The machine, queue and hand gate test files pass (433 tests), and the R11 docs check passes.

## Slices built (plan.md written first, against the code)
1. **The ticket says whether it needs a turn (R1).** `read_ticket()` in `factory.py` and in its copy in `factory_records.py` now returns `turn`. It is `False` only when the ticket holds the JSON boolean `false`, so an older writer's ticket and the hand gate's still need a turn. `_take_ticket()` takes `turn` and writes it.
2. **A gate with no turn picks slots like an accept (R2, R7).** `slot_pick()` takes `turn=True` as a keyword, and `take_plan()` passes each ticket's value. Both modules changed together.
3. **`machine_slots()` decides it (R3, R5, R6, R8).** The value is set once as the step enters: no turn exactly when the cores check applies (admitted by fit, nothing already held). It goes into the ticket and into the local `slot_pick()` call. A fit gate whose CPU reading fails mid-wait now rewrites its ticket to `turn: true` along with its fixed weight.
4. **Docs (R11).** Updated the README's *One machine budget* section and its `gate_jobs` comment, `docs/REFERENCE.md`'s measured-fit paragraph, `_gate_jobs_warning()`, and the docstrings of `gate_turns()`, `slot_pick()`, `take_plan()`, `read_ticket()`, `machine_slots()` and their copies. R11 is proved by the section "A fit gate takes no turn: the docs say so" in `checks.md`.

## Tests added, and what they prove
- `test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false` (both modules), plus three `turn` cases in `test_the_queue_copies_are_the_factorys` (R1). These failed first, as expected: no `turn` key.
- `test_machine.py::test_a_gate_with_no_turn_takes_slots_past_the_turns` (R2), and `test_a_fit_gate_never_takes_what_a_ticket_ahead_claims` (R7), each run on both modules. `test_the_weight_copies_are_the_factorys` now compares `slot_pick` for both `turn` values. These failed first: there was no `turn` keyword.
- `test_two_gates_admitted_by_fit_run_at_once` (R3), `test_a_gate_on_its_fixed_weight_still_waits_for_a_turn` (R4) and `test_a_fit_gate_that_falls_back_needs_a_turn_again` (R5) failed before the `machine_slots()` change. `test_two_fit_gates_show_as_fit_on_the_machine_line` (R10) failed too, because the second gate waited on the turn.
- `test_a_check_inside_an_agent_keeps_its_turn` (R6) and `test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait` (R8) pin behaviour that must not change, so they passed from the start.
- `test_hand_gate.py::test_the_hand_gate_waits_its_turn` now also asserts the hand gate's ticket reads `turn: True` (R9).

## Where I departed from the spec
- **R4's test.** The spec describes a fit gate held, then a fixed gate with no history that waits. That can't isolate the turn: under `gate_jobs = 1` a fixed gate weighs three quarters of the pool, so it waits on slot count as much as on the turn. The test instead uses a pool of 10 under `gate_jobs = 3`. A fixed gate, a fit gate and two more fixed gates all start, the fit gate on no turn. A fourth fixed gate then waits for a turn although three slots are free. `plan.md` records why.
- **Two 366 tests changed.** `test_a_step_starts_when_its_cores_fit` and `test_a_step_waits_while_its_cores_dont_fit` expected a fit gate's first slot to be 0. Under R2 a fit gate takes the slots past the turn first, so they now expect slot 1. `plan.md` foresaw this.
- **One formatting marker.** `_take_ticket()`'s signature carries `# fmt: skip`, as its body already did.

## The full gate
- The run through `factory.py check 370` was moved to the background after 600s, because the machine was loaded by another build. The background task later reported exit 0, but it has no foreground exit, so I don't cite it. The factory's own gate records the result.

`plan.md` is as written, plus that note on the R4 test. Nothing is left in `notes.md`.

- UNTESTABLE: none
- PERSON: 366 Verification step 2, "Gates sometimes run two at once": on a real run with two measured gates and a CPU reading, check that the second gate starts with no `waiting for a gate slot` line and that `status`'s `Machine:` line shows both by measured fit. The maintainer runs this.

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
$ uv run --group dev pytest -q tests/test_machine.py::test_a_step_starts_when_its_cores_fit tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
$ sh /tmp/sdlc-370/check-r11.sh
