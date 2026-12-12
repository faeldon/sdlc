All four KEPT changes and the nit are done. The new and reworked tests pass by name, the two files' `portable` set passes (139 passed, 1 Windows-only skip), and lint and formatting are clean. I didn't rerun the full suite or the two files whole this round; the script's gate runs them.

**KEPT changes:**
- **code, `portable` on the parity tests:** both `test_in_process_sdlc_answers_as_the_script_does` and `test_in_process_sdlc_gets_the_env_the_script_would` now carry `@pytest.mark.portable`.
- **test, R6 for `test_train.py`'s fixture:** I added `test_this_files_steps_run_in_process` (`portable`, no marker) to `test_train.py`. It asserts that `factory._sdlc`, `landing._run_one` and `landing._run_group` are the in-process stand-ins, and that starting `sdlc.py` as a process raises `InProcessRefused`. With the fixture's condition inverted it failed (`'factory_train' == 'in_process'`); I then restored the condition.
- **test, R3 shapes:** `test_an_in_process_step_answers_in_the_loops_shapes` now replaces `factory.main` with a stub that calls `take_markers()` and records `sys.argv`, the working directory, `os.environ` and `sys.stdin.read()`. Each step runs in a directory other than `main`'s, and the two group members in different ones. The test asserts:
  - argv is `[FACTORY_SCRIPT, *argv]`;
  - the env is `_run_env(main)` without `TRAIN_RUN_ENV`, and stdin is empty;
  - each step ran in its own directory, never `main`'s;
  - `_run_one`'s third value is stdout when there's no stderr, and stderr when there is;
  - the group returns exact dicts, with `said` holding stderr only.

  I kept the existing real-`main` assertions, including argparse's exit 2.
- **test, `checks.md`:** new file with three checks, each run with `sh` and passing:
  - R10: no change to the scripts, `tests/test_adoption.py` or `tests/uv_run.py`, compared against the merge base.
  - R11: every `def test_` on the base branch is still in both files.
  - R12: `real_processes` is grepped in each of the three files on its own, and the joined text of `tests/train_driver.py` no longer holds "can't reach the agents".

**Nit, the depth counter:** `_DEPTH[0] += 1` now comes just before the `try`. First I added a case to `test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state`: a step with a missing `cwd` must leave `_DEPTH == [0]` and the working directory and env as they were. It failed with `[-1] == [0]`, as the nit predicted, and passes after the fix.

`plan.md` is unchanged, since the rework is inside its slices and tests. `notes.md` is unchanged.

- UNTESTABLE: none
- PERSON: run the Verification's two timing measurements, on the base branch and then this branch, on an unloaded machine — the maintainer

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ sh -c 'test -z "$(git diff --name-only "$(git merge-base main HEAD)" -- scripts plugins tests/test_adoption.py tests/uv_run.py)"'
$ sh -c 'base=$(git merge-base main HEAD)
for f in tests/test_train.py tests/test_land.py; do
  for t in $(git show "$base:$f" | grep -o "^def test_[a-z0-9_]*" | cut -c5-); do
    grep -q "^def $t(" "$f" || { echo "gone: $f::$t"; exit 1; }
  done
done'
$ sh -c 'grep -q real_processes docs/CONTRIBUTING.md && grep -q real_processes pyproject.toml && grep -q real_processes tests/in_process.py && ! tr -s "[:space:]" " " < tests/train_driver.py | grep -qF "can'"'"'t reach the agents"'
$ uv run --group dev pytest -q tests/test_land.py::test_an_in_process_step_answers_in_the_loops_shapes tests/test_land.py::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does tests/test_land.py::test_in_process_sdlc_gets_the_env_the_script_would tests/test_land.py::test_the_boundary_set_is_named tests/test_train.py::test_this_files_steps_run_in_process tests/test_suite_shape.py
$ uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py

I've fixed the one test that failed the round-2 gate; everything else in that run passed (5,504 tests).

**What failed:** `test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]`. Last round I marked two parity tests `portable`, and they call the `_repo` helper in `test_land.py`. Its two `write_text` calls named no `newline=`, which the Windows rule requires of any helper a portable test uses. The gate reported it at `_repo:430` and `_repo:431`.

**Fix:** both `write_text` calls in `_repo` now pass `newline="\n"`. Before the fix I ran the failing test by name and saw it red, naming those same two lines.

**Runs after the fix:**
- `tests/test_windows.py`: 252 passed.
- The two files' `portable` set: 139 passed, 1 skipped (the Windows-only kill test).
- `ruff check` and `ruff format --check` are clean.

`plan.md` and `notes.md` are unchanged.

- UNTESTABLE: none
- PERSON: run the Verification's two timing measurements, on the base branch and then this branch, on an unloaded machine — the maintainer

## Evidence

$ uv run --group dev pytest -q tests/test_windows.py
$ uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
