VERDICT: PASS

Every requirement has a test that fails without it. I found no changes to request.

## Notes
- R1: `test_a_pinned_sdlc_call_stops_the_own_script_handoff` runs `_sdlc` against a stand-in script that prints its environment. It fails if the pinned call lacks the variable or if the unpinned call has it. It also checks that a stray `VIRTUAL_ENV` is removed.
- R2: `test_the_landing_pins_every_ship_and_preflight_and_never_close` records `(command, pinned)` for every `_sdlc` call. It drives both `ship` paths, `preflight` and `land --close`. `test_every_landing_call_to_an_own_script_command_is_pinned` reads `landing.py` as an AST. It requires exactly `preflight`, `ship` and `ship`, each with `pinned=True`.
- The other `landing.py` calls (`bugs`, `next-entry`, `config`, `close`) aren't in `OWN_SCRIPT_CMDS`, so leaving them unpinned is correct.
- R3: `test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory` uses a repo laid out as the plugin's own, so `_own_repo()` is true. The change's `sdlc.py` refuses `ship` without the new flag and writes a marker file. The test asserts `state: committed` and that the marker does not exist. Before the fix the landing's `ship` would have handed off to that copy and been refused, so the test can fail.
- R4: the same R2 test asserts `("close", False)` is in the calls and `("close", True)` is not. I didn't run `test_a_close_that_hands_off_runs_under_the_parents_hold`; the gate covers it.
- R5: the diff leaves `sdlc.py` untouched, so the existing own-script tests are unaffected.
- R6: `test_the_factory_names_the_own_script_variable_as_sdlc_does` compares the two constants and checks the factory's is in `UNSET_FOR_SDLC`.
- The edits to the existing stand-ins in `test_factory_decisions.py` and `test_land.py` only add `**kw` so they accept `pinned`.
- `checks.md` doesn't exist, and none is needed: every requirement is covered by a test in the suite.
- The gate record `build/round-1.gate.md` reports PASS: `./check.sh` exited 0 and the tree was unchanged.
- I ran the five new tests by name in the foreground: `uv run --group dev pytest -q -p no:xdist tests/test_land.py::<each of the five>`. Result: 5 passed.
