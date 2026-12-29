# Round 1 report: 673-tidy-after-in-process-tests

Two of the three items are fully done. The guard item is done only for the spike test: `test_open_seed_writes_the_approved_intent` still passes with its mark taken off, and no `Popen` guard can change that (D2 below). The full gate didn't run: my `factory.py check 673` was stopped by the session's time limit before it printed anything, so the round's gate will run it. The touched test files pass by name: 534 passed.

## Slices built

**1. `_host_scope()` waits through `_communicate_whole()`.**
- `scripts/sdlc.py`: `_host_scope()` now calls `_communicate_whole(proc, CASE_SCOPE_TIMEOUT)`. It keeps only its own `TimeoutExpired` branch, which returns `timed out after {CASE_SCOPE_TIMEOUT}s`. The duplicate kill and `BaseException` branches are gone, since the helper already kills the group on a timeout or a Ctrl-C.
- The docstring now names the helper. What the function returns is unchanged.
- `tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it` no longer sets `CASE_SCOPE_TIMEOUT` to 3. It wraps `sdlc._communicate_whole`, as `test_acceptance.py` does, and checks that the scope was given the real limit, `[CASE_SCOPE_TIMEOUT]`. Once the fake scope has written its grandchild's pid, the wrapper gives it a 0.2 s limit. The test now checks the exact `timed out after 60s` text and still checks that the grandchild is dead.
- **Red first:** before the code change the test failed on `assert [] == [60]`, because the wrapper was never reached. That run took 32 s; the test passes in about a second now.
- **Proof it can fail:** that red run was the broken run. The code it ran against was the old direct `proc.communicate()` call, and the test went red on its assertion. The Windows taskkill test and the interrupt test still pass unchanged.

**2. The guard refuses an `sh -c` child that runs either script.**
- `tests/in_process.py`: `_script_argv()` now also returns true for an argv whose first item is named `sh`, followed by `-c` and a command. The command must name `sdlc.py` or `factory.py` as a word, alone or at the end of a path (`_NAMES_SCRIPT`). Git is still never refused.
- `tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails` now also expects two `sh -c` commands to be refused. It also checks that `sh -c "echo sdlc-py"` still runs, so a command that only resembles a script name is allowed. It builds the argv with `factory._sh()` because the test is marked `portable` (it runs on Windows too).
- New `tests/test_land.py::test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked`:
  - It runs `test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record` in a child pytest, through a one-hook plugin that takes off the `real_processes` mark.
  - It checks that the run fails with `InProcessRefused`.
  - It is marked `needs_uv`, like the spike test it runs.
- **Proof it can fail:** I broke the guard by making the `sh` branch always false (`sh = False and …`). Both tests went red on their assertions: `DID NOT RAISE InProcessRefused`, and `assert (0 == 1)` with the child printing `1 passed`. I put the line back with Edit and both passed again.
- **Not done for the seed test:** `test_open_seed_writes_the_approved_intent` still passes without its mark. Traced, it starts no `sh -c` child at all: marked, its real processes are `factory._sdlc()`'s `uv run --script sdlc.py …` calls; unmarked, the stand-in replaces those calls and nothing starts. It stays held by `REAL_PROCESS_TESTS` alone, like `test_spike_runs_only_git_and_sdlc`.

**3. The `REAL_SDLC` fallbacks in `tests/test_factory_tune.py` go through `in_process.sdlc_stand_in`.**
- The non-`tune` calls in `test_tune_s_core_part_holds_the_core_keys…` and in the parametrized `test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read` now use the stand-in.
- `test_tune_prints_a_key_a_line_and_writes_nothing` keeps the real call, as intended.
- A trace that logs every process naming `sdlc.py` across the whole file now records only that test's two launches (`config` and `tune`).
- This item changes how the tests run, not what they check, so it needed no broken run.

No test was renamed, merged or deleted. `REAL_PROCESS_TESTS` is unchanged.

**Stray file, cleaned up:** while the guard was broken for the proof, one of the test's commands really ran and left `s.txt` in the worktree root. I deleted it and changed that command to `sdlc.py config 2>&1`, so it writes nothing if the guard ever fails again. The tree now holds only the five changed files and the change folder.

No `plan.md`, `notes.md` or `checks.md`. The docs don't restate the guard's rules or anything else this diff changed (search under Evidence).

- FINDING: The intent says `test_open_seed_writes_the_approved_intent` starts an `sh -c` child that runs `sdlc.py`. It doesn't. Marked, its real processes are `factory._sdlc()`'s `uv run --script sdlc.py …` calls, which the in-process stand-in replaces, so unmarked it starts nothing and no `Popen` guard can make it fail. Only the spike test meets the outcome "each of the two tests fails when its mark is removed".
- DECISION: [default: spec] Leave `test_open_seed_writes_the_approved_intent` held by `REAL_PROCESS_TESTS` alone, as `test_spike_runs_only_git_and_sdlc` already is? Going ahead with that unless told otherwise.
  - OPTION: leave it held by the list alone. No assertion that only restates the test's own mode; the outcome is met for one test of the two.
  - OPTION: add an assertion that `factory._sdlc` is the real one (`not hasattr(factory._sdlc, "__wrapped__")`). It fails unmarked, but it checks the test's setup, not what open-seed does.
  - WHY: an assertion about the test's own mode adds nothing the boundary list doesn't already hold.
- DECISION: [default: spec] The guard matches `sh -c` by either script's file name as a word in the command (alone, or at the end of a path), not by anything narrower. Going ahead with that unless told otherwise.
  - OPTION: match by file name. Simple, and catches every way a command can run the script; it could refuse a command that only mentions the name, which in tests costs one mark.
  - OPTION: match only an interpreter or `uv` followed by the script. Narrower, but it misses a direct `./sdlc.py` run and other shapes.
  - WHY: the guard is test-only, so refusing too much costs a visible failure, while refusing too little lets a test pass unmarked.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it`, before the code change: 1 failed, `assert [] == [60]`, in 32.32 s. After it, `-k 'timed_out or interrupted or timeout'`: 5 passed.
- `pytest tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails`, before the guard change: failed, `DID NOT RAISE InProcessRefused`. After it, with `tests/test_spawn_git.py`: 40 passed.
- Spike test and seed test run with the mark stripped by a temporary plugin: spike failed with `InProcessRefused` on the `/bin/sh -c "…python" "…sdlc.py" status …` argv; seed passed (`1 failed, 1 passed`). A trace of both with their marks kept showed seed's only script launches were `uv run --quiet --script …/sdlc.py …` calls, no `sh -c`.
- The new unmarked-boundary test with the guard-rules test: 2 passed. With the `sh` branch broken, both failed on their assertions. Restored: 2 passed.
- `pytest -q tests/test_factory_tune.py`: 26 passed. Tracing every process that names `sdlc.py` across the file: 2 (`config` and `tune`, from the one kept-real test).
- `ruff check` and `ruff format --check` on the five changed files: all checks passed, all formatted.
- `pytest -q tests/test_host_cases.py tests/test_factory_tune.py tests/test_spawn_git.py tests/test_windows.py` plus the three named `test_land.py` tests: 534 passed in 78.62 s. After the `s.txt` fix, the guard-rules test again: 1 passed.
- `factory.py check 673`: stopped by the session's time limit before printing any output, so no result.
- Docs search: `git grep` for the guard's wording (`_script_argv`, "refuses a script process", the guard and the in-process mode) across `docs`, `README.md`, `plugins/factory/README.md`, `.sdlc/*.md` and `AGENTS.md` found nothing that restates the guard's rules. `REAL_PROCESS_TESTS` is unchanged.
