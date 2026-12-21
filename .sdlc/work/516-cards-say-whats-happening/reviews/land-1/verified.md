- KEPT: ux: C1: scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix it, then land again" while the factory is patching. While `entry["patching"]` is set, the row and its hover should say the patch round is running and to wait for it. Leave `column()` and `needs_of()` alone, and add a test with both a land stop and a running round.

## Notes

I ran no tests; I settled this by reading the code.

- **The stop survives the round:** `patch_round.cmd_patch()` writes only the ask record and never touches `runs/land-step.md`, so `land_stop` stays set.
- **The row still shows:** `needs_of()` still names the stopped landing at `test` or `shipped`, so `column()` puts the card under Needs you. `yours()` then takes its `stop` branch first and never looks at `patching`.
- **The card contradicts itself:** the row's `command` comes from `entry["next"]`, which the change's R16 already words as "the factory is patching it… wait". The row's words say to fix and land again.
- **Not pre-existing:** `yours()` is older, but this change added the `patching` reading and fixed the same wrong advice in the next step only.
- **No test covers it:** none of the matches for `land_stop` or `patching` in `tests/test_board.py` that I looked at combines a stopped landing with a running round in the row's words.

A related gap is already filed and is not part of this change's rework: `status`'s Landing line for a put-back change mid-patch (`notes.md`, seed 2026-12-22-5).
