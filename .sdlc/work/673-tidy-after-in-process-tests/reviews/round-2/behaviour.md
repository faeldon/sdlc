VERDICT: PASS

The change I kept last round is fixed. `tests/test_factory_seed.py` now makes `test_open_seed_writes_the_approved_intent` assert that open-seed's `new` ran as an `sdlc.py` child. `tests/test_land.py` has a new test showing that both tests the intent names fail with their mark removed. I raised no new points.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, Scope: round). I didn't run the gate or the whole suite.
- `decisions.md` holds nothing that blocks. The builder's `[default]` decision, to make the seed test assert the child launch, matches what I kept last round.
- `tests/test_factory_tune.py` still has one `REAL_SDLC` use. That is the test kept real (line 105), as the intent allows.

## Evidence
I ran four tests with `uv run --group dev pytest -q`, and all 4 passed in 3.5s:
- `test_the_seed_and_spike_boundary_tests_fail_unmarked` runs the seed and spike tests in a child pytest with the `real_processes` mark stripped. It passed, so both tests fail unmarked, each for its own reason. The spike test is refused by the guard's `sh -c` check. The seed test fails on its new count of the `new` child launch.
- `test_a_script_process_outside_the_boundary_set_fails` covers the `sh -c` refusal. A command that runs either script is refused. `echo sdlc-py` still runs, and `git` is never refused.
- `test_a_timed_out_scope_takes_its_children_with_it` is the shortened-limit scope test. It passed.
- `test_open_seed_writes_the_approved_intent` passed when marked.

`git status` shows only the six expected files changed, plus the change folder.
