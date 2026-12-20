Tests already cover the formatter's hour and day forms, so I'm skipping this.

VERDICT: PASS

The change does what the intent says. I ran the pinned tests for the stalled lines, the yours table and the deploy drawer, and all 38 pass. I read the diff of `scripts/board.py`, `scripts/board.html` and `scripts/sdlc.py` against the Outcome.

- **Board:** `yours()` now says `Stalled at <step> for <n> minutes` (and `hours`, `days`) in both its state line and its stalled line. It takes the duration from `idle_for(stall["since"], entry["now"])`, so it reads no clock of its own. Board entries already carry `now`.
- **`status`:** the Stalled line now prints `stalled at <step> for <duration>: <command>`. `cli_status` now sets `a["now"]` once, and each entry's `now` reuses it, so both read the same clock.
- **Deploy drawer:** the empty sentence is now `No open deploy for ${open.deploy} now.` and names no cause.
- **Not run end to end:** there is no live stall in this repo, so I could not print a real Stalled line from `status`. The tests cover that line instead.

## Notes
- **`checks.md`:** the change folder has none, so I had no acceptance checks to read.
- **Gate:** `build/round-1.gate.md` reports PASS (`./check.sh --round`, scope round), and I did not rerun it.
- **Formatter spot check:** I tried to call `idle_for` directly under system python, but it has no `tomllib`, so that check did not run. The change's own tests exercise the hour and day forms.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_stalled.py tests/test_board.py -k "stall or yours or deploy"
$ uv run --quiet --script scripts/sdlc.py status
```
