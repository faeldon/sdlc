Reviewing change 435. I've read the spec and diff, and the 40 new sweep and stalled tests pass. I'm finishing the verdict now.

VERDICT: PASS

No Critical or Required findings. I found code and a test for each of R1–R15. The two `checks.md` sections (skills read the sweep, docs name the stalled reading) cover the pieces only a revert could fail. I didn't run them.

- DECISION: [default] The `■ Stalled` section in `/sdlc:status` shows only when it holds a change. This matches the builder's default, so nothing changes.
  - OPTION: only when non-empty — status reads as it does today most of the time
  - OPTION: always — the layout is fixed, but every status output grows a line
  - WHY: other conditional sections are already left out when empty, and a stall is rare

## Notes

- NIT: plugins/factory/scripts/factory.py:6051: `_busy()` runs on without the lock if it can't take its own lock within `BUSY_TAKE`. The change then reads as not live while the step runs. A reader's probe holds the lock only for a moment, so this is unlikely; a one-line comment would make the trade-off visible {robustness S low}
- NIT: scripts/sdlc.py:13043: `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading. A change with a `runs/` folder is not always read as a factory change, so the two outputs could disagree. A shared helper would remove the gap {refactor S med}
- Done well:
  - Core never runs or imports `factory.py`, and its pinned copies are tested.
  - `run_command()` writes the owed record before the lock is released, so no reading can find the lock free and the record older than the step.
  - The R3 `owed_by()` test runs over every step in `STEPS`.
  - Locks are tried read-only, and a lock the OS frees is a signal that is never wrong in the live direction.
- I read `build/round-1.gate.md` and it is green (`./check.sh`, exit 0). I ran only `tests/test_factory_sweep.py` and `tests/test_stalled.py`: 40 passed.
