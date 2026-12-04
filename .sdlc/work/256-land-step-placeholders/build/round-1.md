I built the change: each problem in a stop or ejection record now has this machine's paths replaced before `runs/land-step.md` is written. The new test went red first and is green now. The landing and train test files pass: 293 passed, 1 skipped. Last round's evidence was refused because I had run the two named tests inside a `cd … &&` chain. I've now run them as written, and they pass (2 passed).

**The fix:** `_record_land()` in `plugins/factory/scripts/factory.py` now passes each problem through `_placeholders(p, root)` before `land_step_text()` formats the record. So the checkout, the home directory and the temp directory become their marks (`<path-to-clone>`, `<home>`, the temp mark), and any shape the repo's scan refuses is replaced too. The function's docstring says so. `land_step_text()`, `read_land_step()`, the board's copy of the reader and `landing.py` are unchanged. It's Tier 1 and touches one function and one test, so there is no `plan.md`.

**The test:** `tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine` records a `stop` whose problems name a path under the repo root and one under `Path.home()`. It checks that:
- neither absolute path is left in the record;
- the lines read `<path-to-clone>/scripts/sdlc.py` and `<home>/notes/why.md`;
- the `forbidden()` scan from `tests/test_nothing_local.py` finds nothing in the temp repo;
- `read_land_step()` reads back the marked problems.

**Test runs**
- **Before the fix:** the new test failed because the record still held the temp root and the home path.
- **After the fix:**
  - The new test passes, along with the existing `test_each_landing_step_change_writes_a_times_row`.
  - The `tests/test_land.py` and `tests/test_train.py` files together give 293 passed and 1 skipped.
  - `ruff check` and `ruff format --check` pass on both edited files.
- **Full suite:** the run I started with `factory.py check 256` hit its time limit and was stopped before it finished, so I don't cite it. The script's own gate runs the whole suite on this build.

Nothing was added to `notes.md`.

- UNTESTABLE: none

No decisions raised, and no `- CONTRACT:` or `- RELAX:` lines.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine tests/test_land.py::test_each_landing_step_change_writes_a_times_row
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_land.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
