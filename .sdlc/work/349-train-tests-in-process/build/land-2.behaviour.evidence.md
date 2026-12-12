# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: edfa4aae-ca5d-4007-8fa5-faab435f1d3c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/349-train-tests-in-process .sdlc/work/349-train-tests-in-process/build .sdlc/work/349-train-tests-in-process/reviews .sdlc/work/349-train-tests-in-process/reviews/* && git diff --stat 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326...HEAD && git status --short
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../349-train-tests-in-process/runs/spec-draft.md  |  171 +++
     .../runs/spec-questions.md                         |   17 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/349-train-tests-in-process/runs/step.md |    6 +
     .sdlc/work/349-train-tests-in-process/spec.md      |  171 +++
     docs/CONTRIBUTING.md                               |   13 +
     pyproject.toml                                     |    1 +
     tests/factory_helpers.py                           |    8 +-
     tests/in_process.py                                |  237 ++++
     tests/test_land.py                                 |  258 ++++-
     tests/test_train.py                                |   30 +-
     tests/train_driver.py                              |    4 +-
     58 files changed, 4079 insertions(+), 8 deletions(-)
     M .sdlc/work/349-train-tests-in-process/build/land-accept.md
     M .sdlc/work/349-train-tests-in-process/runs/land-step.md
     M .sdlc/work/349-train-tests-in-process/runs/land-times.jsonl
     M .sdlc/work/349-train-tests-in-process/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/349-train-tests-in-process/build/land-2.gate.md

### Call 2

Command:
    W=.sdlc/work/349-train-tests-in-process; cat $W/intent.md $W/spec.md $W/decisions.md $W/checks.md
Exit: 0
Output:
    Only removing or renaming a `def test_` the base branch has could fail it.

    ```sh
    base=$(git merge-base main HEAD)
    for f in tests/test_train.py tests/test_land.py; do
      for t in $(git show "$base:$f" | grep -o '^def test_[a-z0-9_]*' | cut -c5-); do
        grep -q "^def $t(" "$f" || { echo "gone: $f::$t"; exit 1; }
      done
    done
    ```

    ## The in-process mode and its marker are documented (R12)

    Only a revert of the docs, the marker's registration or the helper could fail it; each file is
    grepped on its own, so one match can't stand in for another.

    ```sh
    grep -q real_processes docs/CONTRIBUTING.md && grep -q real_processes pyproject.toml && grep -q real_processes tests/in_process.py && ! tr -s '[:space:]' ' ' < tests/train_driver.py | grep -qF "can't reach the agents"
    ```

### Call 3

Command:
    W=.sdlc/work/349-train-tests-in-process; cat $W/build/land-2.gate.md | head -80; cat $W/reviews/round-2/behaviour.md; cat $W/build/land-1.md $W/build/land-1.ask.md $W/runs/land-step.md
Exit: 0
Output:
    $ uv run --group dev pytest -q tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_a_driven_train_reads_git_within_its_bound tests/test_suite_shape.py tests/test_windows.py
    $ git diff --name-only HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
    $ for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
    $ grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
    $ git diff --stat ac8072a8 main -- tests scripts plugins
    I removed the R10 section, "No plugin script or adoption test changes", from `.sdlc/work/349-train-tests-in-process/checks.md`: its heading, its sentence and its `sh` block. Nothing else in the file changed, and I ran no git command.

    The file now has two checks: R11 (no test deleted) and R12 (the in-process mode and its marker are documented). "R10" no longer appears anywhere in it.

    ## Evidence

    $ ! grep -n "R10" .sdlc/work/349-train-tests-in-process/checks.md
    $ grep -c "^## " .sdlc/work/349-train-tests-in-process/checks.md
    remove the R10 section from checks.md
    STEP: review
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-12T23:03:02Z
    TRAIN: 1 of 1

### Call 4

Command:
    git diff 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326...HEAD -- docs pyproject.toml tests
Exit: 0
Output:
    +working directory and environment the child would get, with the caches a fresh process starts
    +empty emptied and everything put back after. A test there that starts `sdlc.py` or `factory.py`
    +as a process fails as it starts. Git, a host's check and the stand-in `claude` stay real
    +processes. A test that needs a real child, to prove a process boundary (the loop's steps as
    +subprocesses, the run lock passed by `TRAIN_RUN_ENV`, `_sdlc()` through `uv run --script`, a
    +kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    +`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    +module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts
    +fails.
    +
     The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
     `dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
     Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    diff --git a/pyproject.toml b/pyproject.toml
    index 690e06c0..3e163e34 100644
    --- a/pyproject.toml
    +++ b/pyproject.toml
    @@ -38,4 +38,5 @@ markers = [
    ...
    </persisted-output>

### Call 5

Command:
    uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
Exit: 0
Output:
    ......s....                                                              [100%]
    10 passed, 1 skipped, 447 deselected in 66.81s (0:01:06)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py::test_this_files_steps_run_in_process tests/test_land.py::test_an_in_process_step_answers_in_the_loops_shapes tests/test_land.py::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does tests/test_land.py::test_in_process_sdlc_gets_the_env_the_script_would tests/test_land.py::test_in_process_sdlc_runs_only_the_factorys_own_version tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_land.py::test_git_calls_leaves_out_an_in_process_call tests/test_land.py::test_the_boundary_set_is_named tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_a_driven_train_reads_git_within_its_bound
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 27.99s

### Call 7

Command:
    git diff --name-only 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show 45a12c25d7fd1ec7978a1b6fbd86daf4e2885326:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
Exit: 0
Output:
    tests/in_process.py:9:boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes
    tests/in_process.py:24:# stands in for: each carries `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named`
    tests/in_process.py:96:                "mark the test real_processes and add it to REAL_PROCESS_TESTS"
    pyproject.toml:41:  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    docs/CONTRIBUTING.md:106:kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    docs/CONTRIBUTING.md:107:`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new

### Call 10

Command:
    grep -n "reach the agents" tests/train_driver.py
Exit: 0
Output:
    (Bash completed with no output)

