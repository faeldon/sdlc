VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/factory.py:5641: no test fails if `turn=turn` is dropped from `mine = slot_pick(...)`. The spec's Design says a fit gate that could take a slot past the turns still reads memory, so add a case beside `test_a_gate_with_no_turn_free_never_reads_memory` with a fit gate, the turn held and a ticket ahead claiming the free slots, asserting memory is read {tests S med}

**Coverage, by requirement.** Each has a test or a check:

| Requirement | Proof |
|---|---|
| R1 | `test_a_ticket_needs_a_turn_unless_it_says_false` (both modules), plus the three `turn` cases in the copies test |
| R2 | `test_a_gate_with_no_turn_takes_slots_past_the_turns` (both modules), and `test_the_weight_copies_are_the_factorys` for both `turn` values |
| R3 | `test_two_gates_admitted_by_fit_run_at_once` |
| R4 | `test_a_gate_on_its_fixed_weight_still_waits_for_a_turn` |
| R5 | `test_a_fit_gate_that_falls_back_needs_a_turn_again`, which fails if only `weight` is rewritten |
| R6 | `test_a_check_inside_an_agent_keeps_its_turn` |
| R7 | `test_a_fit_gate_never_takes_what_a_ticket_ahead_claims` (both modules) |
| R8 | `test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait` |
| R9 | the new `turn is True` assertion in `test_the_hand_gate_waits_its_turn` |
| R10 | `test_two_fit_gates_show_as_fit_on_the_machine_line` |
| R11 | the `checks.md` section |

- R8's test, and the slot and wait half of R6's, pin behaviour that must not change. That is what those requirements ask for.
- R4's test departs from the spec's wording: it uses `gate_jobs = 3`, so only the turn can make the fourth gate wait. That is a stronger proof than the setup the spec describes.
- The two changed 366 assertions (slot 0 to slot 1) follow from R2.

**`checks.md`, "A fit gate takes no turn: the docs say so".** I did not run it. I expect it to pass on this tree and to fail without the change, because its positive greps look for wording only the change adds. It joins lines and squeezes spaces, so a rewrap won't break it, and it only reads files.

**Gate.** `build/round-1.gate.md` records `GATE: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. The output it keeps does not include pytest's count.

**The builder's evidence.** It records one run of `2 failed, 431 passed`: the two 366 assertions above. After the edit, those two tests ran as `2 passed`.

**What I ran.**

`uv run --group dev pytest -q -n 1 tests/test_machine.py -k "no_turn or two_gates_admitted or fixed_weight_still or falls_back_needs or inside_an_agent_keeps or no_room_gives_up or two_fit_gates or ticket_ahead or weight_copies"`

It gave `20 passed in 18.55s`.
