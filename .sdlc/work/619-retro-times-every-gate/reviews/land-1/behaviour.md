VERDICT: PASS

Nothing needs changing. The end-to-end path does what the intent's Outcome says, and `checks.md` doesn't exist.

## Notes
- **`checks.md`:** there is none in the change folder, so there is nothing to read or expect. The intent doesn't call for acceptance checks.
- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote`. I didn't run the gate again.
- **Writer:** the intent names `sdlc.py accept`'s record writer. The line is actually written by `factory.py`'s `_accept_attempt()`, which now appends `, <s>s` from the `seconds` field that `sdlc.py accept` already returns. The behaviour is as the intent describes.
- **Spec gap:** the intent doesn't say whether a timed-out check's line keeps its seconds. It does (`timed out after 30s, 30.1s`), and the reader handles it.
- **Not run:** the full retrospective against a real host's history, since this repo has no factory-landed history to read.

## Evidence
- **Diff:** I read `git diff dd0e17d…HEAD` for `run_records.py`, `retro.py`, `factory.py`, `board.py` and `REFERENCE.md`.
  - `gate_kind()` now names `patch` for `patch-<k>.gate.md` and `build` for `land-<n>.build.md`.
  - `pipeline_counts()` reads those attempts. Its `builds` list still counts `round` only.
  - `_gate_spreads()` and `_gate_seconds()` cover the new kinds. `_accepts()` adds the per-check median, `untimed`, the `checks` step from `land-times.jsonl` and the `slowest` checks by name.
  - `_pipeline_speed_text()` prints a line for each. It uses `.get()`, so a report from before this change still prints.
- **Other `gate_kind()` callers:**
  - `board.history_samples` now filters to `round` and `land`, so the new kinds don't leak into the board's samples.
  - `run_records.py:3131` and `factory.py:6137` compare for `round` exactly.
  - `landing.py` has its own `gate_kind`, unaffected.
- **Tests:** I ran the new and related tests in `test_retro.py`, `test_board.py` and `test_land.py` with `-k "patch or accept or gate_kind or slow or build or 619"` and `-n 2`. The result was 140 passed, 29 skipped, exit 0.
- **Direct run:** I loaded `run_records.py` in a scratch script (`/tmp/e2e619.py`).
  - `gate_kind` gave `patch-1.gate.md` → `patch`, `land-2.build.md` → `build`, `land-2.gate.md` → `land`, `round-1.gate.md` → `round`, and `gate.md` → None.
  - `accept_check_times` read a sample record with five lines. The lines with seconds gave `0.7`, `30.1` and `2.0`. The old-format line with no seconds gave `None`, never 0. The `- problem:` line and the indented output were skipped.
  - It also read a line ending `, left x` correctly.
