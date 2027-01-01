"""A repo's change records as a SQLite file (811): the pure module that builds and guards it,
`scripts/change_records.py`, and what `sdlc.py records`, `retro` and `survey` read from it.

Each scratch repo is built the way close leaves one, as in `test_retro.py`: a change's own commit
holding its folder, then a `Close NNN-slug` commit removing it. Test data uses neutral names.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sqlite3
import subprocess
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location(
        "sdlc_change_records", ROOT / "scripts" / "sdlc.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()
cr = sdlc.retro.change_records
records = sdlc.run_records


def _gate(*attempts: tuple) -> str:
    """A gate record as `factory.py gate` writes it: each attempt `(verdict, seconds, tail)`."""
    parts = []
    for i, (verdict, seconds, tail) in enumerate(attempts, 1):
        body = "".join(f"    {line}\n" for line in tail)
        parts.append(
            f"## Attempt {i}\n\nVerdict: {verdict}\nCommand: true\nBuild: abc123\nExit: "
            f"{0 if verdict == 'PASS' else 1}\nSeconds: {seconds}\nWaited: 0.5\nTree: unchanged\n\n"
            f"Last 40 lines of its output:\n\n{body}"
        )
    return f"GATE: {attempts[-1][0]}\n\n" + "\n".join(parts)


COSTS = (
    '{"session": "s1", "role": "builder", "model": "opus", "round": 1, "cost_usd": 1.5, '
    '"duration_ms": 1000, "ended": "2026-10-02T10:00:00Z"}\n'
    '{"session": "s2", "role": "code", "model": "sonnet", "round": 1}\n'
    '{"session": "s2", "role": "code", "model": "sonnet", "round": 1, "cost_usd": 0.25, '
    '"duration_ms": 50, "ended": "2026-10-02T11:00:00Z"}\n'
    "not json\n"
)


def _records_of(files: dict[str, dict[str, str]]):
    """`retro._records_at()`'s pair over `{change: {rel: text}}`, with no git."""

    def records_of(rec: dict):
        mine = files.get(rec["name"], {})

        def show(rel: str):
            return mine.get(rel)

        def listing(rel: str) -> str:
            return "\n".join(p for p in sorted(mine) if p.startswith(f"{rel}/"))

        return show, listing

    return records_of


def _change(name: str, close_at: str = "2026-10-02T12:00:00+00:00", **kw) -> dict:
    row = {
        "name": name, "host": None, "sha": "a" * 7, "close_sha": "b" * 7, "close_at": close_at,
        "tier": "2", "way": "factory", "claude": "2.1.0", "models": "opus,sonnet",
        "plugin": "1.0.0",
    }  # fmt: skip
    return row | kw | {"rec": {"name": name}}


FAILED_TAIL = (
    "FAILED tests/test_drafts.py::test_a - assert 1 == 2",
    "FAILED tests/test_drafts.py::test_y[a] - nope",
    "tests/test_drafts.py::test_a again",
    "E   in test_ab of test_drafts",
)
CASES = [
    {"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py", "seconds": 1.0,
     "skipped": False},
    {"test": "tests.test_drafts::test_ab", "file": "tests/test_drafts.py", "seconds": 2.0,
     "skipped": False},
    {"test": "tests.test_drafts::test_y[a]", "file": "tests/test_drafts.py", "seconds": 0.5,
     "skipped": False},
    {"test": "tests.test_drafts::test_y[b]", "file": "tests/test_drafts.py", "seconds": 0.5,
     "skipped": False},
    {"test": "tests.test_sync::test_a", "file": None, "seconds": 0.1, "skipped": True},
]  # fmt: skip


def _fixture() -> tuple[list[dict], dict]:
    changes = [_change("001-reopen-drafts"), _change("002-draft-titles", way="manual")]
    files = {
        "001-reopen-drafts": {
            "decision.md": "DECISION: READY\n",
            "build/round-1.gate.md": _gate(("FAIL", 10.0, FAILED_TAIL), ("PASS", 20.0, ("ok",))),
            "build/land-1.gate.md": _gate(("PASS", 30.0, ())),
            "build/round-1.md": "a builder's report\n",
            "runs/costs.jsonl": COSTS,
        },
        "002-draft-titles": {"build/gate.md": _gate(("PASS", 5.0, ()))},
    }
    return changes, files


def _built(cases=CASES, hosts=()) -> sqlite3.Connection:
    changes, files = _fixture()
    conn = sqlite3.connect(":memory:")
    cr.build(conn, changes, _records_of(files), cases, list(hosts), records)
    return conn


