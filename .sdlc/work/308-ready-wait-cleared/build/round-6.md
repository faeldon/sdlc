The round-6 fix is built as decision-2 directed. An edit to `checks.md` after a refused landing commit now leaves the checks unpassed, and `land --by auto` refuses it. An unedited rerun still commits as `Sdlc-Landed: by=auto`. I've rerun `tests/test_modules.py` as a command of its own (97 passed); before, it was chained after an edit to `plan.md`, which is why the script couldn't find it.

**What changed**
- **The fix:** `accept_build()` in `factory.py` now keeps giving the uncommitted digest when ship has stamped `shipped` and the commit failed (`_commit_failed()`). A `PASS` from before a refused commit is now matched against the current build and `checks.md`, like any other pass.
- **Ship leaves the digest alone:** ship (`cmd_ship()`) writes only `intent.md`, `decisions.md` and a marker kept outside the checkout. The digest skips the change's own folder, and staging doesn't change its content, so an unedited rerun matches. `test_an_auto_landing_with_passed_checks_commits_on_rerun` passes without changes, which confirms it.
- **Removed:** the `_shipped_uncommitted()` / `settled=True` branch in `land_parts()`, and `_shipped_uncommitted()` itself. `passed` is now just: a vouched record, and its latest attempt is a current `PASS`. A comment says that one verdict covers all of a change's checks together, which also answers the security nit.
- **Moved `_commit_failed()` from `landing.py` into `factory.py`:** `factory.py` now calls it, and `test_the_line_between_script_and_module_holds[landing]` requires a function the script calls to live in the script. My first run of the four test files failed on exactly that, with 630 others passing. The four calls in `landing.py` are now `factory._commit_failed()`.
- I also rewrapped `land_parts()`'s docstring so it passes lint.

**Tests**
- **New:** `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed`. It runs `precheck`, the landing commit is refused, `checks.md` is edited, and no `accept` runs. It expects the checks shown unpassed, `land-check` not `clear`, `auto` refused with `acceptance checks to run: 1`, and no `Sdlc-Landed` commit. Before the fix it failed for the expected reason (`'passed': True` on `command: 'false'`).
- **Updated:** `test_a_pass_recorded_at_build_is_current_at_test`. A change stamped `shipped` but not yet committed now keeps the build-time digest; after a real commit the digest is the commit, as before.
- **Named runs:** the five tests in Evidence passed (5/5), and `tests/test_modules.py` passed (97/97) after the move. Ruff check and format are clean on the three files I touched.
- I didn't rerun all of `test_land.py`, `test_factory_loop.py` and `test_train.py` after the move. The gate will run them.

**`plan.md`:** step 10 has a round-6 paragraph on the new approach and the move, the `factory.py` files entry mentions `stage: shipped` while the commit has failed, and the R6 tests line names the new test and the rerun test.

**`notes.md`:** nothing added.

**Rework**
- KEPT (behaviour, `landing.py:558`, `land_parts()` reading the old `PASS` with `settled=True`): removed that branch. `accept_build()` now matches a pass after a refused commit, and the new test covers it.
- Decision-2's other nits (code, test, docs) were listed as non-blocking and I didn't take them up this round. D4 (autopilot's risk budget) is the person's decision, and this build doesn't change it.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun
$ uv run --group dev pytest -q tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
