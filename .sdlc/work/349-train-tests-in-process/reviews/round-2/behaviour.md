VERDICT: PASS

The end-to-end path does what the spec says. The boundary set passed as real processes (10 passed, 1 skipped), and the in-process mode's own tests passed. All four changes kept from last round are made:

- Both parity tests are marked `portable`.
- `test_train.py` has a test that fails if its fixture doesn't install the stand-ins.
- The R3 test pins argv, each step's working directory, the env, the empty stdin and what `said` holds.
- `checks.md` exists, with R10, R11 and R12.

## Notes

What I expect of each check in `checks.md`. I read them and did not run them.

- **No plugin script or adoption test changes (R10):** pass. It diffs the working tree against the merge base, and no script, `tests/test_adoption.py` or `tests/uv_run.py` differs from `HEAD`, which is that merge base.
- **No test is deleted from the train and landing files (R11):** pass. The spec's own comparison against `main` lists no missing test.
- **The in-process mode and its marker are documented (R12):** pass. `real_processes` is in all three files, and the diff of `tests/train_driver.py` removes the old "can't reach the agents" sentence.

Other points:

- **`main` has moved on:** it has commits past this branch's point that change scripts and tests, but not `tests/test_train.py` or `tests/test_land.py`. A plain `git diff main` therefore lists scripts this change never touched. The landing's full gate covers the rebased tree.
- **Suite:** I didn't run the gate or the whole suite. `build/round-2.gate.md` records attempt 2 as passing, with `Scope: round`.
- **Timing:** the two timing measurements in the spec's Verification are the person's to make, and I didn't run them. So the halved test time and the 20s limit per test are unmeasured here.
- **Windows:** nothing ran on Windows, and the Windows-only kill test is the one that skipped.

## Evidence

$ uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_train.py::test_this_files_steps_run_in_process tests/test_land.py::test_an_in_process_step_answers_in_the_loops_shapes tests/test_land.py::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does tests/test_land.py::test_in_process_sdlc_gets_the_env_the_script_would tests/test_land.py::test_in_process_sdlc_runs_only_the_factorys_own_version tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_land.py::test_git_calls_leaves_out_an_in_process_call tests/test_land.py::test_the_boundary_set_is_named
$ uv run --group dev pytest -q tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_a_driven_train_reads_git_within_its_bound tests/test_suite_shape.py tests/test_windows.py
$ git diff --name-only HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
$ for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
$ grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
$ git diff --stat ac8072a8 main -- tests scripts plugins
