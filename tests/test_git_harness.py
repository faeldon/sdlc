"""What `conftest.py` does for every test's git (420): no scratch repo runs git's automatic gc or
maintenance, which detaches after a commit and repacks while the test's next command reads `HEAD`
(444: or writes the objects its `repack -d` prunes), and a test failing on a `CalledProcessError`
shows the command's own output in its report."""

from __future__ import annotations

import json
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


# The git commands that rewrite or prune a repo's object folders, the work a commit hands to a
# detached `maintenance run --auto` (or, before it, `gc --auto`).
HOUSEKEEPING = frozenset({"gc", "maintenance", "repack", "prune", "prune-packed"})


def _started(trace: Path) -> list[list[str]]:
    """The argv of every git process a trace2 event file records, and of every child git
    started: its `start` and `child_start` events."""
    events = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines()]
    return [e["argv"] for e in events if e.get("event") in ("start", "child_start")]


@pytest.mark.portable
def test_no_commit_in_a_scratch_repo_starts_gc_maintenance_or_repack(tmp_path: Path, monkeypatch):
    """444: what removed a scratch repo's object folders under a running test was git's own
    detached `maintenance run --auto` after a commit, whose `repack -d` prunes the loose objects
    and their folders while the test's next `add` writes into them. Under the session's config,
    a few commits in a fresh repo start no git that could: every process git starts is traced,
    and none is housekeeping."""
    trace = tmp_path / "trace.json"
    monkeypatch.setenv("GIT_TRACE2_EVENT", str(trace))
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    for n in range(3):
        (repo / f"f{n}.txt").write_text(f"{n}\n", encoding="utf-8", newline="\n")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
        subprocess.run(["git", "commit", "-q", "-m", f"change {n}"], cwd=repo, check=True)
    started = _started(trace)
    assert sum("commit" in argv for argv in started) == 3, started
    assert [argv for argv in started if HOUSEKEEPING & set(argv)] == []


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
