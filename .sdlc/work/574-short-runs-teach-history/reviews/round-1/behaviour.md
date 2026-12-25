VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent is Tier 1 and names no end-to-end command. I ran the closest path, the change's own tests that exercise `accept` and `precheck` through the pool.
- The spec says an `accept` with held checks must teach nothing. `accept_ran()` returns false when the report has `problems`, so I expect that case to add no row. I did not run a held-check case end to end; I read the code only.

## Evidence
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round --remote` (attempts 1 and 2). I did not rerun the gate.
- **Diff read:** the change touches `machine_pool.py`, `factory.py`, `landing.py`, the docs and `tests/test_machine.py`.
  - `machine_slots()` takes a `done` dict. Both the fit-admitted and the slot-taking paths set `ended = True` only after the `yield` returns without raising.
  - `_use_end()` adds the history row when `wall >= HISTORY_MIN_WALL`, or when `ran` is set and `wall > 0`. A short block without the mark, or one that raised, still adds nothing.
  - `cmd_accept()` and `cmd_precheck()` set `done["ran"] = not why and accept_ran(out)`.
  - `accept_ran()` requires some checks, no `problems`, and every check with a non-None `exit` and no `timed_out`.
- **Report shape:** I checked `accept_ran()` against `sdlc.py`'s accept report. Each check has `exit` and `timed_out`; `exit` is None when it timed out or never started. The report also has `problems`. So `accept_ran()` reads fields that exist.
- **Tests:** I ran `pytest tests/test_machine.py -k "short or ran or marked"` with 2 workers, and 19 passed. They cover these cases:
  - A short block marked as run adds its row.
  - A marked block that raised adds none.
  - `accept_ran()` over several report shapes.
  - Short `accept` and `precheck` runs teach the history.
- The `MACHINE_HISTORY` row shape is unchanged, and `run_records.py` is untouched.
