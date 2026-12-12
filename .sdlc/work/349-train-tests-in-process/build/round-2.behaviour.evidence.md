# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e1862fd-ebce-4c42-829a-58243ad82f03
Task: review

### Call 1

Command:
    cd .sdlc/work/349-train-tests-in-process; ls -R; git -C ../../.. log --oneline -8
Exit: 0
Output:
    builder.sessions
    costs.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/349-train-tests-in-process/.sdlc/work/349-train-tests-in-process; cat spec.md checks.md decisions.md build/round-2.gate.md build/round-2.md reviews/round-1/behaviour.md
Exit: 0
Output:
    created: 2026-12-12
    updated: 2026-12-12
    ---

    # 349 — The train and landing tests run their steps in-process · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Every check below runs with no person present. The two timing outcomes (half the test time, no test over 20s alone) are in **Verification**, as the person's measurement. The reason is given there.

    1. R1. With the in-process mode on, `factory._sdlc(args, cwd, pinned=...)` runs the `sdlc` module the test file loaded, through its own `main()`, in the test's process. The call gets `sys.argv`, the working directory and `os.environ` exactl
       - `test_in_process_sdlc_answers_as_the_script_does` runs `config` and a refused `ship` both ways in one scratch repo and compares exit and JSON. It is in the boundary set.
       - `test_in_process_sdlc_gets_the_env_the_script_would` compares, for `pinned` True and False, the env the real `_sdlc` hands to `subprocess.run` (stubbed, no process) with the `os.environ` the in-process call ran under.
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/349-train-tests-in-process; git status --short; git diff --stat; git log --oneline main..HEAD; cat .sdlc/work/349-train-tests-in-process/build/round-2.files
Exit: 0
Output:
     M tests/factory_helpers.py
     M tests/test_land.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/349-train-tests-in-process/
    ?? tests/in_process.py
     docs/CONTRIBUTING.md     |  13 +++
     pyproject.toml           |   1 +
     tests/factory_helpers.py |   8 +-
     tests/test_land.py       | 258 ++++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_train.py      |  30 +++++-
     tests/train_driver.py    |   4 +-
     6 files changed, 306 insertions(+), 8 deletions(-)
    fe7564b8e2fcc32b5f85dfc3cefb9a2587d742baba8e696c02f56f26acbdcc44  docs/CONTRIBUTING.md
    4cd6aa56466f4e9e0c055f5d3af8cfeded8a838e8ac25188f79d32ca65693ae9  pyproject.toml
    bdc31710bb0078315ea73531d6f256676b56e18104c76be4da02d0a9c68dcc44  tests/factory_helpers.py
    dc40840d4470c5debd8ba1f3d26370560a1a139ceaef0a376f75bba9caae354d  tests/in_process.py
    9a6e28fd5b7066a4418782661f145c94565d70f2dd60745efa74fd6990b524a7  tests/test_land.py
    83793c52954293f0536306aa7aef79017a61fbd16050ae30abf534d08ef4fbda  tests/test_train.py
    10a1c7e42b05924301fc7e845bfd5f04ac0919a9333917e0b0b73e2f4151d216  tests/train_driver.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/349-train-tests-in-process; git diff -- tests/test_land.py tests/test_train.py docs pyproject.toml tests/train_driver.py tests/factory_helpers.py