def _rows(conn, sql: str) -> list[tuple]:
    return conn.execute(sql).fetchall()


# ---------------------------------------------------------------- the tables (R2, R3)


def test_the_file_holds_each_table_and_column() -> None:
    """811 R2: the five tables with the Design's columns; `--schema`'s text is their `CREATE`s."""
    conn = _built()
    want = {
        "change": ["name", "host", "sha", "close_sha", "close_at", "tier", "way", "claude",
                   "models", "plugin"],
        "session": ["change", "session", "role", "model", "round", "usd", "ms", "ended"],
        "gate_attempt": ["id", "change", "record", "kind", "n", "attempt", "verdict", "exit",
                         "seconds", "waited", "scope", "remote", "source"],
        "failed_line": ["attempt", "n", "text"],
        "failed_test": ["attempt", "test", "file"],
    }  # fmt: skip
    for table, columns in want.items():
        got = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]
        assert got == columns, (table, got)
    schema = cr.schema()
    assert schema.count("CREATE TABLE") == 5
    for table in want:
        assert f"CREATE TABLE {table} (" in schema, table


def test_each_row_is_what_the_readers_give() -> None:
    """811 R2, R3: a change's row is what it was handed; its gate attempts are
    `read_gate_attempts()`'s, each file's kind `gate_kind()`'s, or `hand` for `HAND_GATE`; its
    sessions each one's last line as `parse_costs()` keeps its total; a builder's report, no gate
    record, gives none."""
    conn = _built()
    _, files = _fixture()
    assert _rows(conn, "select name, way, models from change order by name") == [
        ("001-reopen-drafts", "factory", "opus,sonnet"),
        ("002-draft-titles", "manual", "opus,sonnet"),
    ]
    got = _rows(
        conn,
        "select change, record, kind, n, attempt, verdict, exit, seconds, waited, scope, remote, "
        "source from gate_attempt order by id",
    )
    want = []
    for name, rel in (("001-reopen-drafts", "build/land-1.gate.md"),
                      ("001-reopen-drafts", "build/round-1.gate.md"),
                      ("002-draft-titles", "build/gate.md")):  # fmt: skip
        file = rel.split("/")[1]
        kind = "hand" if rel == records.HAND_GATE.as_posix() else records.gate_kind(file)
        n = None if kind == "hand" else 1
        for i, a in enumerate(records.read_gate_attempts(files[name][rel]), 1):
            want.append((name, rel, kind, n, i, a["verdict"], a["exit"], a["seconds"],
                         a["waited"], a["scope"], a["remote"], a["source"]))  # fmt: skip
    assert got == want
    parsed = records.parse_costs(COSTS.encode())
    last = records.session_lasts(parsed["rows"])
    sessions = _rows(
        conn, "select change, session, role, model, round, usd, ms, ended from session"
    )
    assert sessions == [
        (
            "001-reopen-drafts",
            s,
            r["role"],
            r["model"],
            r["round"],
            r.get("cost_usd"),
            r.get("duration_ms"),
            r.get("ended"),
        )
        for s, r in last.items()
    ]
    assert [s[5] for s in sessions] == [1.5, 0.25]
    lines = _rows(conn, "select n, text from failed_line order by n")
    assert lines == list(enumerate(FAILED_TAIL, 1)), "a failed attempt's kept lines, alone"


# ---------------------------------------------------------------- the failed tests (R6)


@pytest.mark.portable
def test_a_failed_attempt_names_the_cases_on_its_lines() -> None:
    """811 R6: a case is named where its name and file stem are whole words on one kept line:
    `test_a` never inside `test_ab`, a parametrised case its own, a case on two lines one row, and
    the classname's last part standing in for a case with no file."""
    conn = _built()
    got = _rows(conn, "select test, file from failed_test order by test")
    assert got == [
        ("tests.test_drafts::test_a", "tests/test_drafts.py"),
        ("tests.test_drafts::test_ab", "tests/test_drafts.py"),
        ("tests.test_drafts::test_y[a]", "tests/test_drafts.py"),
    ], got
    found = cr.match(CASES, ["test_a in test_sync failed"])
    assert [c["test"] for c in found] == ["tests.test_sync::test_a"]
    assert cr.match(CASES, ["test_drafts.py::test_abc failed"]) == []
    assert cr.match(CASES, ["test_a failed, no file named"]) == []
    assert cr.match(CASES, ["test_drafts::test_y failed"]) == [], "test_y is not test_y[a]"
    plain = {"test": "tests.test_drafts::test_z", "file": "tests/test_drafts.py"}
    assert cr.match([plain], ["test_drafts.py::test_z[1] failed"]) == [], "test_z[1] is its own"
    assert cr.match([plain], ["test_drafts_old.py::test_z failed"]) == [], "another file's stem"
    assert cr.match([plain], ["test_drafts.py::test_z failed"]) == [plain]


