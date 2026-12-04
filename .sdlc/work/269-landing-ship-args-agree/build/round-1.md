I've built all three slices. The landing's `ship` and `preflight` calls are now pinned to the factory's own version of `sdlc.py`, and close's handoff is unchanged. Every named test I ran passes, and ruff passes on the whole repo. I didn't run the full suite in one go and left that to the gate. Nothing is committed.

**Slices built**
1. **The pin itself (R1, R6).** `factory.py` gets the constant `OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"`, a copy of `sdlc.py`'s, and `UNSET_FOR_SDLC` now uses it. `_sdlc()` gets a keyword `pinned=False`. When it is true, it sets the variable to `factory` in the child's environment. I rewrote the comment above `UNSET_FOR_SDLC` to say this.
2. **The landing pins its calls (R2, R4).** In `landing.py`, `_preflight()` and both `ship` calls in `cmd_land()` pass `pinned=True`. The `close` call and the other `_sdlc` calls are untouched.
3. **End to end (R3).** A new test builds a scratch repo laid out as the plugin's own. It changes the change's own `scripts/sdlc.py` so that `ship` refuses without `--a-flag-only-the-change-knows` and the script writes a marker file whenever it runs.
4. **Docs.** One sentence in `docs/CONTRIBUTING.md`'s paragraph on a change running its own script, and the same fact in `plugins/factory/README.md`.

**Tests added (all in `tests/test_land.py`)**
- `test_the_factory_names_the_own_script_variable_as_sdlc_does` (R6): the two variable names match.
- `test_a_pinned_sdlc_call_stops_the_own_script_handoff` (R1, marked `portable`): runs `_sdlc` against a stand-in script under `sys.executable`. A pinned call sees `SDLC_OWN_SCRIPT=factory`; an unpinned one has a stray value removed.
- `test_the_landing_pins_every_ship_and_preflight_and_never_close` (R2, R4): records each call through the `stage: test` path, the rerun after a failed commit, and `cmd_land_close`. Both `ship` calls and `preflight` arrive pinned; `close` arrives unpinned.
- `test_every_landing_call_to_an_own_script_command_is_pinned` (R2): reads `landing.py`'s source and fails on any call to a command in `sdlc.OWN_SCRIPT_CMDS` that lacks `pinned=True`.
- `test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory` (R3): the landing reaches `state: committed`, the marker file is never written, and `scripts/sdlc.py` is in the commit.

**Red before green**
- The R1/R6 tests failed with a `TypeError` and a missing attribute before the code existed.
- The R2 tests failed with every call arriving unpinned.
- With the pin line temporarily taken out of `_sdlc`, the R3 test failed as expected: `preflight couldn't be read: ran the change's own code`. I restored the line and it passed.

**Existing tests changed**
- Three stand-ins for `factory._sdlc` now pass `**kw` through, because the landing now passes `pinned`: `_with_cases()` and `_ship_calls()` in `tests/test_land.py`, and a lambda in `tests/test_factory_decisions.py`.
- The lambda was found by a background run of the nine affected test files: 884 passed, 1 skipped, and that one test failed with a `TypeError`. That run was in the background, so it isn't in the evidence below; I reran the failing test on its own, by name.

**Named runs**
- 1 passed: the `test_factory_decisions` test above.
- 16 passed: the five new tests, plus `test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold` (R4), the three own-script tests in `tests/test_archive.py` (R5), and `test_land_commits_the_builds_new_file_and_refuses_a_stray`.

**plan.md**: written before any code. It now also lists the `test_factory_decisions.py` stand-in.

**notes.md**: nothing left.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision
$ uv run --group dev pytest -q tests/test_land.py::test_the_factory_names_the_own_script_variable_as_sdlc_does tests/test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff tests/test_land.py::test_the_landing_pins_every_ship_and_preflight_and_never_close tests/test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory tests/test_land.py::test_every_landing_call_to_an_own_script_command_is_pinned tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it tests/test_archive.py::test_a_change_that_edits_scripts_runs_its_own tests/test_archive.py::test_a_host_never_runs_a_changes_own_script tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
