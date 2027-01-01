VERDICT: PASS

## Notes

- **checks.md, "The field is documented":** I expect it to pass.
  - Each of the four files holds `signals=`: `metrics.py` 4 times, `REFERENCE.md` 3, the factory `README.md` 2 and `FEATURES.md` 1.
  - `metrics.py` line 237 reads "the line's last field, `gate=<kind>`".
  - No file has `gate=… signals=` or "after `gate=`".
  - I read these with my own greps, not the check's commands.
- **Gate record:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`, exit 0). I did not run the gate or the whole suite.
- **Not run:** I did not ask `land --close` or `train --begin` to write a real commit, or run a real retro. The spec's requirements are tests (R1–R15), so I ran those tests instead.

## Evidence

The spec names no person-run command for this change. Its end-to-end path is the landing, from `land-check --asking` through `train --begin` to `land_message()` and the retro figure. Its R1–R15 checks are tests that exercise that path.

I ran the tests that touch it, filtered by `-k "signal or behind or begin or clearing or ready or parts"`. They came from `tests/test_land.py`, `test_train.py`, `test_land_question.py`, `test_retro.py`, `test_metrics.py`, `test_land_base.py` and `test_autopilot.py`. The run used `SDLC_CPUS` workers and gave **121 passed**, with no failures.

`git status` shows the edits are in the planned files: `landing.py`, `train.py`, `parking.py`, `autopilot.py`, `factory.py`, `metrics.py`, `retro.py` and the docs. I found nothing that contradicts the spec.