def test_no_names_leave_the_failed_tests_empty() -> None:
    """811 R7: with no kept cases the build still holds every other row, and no failed test."""
    conn = _built(cases=None)
    assert _rows(conn, "select count(*) from failed_test") == [(0,)]
    assert _rows(conn, "select count(*) from failed_line") == [(len(FAILED_TAIL),)]


# ---------------------------------------------------------------- the query (R4, R5)


def _file(tmp_path: Path) -> Path:
    path = tmp_path / "records.sqlite"
    conn = sqlite3.connect(path)
    changes, files = _fixture()
    cr.build(conn, changes, _records_of(files), CASES, [], records)
    conn.commit()
    conn.close()
    return path


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


REFUSED = [
    "insert into change (name) values ('x')",
    "update change set name = 'x'",
    "delete from change",
    "create table t (a)",
    "drop table change",
    "attach 'x' as y",
    "pragma user_version = 3",
    "select load_extension('x')",
    "select 1; select 2",
]


@pytest.mark.portable
@pytest.mark.parametrize("sql", REFUSED)
def test_a_query_that_would_write_or_reach_out_is_refused(tmp_path: Path, monkeypatch, sql) -> None:
    """811 R4: the file is opened read-only under an authorizer allowing reads, selects and
    functions but `load_extension`: each write, attach, writing pragma, extension and second
    statement is a refusal with its reason, the file's bytes unchanged, and no `x` is made."""
    path = _file(tmp_path)
    monkeypatch.chdir(tmp_path)
    before = _digest(path)
    conn = cr.open_read_only(path)
    out = cr.run(conn, sql, cr.ROWS_SHOWN)
    conn.close()
    assert out.get("error"), out
    assert _digest(path) == before
    assert not (tmp_path / "x").exists(), "ATTACH made a file"


@pytest.mark.portable
def test_a_select_and_a_function_read(tmp_path: Path) -> None:
    """811 R4: a select, with a function, reads."""
    conn = cr.open_read_only(_file(tmp_path))
    out = cr.run(conn, "select upper(name), count(*) from change group by name", 10)
    assert out == {
        "columns": ["upper(name)", "count(*)"],
        "rows": [["001-REOPEN-DRAFTS", 1], ["002-DRAFT-TITLES", 1]], "more": 0,
    }  # fmt: skip


@pytest.mark.portable
def test_a_long_answer_shows_the_first_rows_and_counts_the_rest(tmp_path: Path) -> None:
    """811 R5: at most `ROWS_SHOWN` rows, 200, and `more` the number left out."""
    assert cr.ROWS_SHOWN == 200
    conn = cr.open_read_only(_file(tmp_path))
    joined = "select a.id from gate_attempt a, gate_attempt b, gate_attempt c, gate_attempt d"
    assert conn.execute(f"select count(*) from ({joined})").fetchone()[0] > 201
    out = cr.run(conn, f"{joined} limit 201", cr.ROWS_SHOWN)
    total = 201
    assert len(out["rows"]) == 200 and out["more"] == total - 200, (len(out["rows"]), out["more"])


# ---------------------------------------------------------------- scratch repos

INTENT = """\
---
id: {id}
slug: {slug}
tier: 2
impact: patch
stage: shipped
created: 2026-10-01
updated: 2026-10-01
idea:
---

# {id} — {title}

## Problem

Drafts reopen as empty.

## Outcome

One draft.
"""


def _git(root: Path, *args: str, when: str | None = None) -> str:
    env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, name: str = "repo") -> Path:
    root = tmp_path / name
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _close(
    root: Path,
    name: str,
    files: dict[str, str] | None = None,
    closed: str = "2026-10-02",
    trailers: tuple[str, ...] = (),
    title: str | None = None,
    tier: bool = True,
) -> None:
    """A change's own commit holding its folder's `files`, then its `Close` removing it; with
    `tier` false, its intent records no tier."""
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
    text = text if tier else text.replace("tier: 2\n", "", 1)
    (folder / "intent.md").write_text(text, encoding="utf-8")
    for rel, body in (files or {}).items():
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text(body, encoding="utf-8")
    when = f"{closed}T12:00:00"
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"ship {name}", when=when)
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    said = ["-m", "\n".join(trailers)] if trailers else []
    _git(root, "commit", "-q", "-m", f"Close {name}", *said, when=when)


