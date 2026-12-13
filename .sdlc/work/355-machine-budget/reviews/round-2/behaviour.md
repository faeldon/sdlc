VERDICT: PASS

The reworked machine pool does what the spec describes on the path I ran. I found nothing that needs another rework.

**Scratch repo, `[machine] slots = 10`:**
- **Stray agent:** with one slot held at 6, the lowest slot an agent may use, `check` started without waiting. That was the gate-slot bug kept from last round.
- **Two overlapping checks:** the second printed `waiting for 7 gate slots (7 of 10 in use)` and its place in line. `status` listed it under `Gate queue` as `gate (7)`, and both checks exited 0.
- **Nested check:** a `check` with `SDLC_MACHINE_HELD=1` ran while slots 7 to 9 were held.
- **Share:** every check command saw `SDLC_CPUS=7` and no `SDLC_MACHINE_HELD`.

**Other checks:**
- **Spec's named tests:** the three files passed (234 tests).
- **Inherited variable:** the four tests that failed with `SDLC_MACHINE_HELD=1` set now pass.
- **`factory.py config`:** it shows 10 slots and a gate weight of 7. It still warns that `gate_jobs` is deprecated because the base branch still sets it.
- **`vet --strict`:** 0 problems.

## Notes

- **`checks.md`, *The docs name the machine budget*:** I didn't run it. I expect exit 0: the factory README and, unchanged by this rework, `docs/REFERENCE.md` name `[machine] slots`, and `.sdlc/factory.toml` has no `gate_jobs` line.
- **Kept changes from last round:** I ran the two code ones (the gate slots and the inherited variable). The new tests for the five test items are in `tests/test_machine.py` and pass. I didn't mutate the code to see them fail. The agent wait message and the two README edits are in place. None needs raising again.
- **Decisions:** the builder's two new defaults are already D8 and D9 in `decisions.md`, so I don't raise them again.
- **Possible edge, from reading only:** `accept` and `precheck` hold a gate's weight while acceptance checks run. A `checks.md` command that itself ran `factory.py check` would then wait on its own parent's slots. This change's own check doesn't do that.
- **Scratch script:** my first two runs of `e2e.sh` were setup mistakes on my side. The first had no change worktree, so every `check` refused. The cited run is the final one.
- **Not run:** I started no real agent session (it is a paid model call), and did not run the hand gate or the board end to end. The parallel builds-and-landing load check is the person's, as the spec says.
- **Suite:** the result for this round is the gate record `build/round-2.gate.md`, which passed with `Scope: round`.

## Evidence

$ sh <tmp>/tmp.GilFHbYrEU/e2e.sh "$PWD"
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
$ SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other tests/test_factory_gate.py::test_a_check_waits_for_a_gates_slot
$ uv run --quiet --script plugins/factory/scripts/factory.py config
$ uv run --quiet --script scripts/sdlc.py vet --strict
