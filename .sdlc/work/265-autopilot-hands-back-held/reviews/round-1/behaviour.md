VERDICT: PASS

The end-to-end path in the intent works. A change held with its decision in ends at `stage: test`, and `ready()` lists it. `ready()` is the function `land-check` uses. The run never lands it. A change held before its decision is in stays at `stage: build`. A hold whose move to `test` was refused is retried when the run ends, and the change's record says so.

## Notes

- **Intent's Outcome:**
  - **At the hold:** `finish()` now runs the `finish` command when `hold_causes()` returns causes, and the result is deliberately ignored.
  - **At the run's end:** `end_run()` calls the new `hand_back()`. It moves each held change that is still at `stage: build` and whose `verdicts` last read `done`. It writes a note on success or failure.
  - **Held means not landed:** the test `test_a_held_ready_change_is_handed_back_at_stage_test` finds no `train --begin` and an empty `landed`.
- **Open question (ESCALATE):** the builder took "hand back both READY and ESCALATE" as an open default, D1 in `decisions.md`. It is unticked, and ship's yes ticks it. The README states the rule. The behaviour matches `finish()`'s existing handling of an ESCALATE it doesn't hold, so I raise no decision.
- **Not run:** I did not run the whole suite. The gate record `.sdlc/work/265-autopilot-hands-back-held/build/round-1.gate.md` reads `GATE: PASS`, from `./check.sh` with exit 0.
- **The three new tests:** the three new tests in `tests/test_autopilot.py` pass, within the 15 selected by `-k "hand or held or finish"`.
- **`checks.md`:** the change folder has no `checks.md`, so there are no acceptance checks to read.
- **`PREEXISTING`:** none.

## Evidence

$ git diff $(git merge-base HEAD main) --stat
$ ls .sdlc/work/265-autopilot-hands-back-held
$ cat .sdlc/work/265-autopilot-hands-back-held/build/round-1.gate.md
$ git diff $(git merge-base HEAD main) -- plugins/factory/scripts/autopilot.py tests/test_autopilot.py plugins/factory/README.md
$ cat .sdlc/work/265-autopilot-hands-back-held/decisions.md
$ uv run --group dev pytest tests/test_autopilot.py -q -k "hand or held or finish"
$ git diff HEAD -- tests/test_autopilot.py
