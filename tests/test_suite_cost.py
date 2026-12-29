"""674: this repo's suite record, what a full run of the suite costs, by hand.
`tests/suite_tally.py` counts each process the test's own process starts against the code unit that
started it and builds the record; `.sdlc/suite-cost.py` prints the record's JUnit report and its
process rows for the retrospective, refusing one that is missing or stale.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TALLY_PY = ROOT / "tests" / "suite_tally.py"
COST_PY = ROOT / ".sdlc" / "suite-cost.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


tally = _load("suite_tally_test", TALLY_PY)
cost = _load("suite_cost_test", COST_PY)
sdlc = _load("sdlc_suite_cost", ROOT / "scripts" / "sdlc.py")

GIT_ID = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}
NOW = dt.datetime(2026, 12, 29, 12, 0, tzinfo=dt.UTC)
JUNIT = (
    '<?xml version="1.0"?>\n<testsuites><testsuite name="pytest">\n'
    '<testcase classname="tests.test_drafts" name="test_a" file="tests/test_drafts.py"'
    ' time="1.5"/>\n'
    '<testcase classname="tests.test_drafts" name="test_b" file="tests/test_drafts.py"'
    ' time="0.5"/>\n'
    "</testsuite></testsuites>\n"
)


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
        env=os.environ | GIT_ID,
    ).stdout.strip()  # fmt: skip


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("# r\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


class Started(Exception):
    """What the stand-in for the `Popen.__init__` underneath raises, so nothing starts."""


@pytest.fixture
def underneath(monkeypatch):
    """`Popen.__init__` as a recorder that raises `Started`: the wrapper the tally goes around,
    naming the real one `__wrapped__` as conftest's does."""
    seen: list = []
    real = getattr(subprocess.Popen.__init__, "__wrapped__", subprocess.Popen.__init__)

    def init(self, args, *rest, **kwargs):
        seen.append(args)
        raise Started(args)

    init.__wrapped__ = real
    monkeypatch.setattr(subprocess.Popen, "__init__", init)
    monkeypatch.setattr(tally, "_counts", {"units": {}, "stand_ins": {}, "on": False})
    return init, seen


# ---------------------------------------------------------------- the plugin (R14–R16)


def test_off_unless_asked_it_leaves_popen_as_it_found_it(monkeypatch) -> None:
    """R14: imported, loaded and configured with `SUITE_TALLY_DIR` unset, it wraps nothing."""
    monkeypatch.delenv(tally.ENV, raising=False)
    before = subprocess.Popen.__init__
    monkeypatch.setattr(subprocess.Popen, "__init__", before)
    again = _load("suite_tally_again", TALLY_PY)
    again.pytest_configure(None)
    assert subprocess.Popen.__init__ is before


def test_on_it_goes_around_the_wrapper_underneath(underneath, monkeypatch, tmp_path) -> None:
    """R16: configured on, it wraps whatever `Popen.__init__` is then and names it `__wrapped__`;
    a start still reaches that wrapper, raises the same error, and is counted once; a second
    import of conftest wraps nothing; `in_process._Guarded` still starts through it."""
    init, seen = underneath
    monkeypatch.setenv(tally.ENV, str(tmp_path))
    tally.pytest_configure(None)
    assert subprocess.Popen.__init__ is not init
    assert subprocess.Popen.__init__.__wrapped__ is init
    with pytest.raises(Started):
        subprocess.Popen(["git", "--version"])
    assert seen == [["git", "--version"]]
    assert tally._counts["units"] == {"tests/": 1}
    wrapper = subprocess.Popen.__init__
    conftest = _load("conftest_tally_again", ROOT / "tests" / "conftest.py")
    conftest._install("darwin", {})
    assert subprocess.Popen.__init__ is wrapper, "a second conftest wrapped again"
    import in_process

    with pytest.raises(Started):
        in_process._Guarded(["git", "status"])
    assert seen[-1] == ["git", "status"] and tally._counts["units"] == {"tests/": 2}


def test_each_stand_in_is_counted_against_its_tracked_name(underneath, monkeypatch, tmp_path):
    """R15: a start of `gh` or `claude` also counts against the stand-in's tracked name."""
    monkeypatch.setenv(tally.ENV, str(tmp_path))
    tally.pytest_configure(None)
    for argv in (["gh", "issue", "list"], [str(tmp_path / "bin" / "claude"), "-p"], ["git"]):
        with pytest.raises(Started):
            subprocess.Popen(argv)
    assert tally._counts["stand_ins"] == {
        "tests/fake_gh.py": 1, "tests/conftest.py::FAKE_CLAUDE": 1,
    }  # fmt: skip
    assert tally._counts["units"] == {"tests/": 3}


