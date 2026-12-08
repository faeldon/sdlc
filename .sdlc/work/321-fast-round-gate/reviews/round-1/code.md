VERDICT: CHANGES

- CHANGE: [correctness] .sdlc/round-tests.py:201: `references()` records an attribute only when its base is a bare name, so `sdlc.factory_records.pipeline_counts` yields `factory_records` and drops `pipeline_counts`. `scripts/retro.py:1260` and many board and close calls reach `factory_records.py` this way, so a changed function there never marks them as callers: `callers({"pipeline_counts"})` returns only itself, without `_pipeline`. This breaks R11b and design step 4. Fix: count every `.attr` in a chain whose root name is in `seen`, and add a test in `tests/test_round_tests.py` where a caller reaches the changed function as `binding.module.name`.
- CHANGE: [correctness] .sdlc/round-tests.py:263: both scripts dispatch through the `@command` registry (`COMMANDS[args.cmd].run`), so no definition names a `cli_*` adapter and the caller walk ends there. Tests that run the command through `main()` with argv are skipped. For a change to `cmd_ship`, `tests/test_ship_rounds.py:449` and `tests/test_ship_marker.py:166` both run `["ship", "001"]` through `sdlc.main()`, and neither is selected. The intent asks for the tests that exercise what the diff changed. Fix: when a definition decorated `@command("<name>", …)` is in the caller set, also select the test files that hold that command name as a quoted string, and add a test for it.

## Notes

- NIT: plugins/factory/scripts/factory.py:1605: `run_digest()` covers the base branch's `check` but not `round_check`, so a held build approval stays good after the command its round gates run has changed; include `round_check` in the digest when it is set {robustness S med}
- NIT: plugins/factory/scripts/run_state.py:514: `verdicts`' `gate.command` still names `check` for a round that runs `round_check`, so it disagrees with the record's `Command:` line {robustness M low}

**Done well**
- A full attempt's record is unchanged, and `round_check` is read from the base branch alone.
- The landing and train gate states read only land records and the train's own gates, so I found no path where a round check's PASS stands in for the full check.
- The gate tests cover the checkout's own config being ignored, stale `SDLC_*` values being stripped, and all three fallbacks.

**Already in the ledger**
- D1 (the build skill clause) and D2 (the scope-aware selector) are open defaults, and I raise no objection to either. The two changes above are misses that D2's stated risk (a caller named only inside a string) doesn't clearly cover. The first also contradicts D2's own "attribute of one" rule.

**What I ran**
- `tests/test_round_tests.py`: 22 passed.
- A read-only probe of the selector's `callers()` and `code_names()` against the real suite, from a temporary script in `/tmp` that I removed afterwards.
- I did not run the gate. Its record for round 1 is PASS (`./check.sh`, 319 s).
