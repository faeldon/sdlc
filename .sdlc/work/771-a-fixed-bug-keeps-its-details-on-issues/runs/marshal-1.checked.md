CALL: 1 fault 771-a-fixed-bug-keeps-its-details-on-issues
FAILURE: gate 771-a-fixed-bug-keeps-its-details-on-issues/build/land-1.gate.md attempt 1
RULING: CONTINUE
WHY: the failing test expects a `BUILT` line to clear an answer that changed a default, and 760's `unbuilt()` in `run_records.py` now refuses that; but no whole line of the red names a path only 760 edits and 760's folder has no red gate with it, so a FAULT ruling would have no admissible evidence and the bisect should find 760 in one step
OUTCOME: acted