def _config(root: Path, text: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


def _junit(path: Path, cases: list[tuple[str, str, float]]) -> Path:
    """A JUnit XML report: each case `(classname, name, seconds)`, its file from the classname."""
    rows = [
        f'<testcase classname="{c}" name="{n}" file="{c.replace(".", "/")}.py" time="{s}"/>'
        for c, n, s in cases
    ]
    path.write_text(
        '<?xml version="1.0"?>\n<testsuites><testsuite name="t">\n'
        + "\n".join(rows)
        + "\n</testsuite></testsuites>\n",
        encoding="utf-8",
    )
    return path


def _records(root: Path, capsys, sql: str) -> tuple[int, dict]:
    code = sdlc.retro.cmd_records(root, sql)
    return code, json.loads(capsys.readouterr().out)


def _cases_path(root: Path) -> Path:
    return root / ".git" / sdlc.retro.TEST_CASES


def _red(*tail: str) -> dict[str, str]:
    return {"decision.md": "DECISION: READY\n", "build/round-1.gate.md": _gate(
        ("FAIL", 10.0, tail), ("PASS", 20.0, ("ok",)))}  # fmt: skip


# ---------------------------------------------------------------- records (R1, R4, R5)


def test_records_rebuilds_its_file_in_the_git_common_dir(tmp_path: Path, capsys, monkeypatch):
    """811 R1, R5: `records` writes `sdlc-records.sqlite` in the git common dir alone, rebuilt from
    history on each run, and prints its path, each table's rows, the names' day and the query's
    rows; a build that fails partway leaves the old file whole and no temporary name behind."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a"))
    _close(root, "002-draft-titles")
    code, out = _records(root, capsys, "select name from change order by name")
    assert code == 0, out
    path = root / ".git" / sdlc.retro.RECORDS_FILE
    assert out["path"] == path.as_posix() and path.is_file()
    assert out["rows"] == [["001-reopen-drafts"], ["002-draft-titles"]] and out["more"] == 0
    assert out["tables"]["change"] == 2 and out["tables"]["gate_attempt"] == 2
    assert out["names"] is None and out["columns"] == ["name"]
    assert _git(root, "status", "--porcelain") == "", "nothing in the checkout"
    _close(root, "003-keep-one-draft")
    assert _records(root, capsys, "select count(*) from change")[1]["rows"] == [[3]]
    before = _digest(path)

    def broken(*args, **kwargs):
        raise sqlite3.OperationalError("disk I/O error")

    monkeypatch.setattr(cr, "build", broken)
    code, out = _records(root, capsys, "select 1")
    assert code == 1 and "disk I/O error" in out["refusals"][0], out
    assert _digest(path) == before, "the old file stays whole"
    assert [p.name for p in (root / ".git").glob("sdlc-records*")] == [path.name]


def test_a_change_with_no_tier_has_a_null_tier(tmp_path: Path, capsys) -> None:
    """811 R2 (D4): a change whose intent records no tier has a null `tier`, as
    `closed_changes()` gives it, never the text `None`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", tier=False)
    _close(root, "002-draft-titles")
    code, out = _records(root, capsys, "select name, tier from change order by name")
    assert code == 0, out
    assert out["rows"] == [["001-reopen-drafts", None], ["002-draft-titles", "2"]], out["rows"]


def test_records_refuses_a_query_that_writes(tmp_path: Path, capsys) -> None:
    """811 R4: through the command, a write is exit 1 with SQLite's reason, and the file still
    holds its rows."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    code, out = _records(root, capsys, "delete from change")
    assert code == 1 and "not authorized" in out["refusals"][0], out
    conn = cr.open_read_only(root / ".git" / sdlc.retro.RECORDS_FILE)
    assert conn.execute("select count(*) from change").fetchone() == (1,)
    conn.close()
    assert sdlc.retro.cmd_records(root, None) == 1
    capsys.readouterr()


def test_records_schema_prints_each_create(capsys, monkeypatch) -> None:
    """811 R2: `--schema` prints the five `CREATE TABLE` statements."""
    monkeypatch.setattr("sys.argv", ["sdlc.py", "records", "--schema"])
    assert sdlc.main() == 0
    printed = capsys.readouterr().out
    assert printed == cr.schema() and printed.count("CREATE TABLE") == 5


# ---------------------------------------------------------------- the kept names (R7, R9)


def test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them(tmp_path: Path, capsys):
    """811 R7: `retro`'s JSON run keeps each case's id, file, seconds and skipped with the day in
    `TEST_CASES`, in the git common dir, and prints none of them; a failed reading leaves the
    file as it was; with none kept, `records` still builds, names nothing and fills no
    `failed_test`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
    junit = _junit(tmp_path / "junit.xml", [("tests.test_drafts", "test_a", 2.0)])
    _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n')
    assert sdlc.retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)
    assert "cases" not in printed["tests"]
    kept = json.loads(_cases_path(root).read_text(encoding="utf-8"))
    assert kept == {
        "version": 1, "day": date.today().isoformat(),
        "cases": [{"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py",
                   "seconds": 2.0, "skipped": False}],
    }  # fmt: skip
    raw = _cases_path(root).read_bytes()
    code, out = _records(root, capsys, "select test, file from failed_test")
    assert out["names"] == date.today().isoformat()
    assert out["rows"] == [["tests.test_drafts::test_a", "tests/test_drafts.py"]]
    for failing in ('test_times = ["exit 3"]', "test_times = []"):
        _config(root, f"[retro]\n{failing}\n")
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        assert _cases_path(root).read_bytes() == raw, failing
    _cases_path(root).unlink()
    code, out = _records(root, capsys, "select count(*) from failed_test")
    assert code == 0 and out["names"] is None and out["rows"] == [[0]]
    assert out["tables"]["failed_line"] == 1