UNITS = """\
import sys

def unit():
    return tally.name_of(sys._getframe(), prefixes)

def outer():
    def inner():
        return tally.name_of(sys._getframe(), prefixes)
    return inner()

def _git():
    return tally.name_of(sys._getframe(), prefixes)

def caller():
    return _git()
"""


def _compiled(root: Path, rel: str) -> dict:
    """`UNITS` compiled as if it were `rel` under `root`."""
    names = {"tally": tally, "prefixes": tally._prefixes(str(root))}
    exec(compile(UNITS, str(root / rel), "exec"), names)
    return names


def test_a_start_is_named_by_the_first_script_frame_that_is_no_helper(tmp_path) -> None:
    """R15: `<path>::<top-level name>` of the first frame under `scripts/` or `plugins/*/scripts/`
    that is no helper; a nested function counts against the one enclosing it; a stack of helpers
    alone names the innermost; test code is `tests/`."""
    core = _compiled(tmp_path, "scripts/demo.py")
    assert core["unit"]() == "scripts/demo.py::unit"
    assert core["outer"]() == "scripts/demo.py::outer"
    assert core["caller"]() == "scripts/demo.py::caller"
    assert core["_git"]() == "scripts/demo.py::_git"
    factory = _compiled(tmp_path, "plugins/factory/scripts/demo.py")
    assert factory["unit"]() == "plugins/factory/scripts/demo.py::unit"
    elsewhere = _compiled(tmp_path, "tests/helpers.py")
    assert elsewhere["unit"]() == "tests/"
    assert tally.name_of(sys._getframe(), tally._prefixes(str(tmp_path))) == "tests/"
    assert "_git" in tally.HELPERS


def test_a_start_from_script_code_is_counted_against_its_unit(underneath, monkeypatch, tmp_path):
    """R15: through the wrapper, a start from a function compiled under `scripts/` counts there."""
    monkeypatch.setenv(tally.ENV, str(tmp_path))
    monkeypatch.setattr(tally, "ROOT", str(tmp_path))
    tally.pytest_configure(None)
    names = {"subprocess": subprocess}
    source = "def run_it():\n    subprocess.Popen(['git', 'status'])\n"
    exec(compile(source, str(tmp_path / "scripts" / "demo.py"), "exec"), names)
    with pytest.raises(Started):
        names["run_it"]()
    assert tally._counts["units"] == {"scripts/demo.py::run_it": 1}


def _pytest_in(tmp_path: Path, test: str, tally_dir: Path) -> subprocess.CompletedProcess:
    """A tiny suite in `tmp_path`, run with the plugin loaded from `tests/`."""
    (tmp_path / "pytest.ini").write_text("[pytest]\n", encoding="utf-8", newline="\n")
    (tmp_path / "test_tiny.py").write_text(test, encoding="utf-8", newline="\n")
    env = {
        **os.environ,
        tally.ENV: str(tally_dir),
        "PYTHONPATH": os.pathsep.join([str(ROOT / "tests"), os.environ.get("PYTHONPATH", "")]),
    }
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "suite_tally", "-p", "no:cacheprovider",
         "-p", "no:randomly", str(tmp_path / "test_tiny.py")],
        cwd=tmp_path, env=env, capture_output=True, encoding="utf-8",
    )  # fmt: skip


TINY = """\
import subprocess, sys

def test_starts_one():
    subprocess.run([sys.executable, "-c", "pass"], check=True)
"""


def test_a_tally_that_cant_be_written_warns_and_changes_no_exit(tmp_path: Path) -> None:
    """R16: each process writes its tally at session end; a write that fails is a warning, and
    the session exits as its tests decide."""
    out = tmp_path / "tallies"
    out.mkdir()
    ran = _pytest_in(tmp_path, TINY, out)
    assert ran.returncode == 0, ran.stdout + ran.stderr
    (written,) = out.iterdir()
    assert json.loads(written.read_text(encoding="utf-8"))["units"] == {"tests/": 1}
    blocked = tmp_path / "not-a-folder"
    blocked.write_text("", encoding="utf-8", newline="\n")
    ran = _pytest_in(tmp_path, TINY, blocked)
    assert ran.returncode == 0, ran.stdout + ran.stderr
    assert "warning: suite_tally" in ran.stderr
    red = _pytest_in(tmp_path, TINY + "\ndef test_red():\n    assert False\n", blocked)
    assert red.returncode == 1


