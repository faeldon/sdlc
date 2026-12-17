# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 35a7eb11-b606-4c0e-ac39-e2273dc79abc
Task: review

### Call 1

Command:
    cd .sdlc/work/420-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: 79fe408bec85763a
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 426.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/420-scratch-repos-never-gc-and-git-failures-say-why && git status --short; git diff HEAD --stat; git diff HEAD -- tests | head -200
Exit: 0
Output:
    +
    +@pytest.hookimpl(wrapper=True)
    +def pytest_runtest_makereport(item, call):
    +    """A test failing on a `CalledProcessError` shows what the command said (420): its captured
    +    stderr, else its stdout, as a section of the report, which pytest otherwise leaves at the
    +    command and its exit. It only adds a section; the outcome is pytest's."""
    +    report = yield
    +    error = call.excinfo.value if call.excinfo else None
    +    if isinstance(error, subprocess.CalledProcessError):
    +        said = _said(error.stderr).strip() or _said(error.stdout).strip()
    +        cmd = error.cmd
    +        shown = " ".join(map(str, cmd)) if isinstance(cmd, (list, tuple)) else str(cmd)
    +        if said:
    +            report.sections.append((f"output of `{shown}`", said))
    +    return report
    +
    +
     @pytest.fixture(autouse=True)
     def no_machine_hold(monkeypatch) -> None:
         """A test never inherits the weight an agent session holds (355 R7): the factory tells every

### Call 3

Command:
    uv run --group dev pytest tests/test_git_harness.py -q -p no:cacheprovider
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 32.53s

### Call 4

Command:
    cat tests/test_git_harness.py
Exit: 0
Output:
        assert "said on stdout" in _sections(report)
        assert "b'" not in _sections(report)


    @pytest.mark.portable
    def test_the_hook_adds_nothing_to_any_other_report():
        """A pass, another exception, or a process error with nothing captured adds no section."""

        def other() -> None:
            raise ValueError("boom")

        def silent() -> None:
            raise subprocess.CalledProcessError(1, ["git", "x"])

        for call in (
            pytest.CallInfo.from_call(lambda: None, "call"),
            pytest.CallInfo.from_call(other, "call"),
            pytest.CallInfo.from_call(silent, "call"),
        ):
            assert _report(call).sections == []

