VERDICT: PASS

The board tests and the ship-marker tests pass, and the gate record is green for this build. The spec names no command-line path beyond those tests. I did not start the live board, because the spec marks that as a step only a person runs.

## Notes
- **`checks.md`:** none exists for this change, so there is nothing to read or run.
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, `Exit: 0`. I did not run the gate or the whole suite again.
- **Tests I ran:** `tests/test_board.py` and `tests/test_ship_marker.py` together. They cover:
  - R1: the board reloads a changed `sdlc.py` together with `board.py`.
  - The ship marker, R3–R10: writing, clearing, reading, and the column rule.
  - The autopilot band and its route, R11–R18.
- **Not run:** the live stale-code check, and the live view of a running autopilot band or a hand ship. The spec lists them under "Only a person runs these".
- **Decision D1:** the builder's default raises the ship skill's line budget from 480 to 483. It is still open, and I raised no decision of my own.

## Evidence
$ cat .sdlc/work/245-board-shows-what-runs/build/round-1.gate.md | head -8
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: af798780c753360d
Exit: 0
exit: 0

$ uv run --group dev pytest -q tests/test_board.py tests/test_ship_marker.py 2>&1 | tail -5; echo "exit: $?"
380 passed, 29 skipped in 220.43s (0:03:40)
exit: 0

$ sed -n 338,360p .sdlc/work/245-board-shows-what-runs/spec.md
(the spec's Verification section, read only)
exit: 0
