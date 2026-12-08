I addressed all 14 kept changes and both nits; nothing is committed. A full run through the gate slot passed (5240 passed, 30 skipped, both validates). I can't cite that run below, because I ran it with its output redirected and then echoed its exit code. The cited named runs pass: 1464 tests across the 13 test files this rework touched or depends on, and ruff is clean.

## Kept changes

- **code, attribute chains (`round-tests.py:201`):** an attribute now counts anywhere in a chain that starts from a module-level name. `sdlc.factory_records.pipeline_counts` therefore makes `_pipeline` a caller, and `sdlc.closing.cmd_close` is followed too. Pinned by `test_a_caller_through_a_chain_is_found_to_a_fixed_point`.
- **code, command dispatch (`round-tests.py:263`):** `main()` reaches a command only through argv, never by naming the function. So when a function decorated `@command("<name>")` is among the callers, the tests that hold that name quoted now run. A change to `cmd_ship` now picks `test_ship_rounds.py` and `test_ship_marker.py`, and breaking `_inherit_lock` picks `test_cleanup.py` and `test_push.py`. Pinned by `test_a_command_run_through_main_is_found_by_its_name`.
- **test, exit 5:** the fake `uv` and `claude` now fail only on the call named in `FAIL_ON`. `test_round_check_has_no_tolerance_for_pytests_exit_5` fails pytest alone and checks exit 5 with neither validate run.
- **test, the second half of `test_a_changed_function_…`:** it now restores the file first and changes only `LIMIT`. It checks that both tests are picked and the unrelated one isn't.
- **test, fixed point:** a second script calls `pkg.app.helper()`, with a caller of that caller defined above it. Making the loop stop after one pass fails the test.
- **test, `main()` printing:** `test_main_prints_the_selection_one_a_line` checks the exact sorted lines for two paths, and that an empty `SDLC_CHANGED` prints the always-run set.
- **test, empty input to `round-check.sh`:** `test_round_check_with_no_changed_path_runs_the_always_set_and_validates` checks that the selector, pytest and both validates run, with no ruff and no `check.sh`.
- **test, `uv_run`:** a test file whose only marker is `uv_run` is picked on a script change.
- **test, the error paths:** a script that won't parse picks the tests naming its file. A `select` that raises makes `main()` print `tests/`.
- **behaviour, `sdlc.closing.cmd_close`:** fixed by the same chain change as the first item.
- **docs, `REFERENCE.md:273`:** the `SDLC_CPUS` list now includes `round_check` in a build round.
- **docs, `REFERENCE.md:1968`:** `gate_fail` now says `check`, or `round_check` on a build round when it is set, and `check` on every landing.
- **docs, `builder.md:60` and `:185`:** the round's gate is `check`, or `round_check` when the base branch sets one, marked `Scope: round`. The landing's gate always runs the full `check`. The advice to run named tests, and to use `factory.py check` for a full run, is kept.
- **docs, the reviewer paragraph:** updated in `reviewer-code.md`, `arbiter.md` and the six other reviewers. In `reviewer-code.md`, `reviewer-test.md` and `reviewer-behaviour.md`, "the whole suite's result" now says that a `Scope: round` record covers only the tests the round check picked. Two tests in `tests/test_skills.py` pinned the old words, so I updated their phrases. The rules they hold are unchanged: never run the whole suite another way, and run named tests only.

## Nits

- **`run_digest()`:** it now takes the base branch's `round_check` when one is set, at all four places it is called. When it is unset the digest is unchanged. Pinned by `test_the_run_digest_covers_the_round_check_when_set`, which I saw fail first. Ticked in notes.md.
- **The tests' helpers in the name graph:** pinned by `test_a_test_reaching_a_change_through_its_helpers_runs`, where a test reaches the changed function only through a helper in `tests/`.

I wrote the new selector and script tests against code that was already fixed, so I didn't see them fail first. Instead I applied nine mutations, one per test, each removing what the test pins (the chain rule, the fixed-point loop, the command rule, the helpers in the graph, `uv_run`, `main()`'s printing, the parse fallback, `|| true` after pytest, `${SDLC_CHANGED:-}`). Each test failed on its own mutation, and every file was restored afterwards.

On this change's own diff, the selector now picks 66 of 73 test files for `factory_records.py`, 67 for `factory.py` and 32 for `retro.py`. That is more than before, because the two fixes add callers that were wrongly dropped. plan.md's departures section records all of this.

## Decisions

The two round-1 defaults, D1 (the skill clause) and D2 (scope-aware references), still stand. This round extends what D2 counts as a reference by the two reviewer fixes, and raises no new decision.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory.py tests/test_factory_docs.py tests/test_prompts.py tests/test_factory_decisions.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_factory_gate.py tests/test_factory_seed.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
