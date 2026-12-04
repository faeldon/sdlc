# 272-handback-step-verdicts-names — entries

## [2026-12-04-63] [nit] `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted.

Raised by the test review of 272-handback-step-verdicts-names, round 1: tests/test_board.py:885: `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted. Drop the decision file so only the step record drives the result.

Theme: tests
Paths: tests/test_board.py
Cost: S
Value: med
Raised by: 272-handback-step-verdicts-names (correctness)
