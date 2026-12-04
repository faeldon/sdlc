VERDICT: PASS

The kept change from last round is made, and the board tests pass. Nothing is settled or raised again.

- **`autopilot_state()`** now checks that `risk_weights` has numeric `pushed` and `stacked` entries. It also checks that each change's `signals` is a list of 2-item lists. A bad state gives the band's `{"problem": …}`.
- **`autopilot_band()`** wraps `_autopilot_running()`, so any other exception also becomes `{"problem": "autopilot's figures couldn't be read (…)"}`.
- **Tests:** `tests/test_board.py` has cases for signals that aren't pairs, signals that aren't a list, and a missing `pushed` weight. It also has a case that forces a `KeyError("pushed")` and expects only a `problem` band.
- **End to end:** I did not drive the live board. I read the band code path and ran the board tests.

## Notes
- `checks.md`: the change has none, so there is nothing to read or expect.
- The gate record `build/round-2.gate.md` reads `GATE: PASS`, with `Exit: 0` for `./check.sh`.
- I ran only `tests/test_board.py`, not the whole suite.

## Evidence
$ grep -n "signals\|pushed\|risk weights\|figures couldn" tests/test_board.py tests/test_modules.py | head -30
(lines 3696–3869 of tests/test_board.py, including "signals not pairs", "signals not a list", "no pushed weight" and `raise KeyError("pushed")`; tests/test_modules.py lines 904–916)
exit: 0

$ uv run --group dev pytest tests/test_board.py -q -n 4 2>&1 | tail -5
366 passed, 29 skipped in 27.18s
exit: 0

$ cat .sdlc/work/245-board-shows-what-runs/build/round-2.gate.md | head -8
GATE: PASS
## Attempt 1
Verdict: PASS
Command: ./check.sh
Build: 2b5ce5c059463389
Exit: 0
exit: 0

$ ls .sdlc/work/245-board-shows-what-runs/checks.md
ls: .sdlc/work/245-board-shows-what-runs/checks.md: No such file or directory
exit: 1

(I also read `scripts/factory_records.py` lines 1300–1440 and `scripts/board.py` lines 210–300 with `sed`; both exited 0.)
