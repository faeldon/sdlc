VERDICT: PASS

The change does what the intent says. In `_hand_slot()` (`scripts/sdlc.py`), the memory and slot timeout checks now sit below the lines they used to precede. That is the order `machine_slots()` uses.

- **Memory branch:** `MemoryTimeout` is now raised after the memory line.
- **Slot branch:** `SlotTimeout` is now raised after the waiting line and the place-in-line line.
- **Unchanged:** both checks stay before their sleep. The grace, the poll, the limits, the lines and the refusals are as they were. A gate that finds its slot within the grace still says nothing.

No intent requirement is missing code or a test. This is a Tier 1 change with no `spec.md`, so I read the requirements from the intent's Outcome.

## Notes
- **Does the new test fail on the old code?** It should, every time. With a limit of 0 and the old order, `SlotTimeout` is raised before any line prints, so the test's first assertion on the waiting line fails. The memory case fails the same way. I read this from the diff and did not run it on the old code.
- **What does the new test cover?** `test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for` covers the slot wait and the memory wait. It asserts the exact line printed and that no ticket is left. It needs no short sleep and no guess at speed.
- **The three existing tests:** their limits are not raised. I did not rerun them, and the gate record shows the whole round's tests passing.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (attempt 1, scope round, `./check.sh --round --remote`). I did not run the gate or any test myself.
- **Comments and readers:** the diff adds no comments and no reader of agent-written text.