# ---------------------------------------------------------------- the build (R17)


def _suite(tallies: list[dict], code: int = 0, junit: str = JUNIT, seen: list | None = None):
    """A stand-in for `run_suite()`: writes each worker's tally and the report, then exits."""

    def run(clone, tally_dir, junit_path, tmp) -> int:
        if seen is not None:
            seen.append(Path(tmp))
        for n, counts in enumerate(tallies):
            (Path(tally_dir) / f"{n}.json").write_text(json.dumps(counts), encoding="utf-8",
                                                       newline="\n")  # fmt: skip
        Path(junit_path).write_text(junit, encoding="utf-8", newline="\n")
        return code

    return run


WORKERS = [
    {"units": {"scripts/a.py::f": 2, "tests/": 1}, "stand_ins": {"tests/fake_gh.py": 1}},
    {"units": {"scripts/a.py::f": 3}, "stand_ins": {"tests/fake_gh.py": 2}},
]


def test_build_sums_every_worker_and_keeps_the_report(tmp_path: Path) -> None:
    """R17: the tallies sum across workers into the record, with its version, base commit and
    time, and the run's JUnit report is kept beside it in the git common dir."""
    repo = _repo(tmp_path)
    seen: list = []
    assert tally.build(repo, base="main", suite=_suite(WORKERS, seen=seen), at=NOW) == 0
    common = repo / ".git"
    record = json.loads((common / tally.RECORD_FILE).read_text(encoding="utf-8"))
    assert record == {
        "version": tally.VERSION, "commit": _git(repo, "rev-parse", "main"),
        "built": "2026-12-29T12:00:00Z",
        "units": {"scripts/a.py::f": 5, "tests/": 1}, "stand_ins": {"tests/fake_gh.py": 3},
    }  # fmt: skip
    assert (common / tally.JUNIT_FILE).read_text(encoding="utf-8") == JUNIT
    assert not seen[0].exists(), "the temp folder outlived the build"
    assert not list(common.glob("*.tmp"))


def test_a_red_run_or_a_failure_replaces_nothing_and_leaves_no_temp(tmp_path: Path) -> None:
    """R17: a red suite writes nothing and leaves the record that was there; a run that raises
    the same; the temp folder is gone either way."""
    repo = _repo(tmp_path)
    assert tally.build(repo, base="main", suite=_suite(WORKERS), at=NOW) == 0
    common = repo / ".git"
    kept = {f: (common / f).read_bytes() for f in (tally.RECORD_FILE, tally.JUNIT_FILE)}
    seen: list = []
    red = _suite([{"units": {"x": 9}, "stand_ins": {}}], code=1, junit="<x/>", seen=seen)
    assert tally.build(repo, base="main", suite=red, at=NOW) == 1
    assert not seen[-1].exists()

    def broken(clone, tally_dir, junit_path, tmp) -> int:
        seen.append(Path(tmp))
        raise RuntimeError("the runner fell over")

    with pytest.raises(RuntimeError):
        tally.build(repo, base="main", suite=broken, at=NOW)
    assert not seen[-1].exists()
    assert {f: (common / f).read_bytes() for f in kept} == kept


# ---------------------------------------------------------------- the readers (R19–R21)


def _keep(common: Path, built: dt.datetime, units=None, stand_ins=None, junit: str = JUNIT):
    record = {"version": cost.VERSION, "commit": "0" * 40, "built": built.strftime(cost.STAMP),
              "units": units or {"scripts/a.py::f": 5, "tests/": 7},
              "stand_ins": stand_ins or {"tests/fake_gh.py": 3}}  # fmt: skip
    (common / cost.RECORD_FILE).write_text(json.dumps(record), encoding="utf-8", newline="\n")
    (common / cost.JUNIT_FILE).write_text(junit, encoding="utf-8", newline="\n")


def _command(sub: str) -> str:
    return f"{shlex.quote(sys.executable)} {shlex.quote(str(COST_PY))} {sub}"


def test_times_gives_the_kept_report_while_the_record_is_fresh(tmp_path: Path) -> None:
    """R19: through the retrospective's own reader, a fresh record is `ok` with its cases; a stale
    or missing one is `failed`, saying why, never old figures."""
    repo = _repo(tmp_path)
    common = repo / ".git"
    missing = sdlc.retro._times(repo, [_command("times")])
    assert missing["state"] == "failed"
    assert "suite record" in missing["commands"][0]["error"], missing
    now = dt.datetime.now(dt.UTC)
    _keep(common, now - dt.timedelta(hours=1))
    ok = sdlc.retro._times(repo, [_command("times")])
    assert (ok["state"], ok["tests"], ok["seconds"]) == ("ok", 2, 2.0), ok
    _keep(common, now - cost.MAX_AGE - dt.timedelta(minutes=1))
    stale = sdlc.retro._times(repo, [_command("times")])
    assert stale["state"] == "failed" and "older than" in stale["commands"][0]["error"], stale


