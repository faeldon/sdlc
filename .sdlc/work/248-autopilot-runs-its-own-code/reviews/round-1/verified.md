- KEPT: test: C1: tests/test_autopilot.py: no test covers R5's single `train --cancel` while a train step is in flight. The only code-change test (`test_a_run_ends_when_its_code_changes_under_it`) edits a file during a `gate` step, so deleting the `"train" in running` branch at autopilot.py:1494 would still pass.
- KEPT: test: C2: tests/test_autopilot.py: the five-path caps in code (`runs[:5]` at autopilot.py:836 for R2's cause, `moved[:5]` at :1519 for R5's reason) have no test with six paths. A grep of the test file found no assertion on either cap.

## Notes
I read autopilot.py (lines 830–840, 1485–1520) and the existing R5 test, and grepped `tests/test_autopilot.py` for `[:5]`, `cancel` and `code_changed`. I ran no tests and did not read the gate record. Both changes are for requirements that have code but no test, so I kept both.
