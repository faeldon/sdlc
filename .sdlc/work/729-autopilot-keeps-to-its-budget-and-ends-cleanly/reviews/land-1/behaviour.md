VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this Tier 1 change, so there were no acceptance checks to read.
- The gate record `build/land-1.gate.md` is green: `./check.sh --remote` exited 0. I didn't run the gate again.
- The intent names no command for a person to run. The closest path is the change's own tests, so I ran those.

## Evidence
- I ran `tests/test_autopilot.py` and `tests/test_modules.py` with 2 workers. All 447 tests passed.
- I ran the autopilot tests filtered to cancel, landed and train. All 24 passed. They cover:
  - landed cost counted against the cap;
  - a mid-train budget stop or cancel;
  - a train already there;
  - `--cancel` on a dead run.
- I didn't run a live autopilot run or a real train.