def test_a_record_that_wont_read_is_refused(tmp_path: Path) -> None:
    """R19: an unreadable record, or one of another version, prints nothing and exits non-zero."""
    common = tmp_path
    (common / cost.RECORD_FILE).write_text("{", encoding="utf-8", newline="\n")
    out: list[str] = []
    assert cost.times(common, NOW, out.append) != 0 and out == []
    _keep(common, NOW)
    record = json.loads((common / cost.RECORD_FILE).read_text(encoding="utf-8"))
    (common / cost.RECORD_FILE).write_text(json.dumps({**record, "version": 99}),
                                           encoding="utf-8", newline="\n")  # fmt: skip
    assert cost.times(common, NOW, out.append) != 0 and out == []


def test_processes_are_indicator_rows_and_refuse_a_stale_record(tmp_path: Path) -> None:
    """R20: the top units by count, then `tests/`, then each stand-in, as rows the retrospective
    reads; a stale record prints nothing and exits non-zero."""
    units = {"scripts/a.py::f": 5, "scripts/b.py::g": 9, "tests/": 7}
    _keep(tmp_path, NOW, units=units, stand_ins={"tests/fake_gh.py": 3})
    out: list[str] = []
    assert cost.processes(tmp_path, NOW, out.append) == 0
    rows, why = sdlc.retro.indicators.host_rows("".join(out))
    assert why is None, why
    assert [(r["name"], r["value"], r["unit"]) for r in rows] == [
        ("scripts/b.py::g", 9, cost.UNIT), ("scripts/a.py::f", 5, cost.UNIT),
        ("tests/", 7, cost.UNIT), ("tests/fake_gh.py", 3, cost.UNIT),
    ]  # fmt: skip
    out.clear()
    assert cost.processes(tmp_path, NOW + cost.MAX_AGE + dt.timedelta(minutes=1), out.append) != 0
    assert out == []


def test_a_stale_record_exits_non_zero_from_the_command_line(tmp_path: Path) -> None:
    """R20: as the retrospective runs it, so its indicator row reads `failed: exited N`."""
    repo = _repo(tmp_path)
    _keep(repo / ".git", dt.datetime.now(dt.UTC) - cost.MAX_AGE - dt.timedelta(hours=1))
    ran = subprocess.run(
        [sys.executable, str(COST_PY), "processes"], cwd=repo, capture_output=True,
        encoding="utf-8",
    )  # fmt: skip
    assert ran.returncode != 0 and ran.stdout == "" and "older than" in ran.stderr


def test_the_widest_process_rows_stay_under_the_evidence_limit(tmp_path: Path) -> None:
    """R20: output cut at the limit would be read as text, not rows; every kept row at its widest
    name and value is still under it."""
    longest = sdlc.retro.indicators.NAME_MAX
    units = {f"scripts/{n:03d}".ljust(longest, "x"): 10**12 for n in range(cost.TOP + 20)}
    units["tests/"] = 10**12
    stand_ins = {"tests/fake_gh.py": 10**12, "tests/conftest.py::FAKE_CLAUDE": 10**12}
    _keep(tmp_path, NOW, units=units, stand_ins=stand_ins)
    out: list[str] = []
    assert cost.processes(tmp_path, NOW, out.append) == 0
    text = "".join(out)
    assert len(text.splitlines()) == cost.TOP + 3
    assert len(text) + 1 < sdlc.retro.EVIDENCE_LIMIT
    assert sdlc.retro.indicators.host_rows(text)[1] is None


def test_the_builder_and_the_reader_agree_on_their_files_and_age() -> None:
    """R21: each keeps its own copy; this pins them together."""
    for name in ("JUNIT_FILE", "RECORD_FILE", "VERSION", "MAX_AGE", "STAMP"):
        assert getattr(tally, name) == getattr(cost, name), name
    assert dt.timedelta(days=2) == cost.MAX_AGE


def test_both_are_held_to_the_windows_rules() -> None:
    """R21: both are in `test_windows.py`'s `SCRIPTS`."""
    windows = _load("windows_for_suite_cost", ROOT / "tests" / "test_windows.py")
    assert TALLY_PY in windows.SCRIPTS and COST_PY in windows.SCRIPTS
