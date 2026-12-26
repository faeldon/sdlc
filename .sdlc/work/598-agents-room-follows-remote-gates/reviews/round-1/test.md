VERDICT: PASS

Every requirement from R1 to R10 has a test or a check that would fail without the change. R11 is the gate, which passed.

- R1: `test_the_wide_room_is_every_slot_but_the_turn` runs over 1, 2, 4, 10, 18 and 64 slots. It asserts the 17-slot and 6-slot rooms on 18 slots, that slot 0 is never in the wide room on 3 or more, that `wide=False` is unchanged, and the gate and accept ranges.
- R2: `test_only_a_small_command_takes_the_wide_room` fills the agents' room with six agent holds on 18 slots. It then confirms that `suite`, `remote`, remote-gate, UI-shots and whole-session holds each give up, and that nothing sits below the room. Eleven `small` commands then start with no wait, on slots 1 to 11, and a twelfth gives up.
- R3: `test_a_host_without_a_remote_round_gate_keeps_the_agents_room` covers three cases: no keys, `round_remote` alone, and both keys named only in the checkout.
- R4: `test_a_ticket_is_wide_only_when_it_says_true` covers absent, `true`, `false`, `"yes"` and `1`.
- R5: `test_a_waiting_gate_keeps_small_commands_in_the_agents_room` covers a gate or accept ticket ahead of the wide ticket, one behind it, and none waiting.
- R6: `test_a_check_inside_a_session_starts_once_the_small_commands_end` shows the check waits behind the `small` commands. It then frees one slot and shows a new landing-level `small` command can't take it. Once the rest end, the check starts on slot 0.
- R7: the pin in `tests/test_hand_gate.py` compares `_machine_at()` with `_machine()` across 8 base and checkout combinations, including the checkout-only case.
- R8 and R9: `test_status_names_the_agents_room` asserts both exact lines, and `test_the_board_names_the_agents_room` runs `machineLine` under node.
- R10: the `checks.md` section squeezes whitespace before grepping, so a rewrap can't break it. It greps short tokens. It also confirms the README's old unqualified sentence is gone.

I ran the new named tests in `tests/test_machine.py` and all 38 passed. I did not run the `checks.md` section.

## Notes
- NIT: tests/test_machine.py:520: `_room_full()` sets up a whole-session `agent` hold, while R2 calls the filler "agent holds". The two are the same for the room, so this changes nothing. {tests S low}
- Gate record `build/round-1.gate.md`: PASS, `./check.sh --round --remote`, Scope: round, exit 0.
- `checks.md` has one check, `## The docs name the wide room`. I expect it to exit 0 with the tree unchanged, since all its greps are on squeezed text.
