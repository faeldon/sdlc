VERDICT: PASS

Both changes kept from round 1 are now made, and the tests that cover them pass. I found no failure.

- **Held change landing unasked:** `land_signals()` in `plugins/factory/scripts/landing.py` now raises a `held` signal, "autopilot held it: <why>", for each `held:` line in the change's `runs/autopilot.md`. A handed-back change therefore comes out of `land-check` with `clear` false, and the WAIT asks. `test_a_held_ready_change_is_handed_back_at_stage_test` asserts the `held` signal and `clear is False`.
- **Held ESCALATE test:** the new `test_a_held_escalate_is_handed_back_at_stage_test` asserts that `_stage_of(folder) == "test"` for a held ESCALATE.

## Notes
- The spec for this change names no end-to-end command beyond what its tests exercise. I ran the two tests above. The factory's own tests in `tests/test_autopilot.py` are the closest path to the run.
- Both ran green: `2 passed, 101 deselected`.
- `checks.md` does not exist in the change folder, so there are no acceptance checks to read.
- The gate record for this round, `build/round-2.gate.md`, reads `GATE: PASS`. I did not rerun the gate or the full suite.
- `git diff main --stat` showed a large diff from `main` that is unrelated to this change. The branch only trails `main`, and `git status` lists just four modified files.

## Evidence
$ uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or held_escalate or held_ready"