def test_a_guard_names_a_case_by_its_id_or_the_start_of_it(tmp_path: Path) -> None:
    """811 R9: `retro.guards` defaults to `[]`, is a list key `config` resolves, and names a case
    when it is the id, or its start with `::` or `[` right after."""
    assert sdlc.CONFIG_KEYS["retro"]["guards"] == [] and "guards" in sdlc.LIST_KEYS
    root = _repo(tmp_path)
    assert sdlc.load_config(root)[0]["retro"]["guards"] == []
    _config(root, '[retro]\nguards = ["tests.test_x::test_y"]\n')
    assert sdlc.load_config(root)[0]["retro"]["guards"] == ["tests.test_x::test_y"]
    _config(root, '[retro]\nguards = "tests.test_x"\n')
    cfg, warnings, _ = sdlc.load_config(root)
    assert cfg["retro"]["guards"] == [] and any(
        "retro.guards must be a list of test ids" in w for w in warnings
    )
    guards = sdlc.retro._guards
    for entry, test, named in (
        ("tests.test_x::test_y", "tests.test_x::test_y", True),
        ("tests.test_x::test_y", "tests.test_x::test_y[a]", True),
        ("tests.test_x", "tests.test_x::test_z", True),
        ("tests.test_x::test_y", "tests.test_x::test_yz", False),
        ("tests.test_x", "tests.test_xy::test_a", False),
        ("tests.test_x::test_y[a]", "tests.test_x::test_y", False),
    ):
        assert guards(entry, test) is named, (entry, test)


# ---------------------------------------------------------------- the failures (R10, R11, R15)


