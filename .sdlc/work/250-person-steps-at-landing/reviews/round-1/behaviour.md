VERDICT: PASS

The tests for R1–R12 pass, and the gate record for this build is green. I ran no paid factory run, so the dialog and a real `land-check` on a scratch host are unconfirmed.

## Notes

- **Gate:** `build/round-1.gate.md` shows `GATE: PASS` and exit 0 for `./check.sh`. I did not rerun the whole suite.
- **Spec's end-to-end path:** the spec's Verification step is a paid `/sdlc-factory:land` run on a scratch host. I did not run it. The closest path is the change's own tests, which build a builder report with a `- PERSON:` line and drive `land-check`, `land_question` and `land_shown`. Those pass (114 tests). They cover R1–R11 and the `UNTESTABLE` regression tests (R5), plus prompt goldens and docs. They also show that `person` makes a batch not `clear` and that autopilot holds the change.
- **Diff read** (`landing.py`, `autopilot.py`, `run_state.py`):
  - `SIGNAL_KINDS` has `person` right after `checks`.
  - `land_signals()` adds `person's steps to run or confirm: <n>`.
  - `land_parts()` carries `person`, and `land_shown()` lists `Person's steps` right after the acceptance checks.
  - `land_question()` adds its clause only when a change has a step, and the four answers are unchanged.
  - `land_batch()` holds a change with a `person` kind, with the reason the spec words.
  - `loop_state()` adds `person`, and `early_stop()` is untouched.
  - The person's step never enters `checks`.
- **checks.md:** the file doesn't exist for this change, so there is no acceptance check to read.

## Evidence

$ cat .sdlc/work/250-person-steps-at-landing/build/round-1.gate.md
$ git status --short
$ uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -k "person or untestable or signal or prompt or documented"
$ git diff plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/run_state.py
