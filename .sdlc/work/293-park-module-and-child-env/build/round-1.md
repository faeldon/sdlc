The park and readiness code now lives in its own module, `plugins/factory/scripts/parking.py`. All five host commands and `claude` now get their environment from one helper, `child_env()`. I've rerun the two commands the script couldn't accept without a pipe: 226 passed across the UI, seed and agent files, and `test_every_signal_has_a_kind` passed.

The suite hasn't passed as a whole yet. My one full run through `factory.py check 293` had 4845 passed and 1 failed: `test_no_test_takes_a_fixture_it_never_uses`, because `test_take_markers_moves_both_markers_out_of_the_env` still took a `tmp_path` it no longer used. I dropped the argument, kept the test's name, and reran both tests by name, and they pass. I'm leaving the next full run to the gate.

`plan.md` is written (Tier 2), and the work is uncommitted.

**Slices built**
1. **One env builder (R8–R10).** `child_env(jobs=None)` replaces `share_env()` and `agent_env()`. It copies this process's environment and always drops both loop markers (`AUTOPILOT_RUN_ENV`, the train's `TRAIN_RUN_ENV`). It sets `SDLC_CPUS` only when given `jobs`. Five call sites use it:
   - `_run_check` (the check and the build) and `_claude` pass the base branch's `gate_jobs`.
   - `_run_setup`, `_serve` and `shots` pass nothing, so they still get no `SDLC_CPUS` from the script.
   - `take_markers()` is unchanged.
2. **The parking module (R1–R6, R11, R13).**
   - The 12 named functions moved to `parking.py` unchanged apart from the `factory.` prefixes, along with `_until`, `_pause` and `_waits`, which only moved code calls (R3).
   - Every constant and the clock functions stay in `factory.py`. `parking.py`'s only top-level assignment is `factory = None`.
   - `factory.py` loads it through `_load_parking()` and keeps the `cli_park` and `cli_ready` command adapters. `run_state.py` and `landing.py` now call it as `factory.parking.<name>`.
   - Its docstring is the contract for parking and for `ready`.
   - `factory.py` went from 9,649 to 9,389 lines; `parking.py` is 354.
3. **Docs (R12).** The factory README has a new paragraph on `parking.py` and one on `child_env()`, and its park bullet now keeps what a host sets and prints and points to the docstring for the rest. AGENTS.md's factory paragraph names both.

**Tests added and what they prove**
- **`tests/test_modules.py`:**
  - `parking` params on the named-code, line-between-script-and-module, loaded-by-path, reads-nothing-while-loading and never-loads-`sdlc.py` tests, plus a bound-live assertion (R1–R3).
  - `test_the_park_and_readiness_live_in_parking` (R1), `test_parking_defines_no_constant` and `test_the_park_records_names_stay_pinned` (R4), and `test_park_and_ready_stay_factory_commands` (R5).
  - `test_one_env_builder` (R8) and `test_every_host_command_gets_child_env` (R9).
  - `test_the_parking_docstring_holds_the_rules` (R11) and `test_the_docs_point_to_the_parking_module` (R12).
- **`tests/test_autopilot.py`:** `test_child_env_drops_the_markers_and_sets_the_share` (R8).
- **`tests/test_factory_seed.py` and `tests/test_factory_gate.py`:** `test_setup_sees_no_marker_and_no_share` and `test_check_sees_no_marker` (R10). Before the fix, both failed the way I expected: the command printed `held`, so the marker was reaching it.
- **`tests/test_windows.py`:** `parking.py` added to `SCRIPTS`, and `test_every_factory_module_is_a_windows_script` (R13).
- **Existing tests (R6):** I changed only the paths, to `factory.parking.<name>`. That includes the `_pause` stand-in and a `ready` stand-in in `test_every_signal_has_a_kind`. What they assert is unchanged.
- **`checks.md`:** two acceptance checks for R7, one that no test was removed or renamed and one that none was skipped. Both pass.

**Named runs**
- 263 passed: the module, Windows and park files, the new and changed tests, and the hand-gate park-deadline test.
- 226 passed: the UI, seed and agent files.
- 1 passed: `test_every_signal_has_a_kind`.
- 4 passed: `test_suite_shape.py` with the markers test.
- `ruff check` and `ruff format --check` are clean.

My earlier run over the gate, decisions, autopilot, train, board, land and hand-gate files was piped, so it isn't cited; its one failure was the `ready` stand-in, fixed above. Those files were also in the full run, where the only failure was the fixture one.

**`plan.md` changes:** it now lists the `ready` stand-in, the dropped `tmp_path`, and `checks.md`.

**`notes.md`, two open items**
- [ ] Core still says the park readers are "a copy of `factory.py`'s" in `factory_records.py`'s docstrings and in a comment in `sdlc.py`. The spec says never to edit `factory_records.py`'s copies, so I left the wording.
- [ ] `test_windows.py`'s `SCRIPTS` still leaves out `run_state.py` and `autopilot.py`, so the Windows rules don't cover them.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py tests/test_factory_park.py tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env tests/test_autopilot.py::test_an_agent_session_gets_the_share tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share tests/test_hand_gate.py::test_the_park_deadline_is_read_as_the_factory_does
$ uv run --group dev pytest -q -n 4 tests/test_factory_ui.py tests/test_factory_seed.py tests/test_factory_agent.py
$ uv run --group dev pytest -q tests/test_autopilot.py::test_every_signal_has_a_kind
$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env
$ base=$(git merge-base main HEAD) && d=$(git diff "$base" -- tests/) && for t in $(printf '%s\n' "$d" | sed -nE 's/^-[[:space:]]*def (test_[A-Za-z0-9_]+).*/\1/p'); do printf '%s\n' "$d" | grep -qE "^\+[[:space:]]*def $t\(" || { echo "removed: $t"; exit 1; }; done
$ base=$(git merge-base main HEAD) && ! git diff "$base" -- tests/ | grep -E '^\+.*pytest\.mark\.(skip|skipif|xfail)'
$ wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