def _failing_history(tmp_path: Path) -> Path:
    """Two failed attempts: 001's names `test_a`, 002's later one `test_a` and `test_b`, on a
    change whose `Close` records what it ran on; `test_c` never fails."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"),
           closed="2026-10-02")  # fmt: skip
    _close(
        root,
        "002-draft-titles",
        _red("FAILED tests/test_drafts.py::test_a", "FAILED tests/test_drafts.py::test_b"),
        closed="2026-10-05",
        trailers=("Sdlc-Mode: factory", "Sdlc-Runtime: claude=2.1.0 models=opus plugin=1.2.0"),
    )
    _close(root, "003-keep-one-draft", {"build/gate.md": _gate(("PASS", 3.0, ()))},
           closed="2026-10-06")  # fmt: skip
    junit = _junit(tmp_path / "junit.xml", [
        ("tests.test_drafts", "test_a", 9.0), ("tests.test_drafts", "test_b", 5.0),
        ("tests.test_drafts", "test_c", 1.0),
    ])  # fmt: skip
    _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n'
                  'guards = ["tests.test_drafts::test_b", "tests.test_gone"]\n')  # fmt: skip
    return root


def _failures(root: Path) -> dict:
    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["tests"][
        "failures"
    ]


def test_each_slow_test_and_guard_shows_the_gates_it_failed_in(tmp_path: Path) -> None:
    """811 R10: a row for each of `slowest` and each guard, with its file, whether a guard names
    it, the recorded attempts naming it and the last, its change, day and what it ran on; a guard
    no case matches is `unmatched`; the coverage, the note and the state."""
    out = _failures(_failing_history(tmp_path))
    assert out["state"] == "ok" and out["note"] == sdlc.retro.FAILURES_NOTE
    assert out["coverage"] == {"attempts": 5, "failed": 2, "named": 2}
    last = {"change": "002-draft-titles", "closed": "2026-10-05", "claude": ["2.1.0"],
            "models": ["opus"]}  # fmt: skip
    first = {"change": "001-reopen-drafts", "closed": "2026-10-02", "claude": [], "models": []}
    assert out["rows"] == [
        {"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py", "guard": False,
         "failed": 2, "last": last},
        {"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py", "guard": True,
         "failed": 1, "last": last},
        {"test": "tests.test_drafts::test_c", "file": "tests/test_drafts.py", "guard": False,
         "failed": 0, "last": None},
        {"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py", "guard": True,
         "failed": 1, "last": last},
        {"test": "tests.test_gone", "file": None, "guard": True, "failed": None, "last": None,
         "state": "unmatched"},
    ], out["rows"]  # fmt: skip
    assert first != last


WORDS = ("quiet", "useless", "unused", "remove")


def test_the_figures_never_list_the_tests_that_never_failed(tmp_path: Path) -> None:
    """811 R11: no more rows than `slowest` and the guards, and neither the new constants nor the
    rendered table call a test quiet, useless, unused or to remove."""
    root = _failing_history(tmp_path)
    counted = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["tests"]
    guards = sdlc.load_config(root)[0]["retro"]["guards"]
    assert len(counted["failures"]["rows"]) <= len(counted["times"]["slowest"]) + len(guards)
    said = [getattr(sdlc.retro, n) for n in dir(sdlc.retro) if n.startswith("FAILURES_")]
    said += [sdlc.retro.SURVEY_FAILURES_LINE, sdlc.retro._failures_text(counted["failures"])]
    for text in said:
        text = " ".join(text) if isinstance(text, tuple) else text
        for word in WORDS:
            assert word not in text.lower(), (word, text)


def test_a_change_before_the_runtime_line_gives_its_role_models() -> None:
    """811 R15: `_ran_on()` reads `Sdlc-Runtime`, and for a change closed before it, the models
    its `Sdlc-Role` lines name."""
    ran = sdlc.retro._ran_on
    roles = {"metrics": {"roles": {"builder": {"model": "opus"}, "code": {"model": "sonnet,opus"}}}}
    assert ran(roles) == {"claude": set(), "models": {"opus", "sonnet"}, "plugin": set()}
    both = {"metrics": {"runtime": {"claude": "2.1.0", "models": "haiku", "plugin": "1.0.0"},
                        "roles": {"builder": {"model": "opus"}}}}  # fmt: skip
    assert ran(both) == {"claude": {"2.1.0"}, "models": {"haiku"}, "plugin": {"1.0.0"}}
    assert ran({"metrics": None}) == {"claude": set(), "models": set(), "plugin": set()}


# ---------------------------------------------------------------- the report (R12)


def _process() -> dict:
    since = {"sha": "x", "date": "2026-10-01"}
    return sdlc.retro.process_views([], [], [], [{}, {}], {}, since, date(2026, 10, 24))


def _part(text: str) -> str:
    return text.split("## Tests", 1)[1].split("\n## ", 1)[0]


def test_the_report_renders_the_failures_in_each_state(tmp_path: Path, capsys) -> None:
    """811 R12: after the times, the failures under `FAILURES_HEAD` then the note, rebuilt from the
    cases kept for the report's day; one "Nothing recorded" sentence with no `retro.test_times`,
    no cases kept that day, or no gate attempt."""
    template = "## Tests\n\n{{tests}}\n"
    day = date.today()
    root = _repo(tmp_path)
    cfg = sdlc.load_config(root)[0]
    view = sdlc.retro._report_failures(root, cfg, day)
    unset = _part(sdlc.retro.render_report(template, {"process": _process()}, failures=view))
    assert sdlc.retro.FAILURES_UNSET in unset and "|" not in unset
    junit = _junit(tmp_path / "junit.xml", [("tests.test_drafts", "test_a", 2.0)])
    _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n')
    cfg = sdlc.load_config(root)[0]
    unkept = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
    assert unkept == sdlc.retro.FAILURES_UNKEPT.format(day=day.isoformat())
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    none = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
    assert none == sdlc.retro.FAILURES_NO_GATES
    _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
    text = _part(sdlc.retro.retro_report(root, cfg, day))
    head = "| " + " | ".join(sdlc.retro.FAILURES_HEAD) + " |"
    times = "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |"
    assert text.index(times) < text.index(head) < text.index(sdlc.retro.FAILURES_NOTE), text
    assert "| tests.test_drafts::test_a |  | 1 | 2026-10-02, 001-reopen-drafts | — | — |" in text
    assert sdlc.retro.FAILURES_HEAD != sdlc.retro.TESTS_HEAD
    for state in (unset, unkept, none):
        assert state.strip().startswith(("No test times", "Nothing recorded")), state
    assert not sdlc.retro._failures_text(sdlc.retro._report_failures(
        root, cfg, date(2026, 1, 1))).startswith("|")  # fmt: skip


def test_the_times_read_back_the_same_beside_the_failures(tmp_path: Path) -> None:
    """811 R12: `_last_rows()` reads the times table of a report holding the failures table as it
    reads one without it."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    reading = {
        "version": 1, "day": "2026-10-24", "state": "ok", "tests": 3, "seconds": 15.0,
        "files": [{"file": "tests/test_drafts.py", "cases": 3, "seconds": 15.0, "share": 1.0}],
        "failed": [],
    }  # fmt: skip
    (tmp_path / "h").mkdir()
    view = _failures(_failing_history(tmp_path / "h"))
    process = _process()
    found = []
    for failures in (None, view):
        text = sdlc.retro.render_report(
            template, {"process": process}, tests=reading, failures=failures
        )
        root = _repo(tmp_path, f"r{len(found)}")
        rel = sdlc.retro.report_rel(date(2026, 10, 24))
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Retrospective 2026-10-24")
        found.append(sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-24"})["tests"])
    assert found[0] == found[1] and found[0][("Cases",)] == 3, found


# ---------------------------------------------------------------- the survey (R13)


def _survey_report(root: Path, day: str, files: tuple[tuple[str, float, float], ...]) -> None:
    head = "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |"
    lines = [f"# Retrospective {day}", "", head, "|---|---|---|---|", "| Cases | 100 | — | — |",
             "| Seconds | 200 | — | — |"]  # fmt: skip
    for name, seconds, share in files:
        lines += [
            f"| Seconds: {name} | {seconds} | — | — |",
            f"| Share: {name} | {share} | — | — |",
        ]
    path = root / ".sdlc" / "retros" / f"{day}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Retrospective {day}")


