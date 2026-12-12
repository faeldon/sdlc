# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2dcbf8a8-1575-4429-b00b-d75011e6313d
Task: review

### Call 1

Command:
    ls -R .sdlc/work/349-train-tests-in-process | head -50; git status --short; git log --oneline main..HEAD; git diff --stat main...HEAD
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
     M docs/CONTRIBUTING.md
     M pyproject.toml
     M tests/factory_helpers.py
     M tests/test_land.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/349-train-tests-in-process/
    ?? tests/in_process.py

### Call 2

Command:
    git diff; cat tests/in_process.py; cat .sdlc/work/349-train-tests-in-process/checks.md .sdlc/work/349-train-tests-in-process/notes.md
Exit: 1
Output:
            code = e.code
        if code is None:
            return 0
        if isinstance(code, int):
            return code
        print(code, file=sys.stderr)
        return 1


    def _json(text: str) -> dict | None:
        try:
            data = json.loads(text)
        except ValueError:
            return None
        return data if isinstance(data, dict) else None


    def sdlc_stand_in(factory, sdlc):
        """`factory._sdlc()` run in-process: `sdlc.main()` of the loaded module, which must be the
        file `factory.s

### Call 3

Command:
    sed -n 190,500p tests/in_process.py
Exit: 0
Output:
            return code, _json(out), err or out

        def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
            results = []
            for argv, cwd in group:
                code, out, err = _step(factory, sdlc, main, argv, cwd)
                results.append({"argv": argv, "code": code, "said": err, "out": _json(out)})
            return results

        return _run_one, _run_group


    def in_process(monkeypatch, factory, sdlc) -> None:
        """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
        script process started from this process (R7)."""
        monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
        run_one, run_group = step_stand_ins(factory, sdlc)
        monkeypatch.setattr(factory.landing, "_run_one", run_one)
        monkeypatch.setattr(factory.landing, "_run_group", run_group)
        monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 4

Command:
    git diff tests/test_land.py tests/test_train.py tests/train_driver.py; cat .sdlc/work/349-train-tests-in-process/notes.md; ls .sdlc/work/349-train-tests-in-process/checks.md
Exit: 1
Output:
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
    # Notes

    - [ ] A train test's remaining time is git: profiled alone, `test_a_green_train_of_three_gates_once`
      made about 1,150 `git` calls (≈10s of its ≈11s), after this change took `uv`'s launches out.
      The Verification's "at most half" may need fewer git calls per step, which R10 keeps out of
      this change: a seed for the factory's scripts, if the person's measurement falls short.
    ls: .sdlc/work/349-train-tests-in-process/checks.md: No such file or directory

### Call 5

Command:
    uv run --group dev pytest -q -m real_processes tests/test_train.py tests/test_land.py
Exit: 0
Output:
    ......s....                                                              [100%]
    10 passed, 1 skipped, 446 deselected in 71.69s (0:01:11)

### Call 6

Command:
    git diff --name-only main -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    scripts/closing.py
    scripts/factory_records.py
    scripts/metrics.py
    scripts/retro.py
    scripts/sdlc.py

### Call 7

Command:
    for f in tests/test_train.py tests/test_land.py; do comm -23 <(git show main:$f | grep -o '^def test_[a-z0-9_]*' | sort) <(grep -o '^def test_[a-z0-9_]*' $f | sort); done
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    grep -n real_processes docs/CONTRIBUTING.md pyproject.toml tests/in_process.py
Exit: 0
Output:
    docs/CONTRIBUTING.md:106:kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    docs/CONTRIBUTING.md:107:`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    tests/in_process.py:9:boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes
    tests/in_process.py:24:# stands in for: each carries `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named`
    tests/in_process.py:96:                "mark the test real_processes and add it to REAL_PROCESS_TESTS"
    pyproject.toml:41:  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",

### Call 9

Command:
    grep -n "can't reach the agents" tests/train_driver.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "in_process or held_lock or module_cache or script_process or git_calls_leaves or boundary_set or git_within"
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 445 deselected in 23.77s

### Call 11

Command:
    git diff --name-only main...HEAD -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    git status --porcelain -- scripts plugins tests/test_adoption.py tests/uv_run.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    git log --oneline HEAD..main
Exit: 0
Output:
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check

### Call 14

Command:
    git diff HEAD...main -- scripts plugins/factory/scripts | grep -nE '^\+[A-Za-z_]+[^=]*= *(\{\}|\[\]|set\(\)|None|threading\.local\(\))'
Exit: 0
Output:
    (Bash completed with no output)

