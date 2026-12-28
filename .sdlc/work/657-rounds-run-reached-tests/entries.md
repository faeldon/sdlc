# 657-rounds-run-reached-tests — entries

## [2026-12-28-24] [nit] `carry_impact()` doesn't clear `IMPACT_PATH` from the temp index on its no-map or failure paths, so a tree file there reaches the runner

Raised by the security review of 657-rounds-run-reached-tests, round 1: tests/remote_gate.py:1046: `carry_impact()` doesn't clear `IMPACT_PATH` from the temp index on its no-map or failure paths, so a tree file there reaches the runner

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: med
Raised by: 657-rounds-run-reached-tests (contract)
