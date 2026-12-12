VERDICT: PASS

The end-to-end path does what the spec says on the rebased tree. The boundary set passed as real processes (10 passed, 1 skipped), and the in-process mode's tests passed along with the two git-read bound tests (13 passed).

## Notes

What I expect of each check in `checks.md` (read, not run):

- **No test is deleted from the train and landing files (R11):** pass. Comparing test names against the rebase base `45a12c25` lists none missing.
- **The in-process mode and its marker are documented (R12):** pass. `real_processes` is in `docs/CONTRIBUTING.md`, `pyproject.toml` and `tests/in_process.py`. I read the `tests/train_driver.py` docstring, and the old "can't reach the agents" sentence is gone.

The R10 section has been removed from `checks.md`, as the person's answer R1 asked. R10 itself still holds: no file under `scripts/` or `plugins/`, nor `tests/test_adoption.py` or `tests/uv_run.py`, differs from the rebase base.

- **Suite:** I didn't run the gate or the whole suite. `build/land-2.gate.md` records `./check.sh` passing on this landing round.
- **Timing:** the spec leaves its two timing measurements (half the test time, no test over 20s alone) to the person. I didn't run them, so both are unmeasured here.
- **Windows:** nothing ran on Windows. The one skip in the boundary set is consistent with the Windows-only kill test.

## Evidence

$ uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_train.py::test_this_files_steps_run_in_process tests/test_land.py::test_an_in_process_step_answers_in_the_loops_shapes tests/test_land.py::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does tests/test_land.py::test_in_process_sdlc_gets_the_env_the_script_would tests/test_land.py::test_in_process_sdlc_runs_only_the_factorys_own_version tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_land.py::test_git_calls_leaves_out_an_in_process_call tests/test_land.py::test_the_boundary_set_is_named tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_a_driven_train_reads_git_within_its_bound
$ git diff --name-only 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
$ for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
$ grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
