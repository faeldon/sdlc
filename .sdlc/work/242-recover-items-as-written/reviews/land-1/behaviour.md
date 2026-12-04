VERDICT: PASS

## Notes
- The spec names no command a person would run for this change. I ran the closest path, the landing tests that exercise `land-check`, the preview and the commit message. All 5 `recover` tests pass. They cover:
  - the multi-line item (steps kept in `recover`, the preview and `How to recover:`);
  - the brace list and the glob with a note after it;
  - a line that doesn't read, refused quoting the approver's line;
  - a subject that covers none of the paths, quoted beside every uncovered path.
- The gate record `build/land-1.gate.md` is `GATE: PASS` with exit 0 for this landing round. I did not rerun the gate.
- `checks.md` does not exist for this Tier 1 change, so there are no checks to read.
- Existing one-line items read as before. The new `RECOVER_RE` only makes the way back optional on the first line, and the item-reading code then requires a way back either on the line or under it.
- The approver's instructions name the shapes the script now reads.

## Evidence
$ uv run --group dev pytest -q tests/test_land.py -k "recover" 2>&1 | tail -8
.....                                                                    [100%]
5 passed, 101 deselected in 3.77s
exit: 0

$ head -8 .sdlc/work/242-recover-items-as-written/build/land-1.gate.md
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: e50aa42f54f41dd1
Exit: 0
exit: 0

$ git diff ef776e79c557af1e2f86ce441d64670237b3532b...HEAD -- plugins tests
(diff of `approver.md`, `factory.py`, `landing.py` and `tests/test_land.py`, read)
exit: 0
