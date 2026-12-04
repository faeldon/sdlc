VERDICT: PASS

The change matches the intent. `_record_land()` now passes each problem through `_placeholders(p, root)` before `land_step_text()` formats it. The new test passes. It writes a stop whose problems name the repo root and the home directory, then checks that:
- the written record holds `<path-to-clone>` and `<home>` and no absolute path;
- `forbidden()` from `tests/test_nothing_local.py` finds nothing;
- `read_land_step()` reads the problems back with the marks in place.

`landing.py` is untouched, as the Approach says.

## Notes
- The intent has no `checks.md`, so there are no acceptance checks to read.
- The spec names no end-to-end command because this is Tier 1. The closest path is the new test, which calls `_record_land()` directly. I ran only that test.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` with exit 0 on the whole suite. I read it and did not rerun the gate.

## Evidence
$ cat .sdlc/work/256-land-step-placeholders/build/round-1.gate.md
$ git diff HEAD -- plugins tests
$ uv run --group dev pytest tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine -q
