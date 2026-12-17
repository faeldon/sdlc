"""What `conftest.py` does for every test's git (420): no scratch repo runs git's automatic gc or
maintenance, which detaches after a commit and repacks while the test's next command reads `HEAD`,
and a test failing on a `CalledProcessError` shows the command's own output in its report."""

from __future__ import annotations

import subprocess
from pathlib import Path

import conftest
import pytest


def _git_config(name: str, cwd: Path) -> str:
    """The value a child `git config --get` reads for `name` from `cwd`."""
    return subprocess.run(
        ["git", "config", "--get", name],
        cwd=cwd,
        check=True,
        capture_output=True,
        encoding="utf-8",
    ).stdout.strip()


@pytest.mark.portable
def test_no_scratch_repo_runs_git_automatic_gc_or_maintenance(tmp_path: Path):
    """The session's global config turns both off, and a child git reads it in a fresh repo."""
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    assert _git_config("gc.auto", tmp_path) == "0"
    assert _git_config("maintenance.auto", tmp_path) == "false"


def _report(call: pytest.CallInfo) -> pytest.TestReport:
    """`call`'s report as the hook's wrapper is handed it, through conftest's hook, driven by
    hand: pytest's own report first, then what the hook adds."""
    report = pytest.TestReport(
        nodeid="t",
        location=("t", 0, "t"),
        keywords={},
        outcome="failed" if call.excinfo else "passed",
        longrepr=None,
        when=call.when,
    )
    hook = conftest.pytest_runtest_makereport(None, call)
    next(hook)
    with pytest.raises(StopIteration) as stop:
        hook.send(report)
    assert stop.value.value is report
    return report


def _sections(report: pytest.TestReport) -> str:
    return "\n".join(f"{title}\n{body}" for title, body in report.sections)


@pytest.mark.portable
def test_a_failing_git_calls_report_carries_gits_message(tmp_path: Path):
    """A `check=True` git call with its output captured fails with git's stderr in the report,
    and the test's outcome stays failed."""
    call = pytest.CallInfo.from_call(
        lambda: subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=tmp_path,
            check=True,
            capture_output=True,
            encoding="utf-8",
        ),
        "call",
    )
    report = _report(call)
    assert report.outcome == "failed"
    assert "not a git repository" in _sections(report).lower()
    assert "git rev-parse HEAD" in _sections(report)


@pytest.mark.portable
def test_the_report_shows_stdout_when_stderr_is_empty_and_decodes_bytes():
    """With no stderr the report shows stdout; captured bytes are decoded, never `b'…'`."""

    def fail() -> None:
        raise subprocess.CalledProcessError(1, ["git", "x"], output=b"said on stdout", stderr=b"")

    report = _report(pytest.CallInfo.from_call(fail, "call"))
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
