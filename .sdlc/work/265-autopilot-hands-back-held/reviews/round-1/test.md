VERDICT: CHANGES

- CHANGE: tests/test_autopilot.py: the builder's D1 sends a held ESCALATE to `stage: test` too, and `finish()`'s docstring says "whatever its decision". No test covers that. Add one that holds a change whose `decision.md` reads ESCALATE and asserts `_stage_of(folder) == "test"`. As written, narrowing the move to READY alone would still pass every test.

## Notes
- Covered (R1 is Outcome 1, R2 is Outcome 2, R3 is Outcome 3):
  - R1: `test_a_held_ready_change_is_handed_back_at_stage_test` fails without the change, because the stage would stay at `build`. `test_the_run_s_end_hands_back_a_held_change_it_missed` refuses the first move to `test` and checks the run's-end retry. It asserts two `stage … test` calls, the final stage, and the note in `runs/autopilot.md`.
  - R2: the same READY test asserts the change is still held, `train --begin` never ran, and nothing landed.
  - R3: the READY test asserts `factory.ready(root)` lists the change.
  - The Approach's "isn't done stays" case is `test_a_held_change_whose_run_is_not_done_stays_at_build`. It asserts stage `build`, no move to `test` and an empty `ready()`.
- All three new tests run `cmd_stage` for real; only the refusal is injected. I ran those three by name: 3 passed.
- The gate's record (`build/round-1.gate.md`) reads `GATE: PASS`.
- There is no `checks.md` for this change.
- NIT: tests/test_autopilot.py:1370: `_held_change` returns `(root, steps, out)` but its docstring says "after the whole loop" and the unused `code` variable is assigned. Minor tidy. {style S low}
- Test command run: `uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or stays_at_build or hands_back"`, 3 passed.
