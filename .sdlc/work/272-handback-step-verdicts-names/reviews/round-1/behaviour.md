VERDICT: PASS

The change does what the intent says. `loop_state()` in `run_state.py` returns `next: handback` when a readable decision is in and the change is still at `stage: build`. It returns `done` only once the change is at `stage: test`.

- **Build skill:** Step 3 now takes `handback` as a step. It runs `factory.py stage <NNN> test`, then asks `verdicts` again.
- **`STEPS`:** `handback` is added to the list.
- **Readers of `done`:** the board's `_progress()` and autopilot's `build_step()` treat `handback` as finished but for the move. Autopilot's repeat-hold check (`apply_change`) exempts `handback`.
- **Constraint:** `verdicts` only names the step and never moves `stage:`.

## Notes
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, `Exit: 0`.
- **Targeted tests:** the new tests for `handback` and `done` in the factory loop, the board, autopilot and the skills ran green: 216 passed, 29 skipped.
- **`checks.md`:** I found no acceptance checks to read for this Tier 1 change.
- **No separate end-to-end command:** the intent names none, so the closest path is the loop tests above.

## Evidence
$ cat .sdlc/work/272-handback-step-verdicts-names/build/round-1.gate.md
$ uv run --group dev pytest -q tests/test_factory_loop.py tests/test_board.py tests/test_autopilot.py tests/test_skills.py -k "handback or done or step"
