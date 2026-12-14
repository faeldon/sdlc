VERDICT: PASS

## Notes

- NIT: tests/test_machine.py:3052: no `take_plan(..., strict=True)` case has a fit gate waiting on cores whose whole weight doesn't fit. Moving the turn removal above the `strict` `continue` would therefore fail no test, though the plan's D1 step says the turn is kept only when the whole weight fits {tests S low}

**Kept changes, all made:**
- **R1 guard:** the line now reads `turn = not (kind == "gate" and ...)`. `test_only_a_gate_admitted_by_fit_skips_its_turn[accept|agent]` covers it. It asserts both `admitted == "fit"` and a written `turn: true`, so it can't pass through the fixed-weight path.
- **README parenthesis (the behaviour and docs findings):** it now reads "(one gate on its fixed weight at a time by default)". The R11 section of `checks.md` greps for the new wording and for the absence of the old.
- **Round 1's nit:** `test_a_fit_gate_with_the_turn_held_still_reads_memory` was added. An `accept` ahead claims the free slots, so the memory read depends on `turn=turn` reaching `slot_pick()`.

**D1, new in this rework:**
- `test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind` runs on both modules. It covers the `cpu`, `slots` and no-cause cases, an `accept` behind, and a gate that needs a turn ahead.
- `test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores` covers it through `machine_slots()`.
- By reading the code, both would fail without the two added lines in `take_plan()`, because the fixed gate would take slot 0 and start.

**`checks.md`, "A fit gate takes no turn: the docs say so":** I did not run it. I expect it to pass on this tree and to fail without the change. It joins lines before grepping, and it only reads files.

**Gate:** `build/round-2.gate.md` records `GATE: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. The output it keeps shows no pytest count.

**What I ran:** `uv run --group dev pytest -q -n 1 tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or waiting_on_cores_keeps_the_turn or ahead_of_a_fit_gate_waiting_on_cores"` gave `6 passed in 28.23s`.