def test_the_survey_shows_each_test_file_s_recorded_failures(tmp_path: Path, capsys) -> None:
    """811 R13: each listed file gains `failures`, over its kept cases' failed attempts counted once
    each, and the preview says it, or `nothing recorded`, with one line on what the figures are;
    the preview stays under 40 lines and the survey writes nothing."""
    root = _failing_history(tmp_path)
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    (root / "tests").mkdir()
    (root / "tests" / "test_drafts.py").write_text("# drafts\n", encoding="utf-8")
    (root / "tests" / "test_sync.py").write_text("# sync\n", encoding="utf-8")
    _survey_report(root, "2026-10-20", (("tests/test_drafts.py", 15.0, 0.75),
                                        ("tests/test_sync.py", 5.0, 0.25)))  # fmt: skip
    before = (_git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD"))
    common = sorted(p.name for p in (root / ".git").iterdir())
    out = sdlc.retro.survey(root, sdlc.load_config(root)[0], today=date(2026, 10, 24))
    drafts, sync = out["tests"]
    assert drafts["failures"] == {"failed": 2, "last": {
        "change": "002-draft-titles", "closed": "2026-10-05", "claude": ["2.1.0"],
        "models": ["opus"]}}  # fmt: skip
    assert sync["failures"] is None
    preview = out["preview"]
    assert (
        "tests/test_drafts.py" in preview
        and "failed in 2 recorded gates, last 2026-10-05" in preview
    )
    assert "tests/test_sync.py: 5 s, 25.0% of the suite; nothing recorded" in preview, preview
    assert sdlc.retro.SURVEY_FAILURES_LINE in preview
    assert len(preview.splitlines()) <= 40
    assert (_git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")) == before
    assert sorted(p.name for p in (root / ".git").iterdir()) == common, "nothing written"


# ---------------------------------------------------------------- a bare repo (R14)


def test_a_repo_with_nothing_recorded_answers_plainly(tmp_path: Path, capsys) -> None:
    """811 R14: no factory record, no `retro.test_times`, no guard and no kept case: `records`,
    `retro` and `survey` exit 0 with "nothing recorded" where a figure would be."""
    root = _repo(tmp_path)
    code, out = _records(root, capsys, "select count(*) from failed_test")
    assert code == 0 and out["rows"] == [[0]] and out["names"] is None
    assert sdlc.retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["tests"]["failures"]["state"] == "unset"
    assert printed["tests"]["failures"]["rows"] == []
    text = _part(sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date.today()))
    assert sdlc.retro.FAILURES_UNSET in text
    assert sdlc.retro.cmd_survey(root) == 0
    assert "Traceback" not in capsys.readouterr().out


# ---------------------------------------------------------------- other repos (R8)


SECRET = (
    "zanzibar-unique-title", "quokka-unique-slug", "wombat/unique/path.py", "test_narwhal",
    "walrus-unique-model",
)  # fmt: skip


def _own_plugin(tmp_path: Path) -> Path:
    root = _repo(tmp_path)
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text("# the script\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin")
    assert sdlc._own_repo(root)
    return root


def _host(tmp_path: Path) -> Path:
    host = _repo(tmp_path, "tern-unique-repo")
    title, slug, path, test, model = SECRET
    runtime = f"Sdlc-Runtime: claude=2.1.0 models=opus,claude-sonnet-4-5,{model} plugin=1.2.0"
    _close(host, f"001-{slug}", {
        "decision.md": "DECISION: READY\n",
        "build/round-1.gate.md": _gate(("FAIL", 7.0, (f"FAILED {path}::{test} - {title}",)),
                                       ("PASS", 8.0, ())),
    }, title=title, trailers=("Sdlc-Mode: factory", runtime))  # fmt: skip
    return host


def test_another_repo_s_rows_hold_numbers_and_fixed_words_alone(tmp_path: Path, capsys) -> None:
    """811 R8: in the plugin's own repo with a host list, each host change is a `change` row
    labelled `host-<k>` and `host-<k>:<n>`, with its gate attempts, and no session, line or test
    row; no title, slug, path, test name, commit id or model name of another shape of the host is
    anywhere in the file's bytes, and its close date, versions and well-shaped models are in its
    row. Outside the plugin's own repo, the same list adds no row."""
    host = _host(tmp_path)
    root = _own_plugin(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
    code, out = _records(root, capsys, "select name, host, tier, way, sha, close_sha, claude, "
                         "models, plugin from change")  # fmt: skip
    assert code == 0, out
    assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None, "2.1.0",
                            "claude-sonnet-4-5,opus", "1.2.0"]], out["rows"]  # fmt: skip
    closed = _records(root, capsys, "select close_at from change")[1]["rows"][0][0]
    assert closed == _git(host, "log", "-1", "--format=%cI"), closed
    code, out = _records(root, capsys, "select change, kind, n, attempt, verdict, exit, seconds, "
                         "scope, record from gate_attempt order by id")  # fmt: skip
    assert out["rows"] == [["host-1:1", "round", 1, 1, "FAIL", "1", 7.0, "full", None],
                           ["host-1:1", "round", 1, 2, "PASS", "0", 8.0, "full", None]]  # fmt: skip
    assert (out["tables"]["failed_line"], out["tables"]["failed_test"]) == (0, 0)
    assert out["tables"]["session"] == 0
    raw = (root / ".git" / sdlc.retro.RECORDS_FILE).read_bytes()
    commits = [_git(host, "rev-parse", r) for r in ("HEAD", "HEAD^")]
    for secret in (*SECRET, host.name, host.as_posix(), *commits, *(c[:7] for c in commits)):
        assert secret.encode() not in raw, secret
    plain = _repo(tmp_path, "plain")
    (plain / ".sdlc").mkdir()
    (plain / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
    code, out = _records(plain, capsys, "select count(*) from change")
    assert code == 0 and out["rows"] == [[0]]
