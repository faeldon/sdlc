VERDICT: PASS

## Notes
- Every requirement I walked has code and a test. The wording moves to land-first in the root README, the factory README, `factory.py`'s `cmd_ready` docstring and `ready` command help, and the build, decide, land and status skills.
- `test_no_factory_hand_off_says_ready_to_ship` and `test_the_build_report_names_land_before_ship` both pass.
- The one landing conflict, in land's `description:`, was resolved correctly. 275's clause is kept and 281's one-word edit is applied on top of it.
- The land change is only that one `description:` edit, and it fits the "Not for a change built by hand" clause beside it.
- The new test reads each file with whitespace collapsed, so a line wrap can't hide a match. It also pins that build's description and the README's factory bullet name land before `/sdlc:ship`.
- NIT: tests/test_skills.py:2655: `SHIP_HAND_OFF_RE` catches only "ready to ship" and "order to ship them". A phrase such as "ready for shipping" would get past it. {tests S low}
- Ran: the two named tests above, in the foreground. I did not run the gate; I did not open `build/land-1.gate.md`, so I haven't confirmed its result.
