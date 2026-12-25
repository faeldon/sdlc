VERDICT: PASS

The change meets the intent. The gate record `build/round-1.gate.md` is green. I ran the new named tests in the foreground, and 11 passed.

- **Mark and recorder:** `cmd_accept()` and `cmd_precheck()` set `done["ran"]` only when `accept_ran()` is true, and `machine_slots()` yields it back to `_use_end()` only if the block left without raising.
- **`accept_ran()` against `sdlc.py accept`'s JSON:**
  - It needs at least one check, no `problems`, and every check with a non-null `exit` and not `timed_out`.
  - That matches the JSON `cmd_accept` emits: `exit` is None for a timeout or a check that never started, and `problems` is where a refusal lands.
  - `_accept_attempt()` returns an empty dict plus a reason when nothing was recorded, so `not why` covers that case.
- **Unmarked blocks:** every other short block keeps the 2.0 s floor, and no new key was added.
- **Row shape:** it is unchanged.
- **Tests:** they cover a short marked block that adds a row, a marked block that raised and adds none, the `accept_ran()` table, and both `accept` and `precheck` short runs teaching the history.

## Notes
- NIT: plugins/factory/scripts/machine_pool.py:340: `ran and wall > 0` — `wall > 0` is nearly always true, so it only guards the division by `wall` (the `cores` calculation). A one-word comment saying so would help. {style S low}
- NIT: tests/test_machine.py: the tests build `accept_ran` inputs by hand. They don't use a real `sdlc.py accept` JSON, which this change reads. The shape matches `cmd_accept`'s output, so I'm not asking for a change. {tests S low}
- Done well: the mark is a plain dict the caller fills, and the `ended` flag keeps a block that raised from ever teaching the history. The docs (REFERENCE and the factory README) and the module docstring were updated in the same change.
- Run: `pytest tests/test_machine.py -k "short or accept_ran or marked"`, 11 passed.
