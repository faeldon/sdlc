VERDICT: PASS

## Notes
- The change has no `checks.md`, so I read none and expect nothing from it.
- The spec describes no command to run. I ran the closest path, the tests that exercise it through `machine_slots()` and through `cmd_accept()` and `cmd_precheck()`.
- Each Outcome point matches the code:
  - A short block adds its row only when the caller sets `done["ran"]` and the block leaves without raising (`ended and _ran(done)`).
  - `accept_ran()` is true only when there are checks, no problem stopped them, and each gave an exit with no timeout.
  - Other steps still pass no `done`, so their short blocks add nothing, as before.
  - The row shape is unchanged.
- I left the gate alone: its record, `build/round-1.gate.md`, shows PASS.

## Evidence
I ran `uv run --group dev pytest tests/test_machine.py -n 1 -k "short or accept_ran or marked or under_the_floor or instant"`. It selected 13 tests and all passed.

- **Short block, marked and unmarked:** a marked short `accept` block adds a row with 0.5 cores and no extra fields. The same block unmarked adds none.
- **Raised block:** a marked block that raised adds none.
- **Timed-out check:** a check that timed out adds no row.
- **Measured fit:** after `HISTORY_MIN` marked `accept` or `precheck` runs, `measured_cores()` reads and `fit_weight()` gives 1 slot, below the fixed weight.
- **Floor for unmarked blocks:** the existing floor tests still pass.
