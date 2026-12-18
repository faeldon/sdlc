# 435-flag-a-factory-change-idle-at-a-supervisor-step — entries

## [2026-12-18-10] [nit] `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading.

Raised by the code review of 435-flag-a-factory-change-idle-at-a-supervisor-step, round 1: scripts/sdlc.py:13043: `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading. A change with a `runs/` folder is not always read as a factory change, so the two outputs could disagree. A shared helper would remove the gap

Theme: refactor
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 435-flag-a-factory-change-idle-at-a-supervisor-step (correctness)
