# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f7986d56-784c-49f5-b4ed-01aa07504636
Task: review

### Call 1

Command:
    cd .sdlc/work/444-scratch-repos-survive-a-busy-machine && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    - No retry of failed tests or git calls: the fix removes the cause.
    - `./check.sh` stays runnable by hand with no arguments, and many copies can run at once.
    - Temporary directories are still cleaned up, so a busy day doesn't fill the disk.
    - The portable tests still pass on Windows (CI's Windows job).

    ## Open questions

    - Is pytest's cleanup of older numbered session directories really what removes the live
      directory, or is it something else (another tool's temp cleanup, the machine's)? The builder
      finds out before fixing.

    ## Approach

    First confirm the cause: read how pytest 9 numbers and removes its session directories under
    `pytest-of-<user>`, and reproduce two sessions running at once where one's start removes the
    other's `tmp_path`. Then isolate each gate: have `check.sh` (or `conftest.py`) give every pytest
    session its own base temp directory, removed when the session ends, so no other session's start
    can reach it. Add a test that proves two sessions can no longer touch each other's temp base,
    and record the cause and the evidence in `notes.md`. If the cause turns out to be different,
    fix that cause instead and say why in the report.

### Call 2

Command:
    git log --oneline -5 && git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    24bd114d File 2026-12-18-14
    51ad3f6d Close 443-sweep-prompt-assertions-and-two-nits
    528f0b1d Sweep fragile `not in prompt` assertions, and two nits
    70a5cf23 Close 442-split-the-factorys-questions-by-role-and-reason
    42295451 Split the factory's questions by role and reason

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/444-scratch-repos-survive-a-busy-machine && git status --short && git diff HEAD --stat; cat .sdlc/work/444-*/notes.md; cat .sdlc/work/444-*/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: b7f660bdb5e42cfc
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 502.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 4

Command:
    git diff HEAD -- tests/test_git_harness.py; cat tests/test_session_temp.py
Exit: 0
Output:
        suite = tmp_path / "suite"
        suite.mkdir()
        (suite / "pytest.ini").write_text("[pytest]\n", encoding="utf-8", newline="\n")
        (suite / "test_one.py").write_text(
            "def test_one(tmp_path):\n    (tmp_path / 'f').write_text('x')\n",
            encoding="utf-8",
            newline="\n",
        )
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
            + ["-o", "tmp_path_retention_count=1", "test_one.py"],
            cwd=suite,
            env=os.environ | {"PYTEST_DEBUG_TEMPROOT": str(tmp_path / "temp")},
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0, done.stdout + done.stderr
        assert (root / "pytest-2").is_dir(), "the session numbered no folder of its own"
        assert not finished.exists(), "the session's cleanup never ran"
        assert (live / "repo").is_dir()

### Call 5

Command:
    uv run --group dev pytest tests/test_session_temp.py tests/test_git_harness.py -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 0.41s