Exit: 0
Output:
     @pytest.mark.skipif(os.name != "nt", reason="kills a process tree with taskkill, on Windows")
    +@pytest.mark.real_processes
     def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
         """171 R17 (idea 2026-11-18-67): `train --run` in a process group of its own, killed with its
         whole tree by `taskkill /T /F` while the host's check blocks at the gate, leaves state a
    diff --git a/tests/train_driver.py b/tests/train_driver.py
    index d9f3504f..a7f5796a 100644
    --- a/tests/train_driver.py
    +++ b/tests/train_driver.py
    @@ -3,8 +3,8 @@ reading's step done by the command it names, in process, agents stood in for by

     It takes the `factory` module as an argument, since each test file loads `factory.py` by path
     under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it
    -(147 R15); `train --run` can't be the tests' driver, since a monkeypatch can't reach the agents it
    -starts in subprocesses.
    +(147 R15), so a test can stand in a reply by a callback at the step that asks for it; the loop's
    +own steps also run in-process there (`tests/in_process.py`, 349), but for the boundary set.

     It also holds the stand-in `claude` the loop's tests put on `PATH` (`fake_claude()`), which
     answers each agent by its name and the change whose worktree it runs in.

### Call 5

Command:
    uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
Exit: 0
Output:
    ......s....                                                              [100%]
    10 passed, 1 skipped, 447 deselected in 125.69s (0:02:05)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py::test_this_files_steps_run_in_process tests/test_land.py::test_an_in_process_step_answers_in_the_loops_shapes tests/test_land.py::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state tests/test_land.py::test_in_process_sdlc_answers_as_the_script_does tests/test_land.py::test_in_process_sdlc_gets_the_env_the_script_would tests/test_land.py::test_in_process_sdlc_runs_only_the_factorys_own_version tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_land.py::test_git_calls_leaves_out_an_in_process_call tests/test_land.py::test_the_boundary_set_is_named
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 2.04s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_a_driven_train_reads_git_within_its_bound tests/test_suite_shape.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 56%]
    ........................................................................ [ 84%]
    ........................................                                 [100%]
    256 passed in 26.20s

### Call 8

Command:
    git diff --name-only main -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    scripts/closing.py
    scripts/factory_records.py
    scripts/metrics.py
    scripts/retro.py
    scripts/sdlc.py

### Call 9

Command:
    for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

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

### Call 11

Command:
    grep -c "reach the agents" tests/train_driver.py
Exit: 0
Output:
    0

### Call 12

Command:
    git rev-parse --short HEAD main; git merge-base main HEAD; git log --oneline HEAD..main
Exit: 0
Output:
    fatal: Needed a single revision
    ac8072a847626f17039662e1349c6bfba22052a6
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check

### Call 13

Command:
    git diff --name-only HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    git diff --stat ac8072a8 main -- tests scripts plugins; git diff ac8072a8 main -- scripts plugins | grep -nE '^\+[A-Za-z_]+[^=]*= *(\{\}|\[\]|set\(\)|None|threading\.local\(\))'
Exit: 0
Output:
     scripts/closing.py                  |  63 ++-
     scripts/factory_records.py          | 152 +++++++
     scripts/metrics.py                  | 175 +++++---
     scripts/retro.py                    | 329 ++++++++++++---
     scripts/sdlc.py                     |  36 +-
     tests/test_archive.py               | 139 +++++-
     tests/test_autopilot.py             |   3 +-
     tests/test_decision_alternatives.py |   3 +-
     tests/test_findings.py              |   2 +-
     tests/test_metrics.py               | 123 +++++-
     tests/test_modules.py               | 104 ++++-
     tests/test_next_up.py               |  40 ++
     tests/test_records_ledger.py        |  16 +-
     tests/test_retro.py                 | 821 +++++++++++++++++++++++++++++++++++-
     tests/test_sdlc.py                  |  16 +
     tests/test_skills.py                |  32 ++
     16 files changed, 1887 insertions(+), 167 deletions(-)

### Call 15

Command:
    git diff --stat ac8072a8 main -- tests scripts plugins
Exit: 0
Output:
     scripts/closing.py                  |  63 ++-
     scripts/factory_records.py          | 152 +++++++
     scripts/metrics.py                  | 175 +++++---
     scripts/retro.py                    | 329 ++++++++++++---
     scripts/sdlc.py                     |  36 +-
     tests/test_archive.py               | 139 +++++-
     tests/test_autopilot.py             |   3 +-
     tests/test_decision_alternatives.py |   3 +-
     tests/test_findings.py              |   2 +-
     tests/test_metrics.py               | 123 +++++-
     tests/test_modules.py               | 104 ++++-
     tests/test_next_up.py               |  40 ++
     tests/test_records_ledger.py        |  16 +-
     tests/test_retro.py                 | 821 +++++++++++++++++++++++++++++++++++-
     tests/test_sdlc.py                  |  16 +
     tests/test_skills.py                |  32 ++
     16 files changed, 1887 insertions(+), 167 deletions(-)

