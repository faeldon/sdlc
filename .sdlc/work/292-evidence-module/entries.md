# 292-evidence-module — entries

## [2026-12-07-18] [bug] The Windows rules never check run_state.py or autopilot.py

Found by the review of 292-evidence-module.
pre-existing: tests/test_windows.py:24: `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module

Severity: low
Paths: tests/test_windows.py

## [2026-12-07-19] [nit] `FILES` names `factory.py` and `landing.py` but not the new `plugins/factory/scripts/evidence.py`, so the code this change split out because it kept failing drops out of the function-heat indicator; add it to `FILES`

Raised by the code review of 292-evidence-module, round 1: .sdlc/function-heat.py:34: `FILES` names `factory.py` and `landing.py` but not the new `plugins/factory/scripts/evidence.py`, so the code this change split out because it kept failing drops out of the function-heat indicator; add it to `FILES`

Theme: robustness
Paths: .sdlc/function-heat.py
Cost: S
Value: med
Raised by: 292-evidence-module (correctness)

## [2026-12-07-20] [nit] not a doc, but the retrospective's function-hotspot list names `factory.py` and `landing.py` and not `evidence.py`.

Raised by the docs review of 292-evidence-module, round 1: .sdlc/function-heat.py:36: not a doc, but the retrospective's function-hotspot list names `factory.py` and `landing.py` and not `evidence.py`. The functions that moved, which this change calls the most reworked, would drop out of that indicator.

Theme: retro
Paths: .sdlc/function-heat.py
Cost: S
Value: med
Raised by: 292-evidence-module (context)
