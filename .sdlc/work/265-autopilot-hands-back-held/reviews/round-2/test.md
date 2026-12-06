VERDICT: PASS

Both changes kept last round are made, and each has a test that fails without it.

- **The `held` signal.** `land_signals()` now raises a `held` signal, "autopilot held it: <why>". It reads each `- <stamp> held: <why>` line from the change's `runs/autopilot.md`, which `hold()` writes through `note()`. A held change therefore never reads `clear`, and the landing WAIT asks.
  - `test_a_held_ready_change_is_handed_back_at_stage_test` runs `cmd_land_check` on the real hand-back. It asserts a `held` signal naming "touches guarded paths" and `clear is False`.
  - Without the signal, `entry["signal_kinds"]` has no `held` and the `assert held` line fails.
  - `test_every_signal_has_a_kind` also writes a hold into the fixture, so the new `held` kind is covered there too.
- **The ESCALATE move.** `test_a_held_escalate_is_handed_back_at_stage_test` writes an ESCALATE `decision.md` and asserts `_stage_of(folder) == "test"` and that nothing landed. Narrowing the move to READY alone would now fail it.

## Notes

- **Extra tests, all can fail.**
  - `test_a_held_change_whose_run_is_not_done_stays_at_build` asserts that no `stage test` call was made.
  - `test_the_run_s_end_hands_back_a_held_change_it_missed` refuses the first move to `test`. It then asserts two attempts and a final stage of `test`.
- **Gate record.** `build/round-2.gate.md` reads `GATE: PASS` (`./check.sh`, exit 0, 508s). I ran no tests myself.
- **Checks.** The change has no `checks.md`.
- **Round-1 nit, still true.** `_held_change` returns `(root, steps, out)`, but its docstring says "after the whole loop". The `code` variable from `code, out = _loop(...)` is assigned and never used.
- NIT: tests/test_autopilot.py:1370: `_held_change`'s docstring ends "after the whole loop" with no verb, and its `code` variable is assigned but unused; drop `code` and finish the sentence {style S low}
