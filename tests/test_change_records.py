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
    """811 R2, 812 R1-R4: the nine tables with the Design's columns; `--schema`'s text is their
    `CREATE`s."""
    conn = _built()
    want = {
        "change": ["name", "host", "sha", "close_sha", "close_at", "tier", "way", "claude",
                   "models", "plugin"],
        "session": ["change", "session", "role", "model", "round", "usd", "ms", "ended"],
        "gate_attempt": ["id", "change", "record", "kind", "n", "attempt", "verdict", "exit",
                         "seconds", "waited", "scope", "remote", "source"],
        "failed_line": ["attempt", "n", "text"],
        "failed_test": ["attempt", "test", "file"],
        "stage": ["change", "stage", "elapsed", "agent", "response", "away", "blocked", "gate",
                  "question", "extra", "stops", "prompts", "words", "tokens_in",
                  "tokens_cache_create", "tokens_cache_read", "tokens_out"],
        "review": ["change", "state", "important", "nit", "preexisting", "fresh", "fresh_wrong",
                   "agents"],
        "finding": ["change", "id", "rank", "pass", "disposition", "by", "title", "class",
                    "evidence", "reason"],
        "fixed_bug": ["change", "bug", "severity", "reported", "paths", "introduced_by",
                      "introducer"],
    }  # fmt: skip
    for table, columns in want.items():
        got = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]
        assert got == columns, (table, got)
    schema = cr.schema()
    assert schema.count("CREATE TABLE") == 9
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
    own: tuple[str, ...] = (),
    fixes: tuple[str, ...] = (),
) -> None:
    """A change's own commit holding its folder's `files`, then its `Close` removing it; with
    `tier` false, its intent records no tier. `own` are trailers on the change's own commit, and
    `fixes` the ids on its intent's `fixes:`."""
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
    text = text if tier else text.replace("tier: 2\n", "", 1)
    if fixes:
        text = text.replace("idea:\n", f"idea:\nfixes: [{', '.join(fixes)}]\n", 1)
    (folder / "intent.md").write_text(text, encoding="utf-8")
    for rel, body in (files or {}).items():
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text(body, encoding="utf-8")
    when = f"{closed}T12:00:00"
    _git(root, "add", "-A")
    mine = ["-m", "\n".join(own)] if own else []
    _git(root, "commit", "-q", "-m", f"ship {name}", *mine, when=when)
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
    history once it changed (812 R8), and prints its path, each table's rows, the names' day and
    the query's rows; a build that fails partway leaves the old file whole and no temporary name
    behind."""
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
    _close(root, "004-draft-order")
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
    """811 R2, 812 R12: `--schema` prints the nine `CREATE TABLE` statements."""
    monkeypatch.setattr("sys.argv", ["sdlc.py", "records", "--schema"])
    assert sdlc.main() == 0
    printed = capsys.readouterr().out
    assert printed == cr.schema() and printed.count("CREATE TABLE") == 9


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


# ---------------------------------------------------------------- 812: the tables any repo fills

STAGE_SQL = (
    "select change, stage, elapsed, agent, response, away, blocked, gate, question, extra, stops, "
    "prompts, words, tokens_in, tokens_cache_create, tokens_cache_read, tokens_out from stage "
    "order by change, stage"
)
BUILD_STAGE = (
    "Sdlc-Stage: build segments=2 elapsed=30 agent=20 response=5 response_median=2 away=3 "
    "blocked=1 gate=1 question=2 extra=1 prompts=4 reply=approve checks=1 checks_failed=0 "
    "edits=code:3 words=12 in=100 cache_create=200 cache_read=300 out=40"
)
SHIP_STAGE = (
    "Sdlc-Stage: ship segments=1 elapsed=7 agent=4 response=1 response_median=1 away=0 blocked=0 "
    "gate=1 question=0 extra=0 prompts=0 reply=approve checks=0 checks_failed=0 edits=- words=3 "
    "in=10 cache_create=0 cache_read=50 out=8"
)
# A line from before `words`, `prompts`, `extra` and the cache tokens, with `permission=` instead.
OLD_STAGE = (
    "Sdlc-Stage: build segments=1 elapsed=30 agent=20 response=5 away=3 blocked=1 gate=1 "
    "question=0 permission=2 reply=approve in=100 out=40"
)
FINDINGS_MD = """\
# Findings

## F1. [important] [correctness] Drafts lose their title

Evidence: scripts/drafts.py:10
Class: lost-write
Disposition: fixed
By: code

## F2. [nit] [context] A stale comment

Evidence: README.md:3
Class: stale-doc
Disposition: wrong
Reason: it is current

## F3. [bogus] [correctness] A section that does not parse

Evidence: scripts/drafts.py:1
Class: other
Disposition: fixed
"""
FINDINGS_LINE = (
    "Sdlc-Findings: important=0 nit=1 preexisting=0 correctness=0 contract=0 cost=0 context=1 "
    "fixed=0 recorded=0 wrong=context:1 intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=1 "
    "passes=0 passes_wrong=0"
)
# A trailer from before `fresh`, `agents` and the dispositions.
OLD_FINDINGS_LINE = (
    "Sdlc-Findings: important=2 nit=1 preexisting=0 correctness=2 contract=0 cost=1 context=0"
)
REVIEW_SQL = (
    "select change, state, important, nit, preexisting, fresh, fresh_wrong, agents from review "
    "order by change"
)
FINDING_SQL = (
    "select change, id, rank, pass, disposition, by, title, class, evidence, reason from finding "
    "order by change, id"
)
FIXED_SQL = (
    "select change, bug, severity, reported, paths, introduced_by, introducer from fixed_bug "
    "order by change, bug"
)


def test_each_stage_line_is_a_row_of_what_the_reader_gives(tmp_path: Path, capsys) -> None:
    """812 R1: each `Sdlc-Stage` line on a hand-built change's `Close` is one `stage` row, its
    values `parse_trailers()`' `stages` unchanged, and `stops` the gate, question and extra."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", BUILD_STAGE, SHIP_STAGE))
    code, out = _records(root, capsys, STAGE_SQL)
    assert code == 0, out
    assert out["rows"] == [
        ["001-reopen-drafts", "build", 30, 20, 5, 3, 1, 1, 2, 1, 4, 4, 12, 100, 200, 300, 40],
        ["001-reopen-drafts", "ship", 7, 4, 1, 0, 0, 1, 0, 0, 1, 0, 3, 10, 0, 50, 8],
    ], out["rows"]
    read = sdlc.metrics.parse_trailers(BUILD_STAGE)["stages"]["build"]
    assert out["rows"][0][2:7] == [read[k] for k in ("elapsed", "agent", "response", "away",
                                                      "blocked")]  # fmt: skip
    assert out["rows"][0][-4:] == [read[k] for k in ("in", "cache_create", "cache_read", "out")]


def test_an_older_stage_line_leaves_what_it_lacks_null(tmp_path: Path, capsys) -> None:
    """812 R1: a line from before `words`, `prompts`, `extra` and the cache tokens gives null for
    each, never 0, and a null `stops`, since one of its three is unknown; `permission=` is never
    read as `prompts`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", trailers=(OLD_STAGE,))
    code, out = _records(root, capsys, STAGE_SQL)
    assert code == 0, out
    assert out["rows"] == [
        ["001-reopen-drafts", "build", 30, 20, 5, 3, 1, 1, 0, None, None, None, None, 100, None,
         None, 40],
    ], out["rows"]  # fmt: skip


def test_one_rule_counts_a_stage_s_stops() -> None:
    """812 R1: `metrics.stops()` is gate + question + extra, None when any is unknown, and the
    total `summarize()` gives is its sum over the stages."""
    assert sdlc.metrics.stops({"gate": 1, "question": 2, "extra": 3}) == 6
    assert sdlc.metrics.stops({"gate": 1, "question": 2}) is None
    assert sdlc.metrics.stops({"gate": 1, "question": True, "extra": 0}) is None


def _reviewed(root: Path) -> None:
    """001 with `findings.md` and the trailer, 002 with an old trailer alone, 003 with neither."""
    _close(root, "001-reopen-drafts", {"findings.md": FINDINGS_MD}, own=(FINDINGS_LINE,))
    _close(root, "002-draft-titles", own=(OLD_FINDINGS_LINE,))
    _close(root, "003-keep-one-draft")


def test_each_change_s_review_is_a_row_in_its_state(tmp_path: Path, capsys) -> None:
    """812 R2: one `review` row a change, `file`, `trailer` or `unknown` as `_review_at()` words
    it, with the trailer's counts; null, never 0, where there is no trailer or it lacks the key."""
    root = _repo(tmp_path)
    _reviewed(root)
    code, out = _records(root, capsys, REVIEW_SQL)
    assert code == 0, out
    assert out["rows"] == [
        ["001-reopen-drafts", "file", 0, 1, 0, 0, 0, 1],
        ["002-draft-titles", "trailer", 2, 1, 0, None, None, None],
        ["003-keep-one-draft", "unknown", None, None, None, None, None, None],
    ], out["rows"]


def test_each_finding_is_a_row_as_the_one_parser_reads_it(tmp_path: Path, capsys, monkeypatch):
    """812 R3: each finding of `findings.md` at the change's own commit is a `finding` row, `by`
    as written (a reviewer's role kept, null for ship's own); a section that doesn't parse gives
    none; and the rows are `_findings_from_text()`'s, so a stand-in for it changes them."""
    root = _repo(tmp_path)
    _reviewed(root)
    code, out = _records(root, capsys, FINDING_SQL)
    assert code == 0, out
    assert out["rows"] == [
        ["001-reopen-drafts", "F1", "important", "correctness", "fixed", "code",
         "Drafts lose their title", "lost-write", "scripts/drafts.py:10", None],
        ["001-reopen-drafts", "F2", "nit", "context", "wrong", None, "A stale comment",
         "stale-doc", "README.md:3", "it is current"],
    ], out["rows"]  # fmt: skip
    stand_in = {"id": "F9", "rank": "nit", "pass": "cost", "title": "stood in", "class": "c",
                "disposition": "minor", "by": "test", "evidence": "e", "reason": "r"}  # fmt: skip
    monkeypatch.setattr(sdlc, "_findings_from_text", lambda text: ([stand_in], []))
    _close(root, "004-draft-order")
    code, out = _records(root, capsys, "select change, id, by, title from finding")
    assert code == 0 and out["rows"] == [["001-reopen-drafts", "F9", "test", "stood in"]], out


def _fake_gh(tmp_path: Path, monkeypatch) -> Path:
    """A `gh` first on PATH that leaves a mark when called, and the mark's path."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    mark = tmp_path / "gh-called"
    gh = bin_dir / "gh"
    gh.write_text(f"#!/bin/sh\ntouch '{mark.as_posix()}'\nexit 1\n", encoding="utf-8")
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    return mark


def test_each_fixed_bug_is_a_row_as_recorded_and_github_is_never_asked(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """812 R4: each bug on the intent's `fixes:` or the `Close` commit's `Sdlc-Fixes:` is one
    `fixed_bug` row, its details as recorded and `unknown` null, one with no line all null, and
    `introducer` the closed change `introduced_by` names, or null; with the register on issues
    and a remote on GitHub, where the retrospective would ask, building it never calls `gh`."""
    mark = _fake_gh(tmp_path, monkeypatch)
    root = _repo(tmp_path)
    _git(root, "remote", "add", "origin", "https://github.com/example/drafts.git")
    _config(root, '[register]\nbackend = "issues"\n\n[archive]\ntarget = "github"\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the register on issues")
    _close(root, "001-reopen-drafts")
    _close(
        root, "002-draft-titles", fixes=("2026-09-01-1", "2026-09-02-1"),
        trailers=(
            "Sdlc-Fixes: 2026-09-01-1 severity=high reported=2026-09-01 "
            "introduced_by=001-reopen-drafts paths=scripts/drafts.py,README.md",
            "Sdlc-Fixes: 2026-09-03-1 severity=unknown reported=unknown introduced_by=999-gone "
            "paths=unknown",
        ),
    )  # fmt: skip
    code, out = _records(root, capsys, FIXED_SQL)
    assert code == 0, out
    assert out["rows"] == [
        ["002-draft-titles", "2026-09-01-1", "high", "2026-09-01", "scripts/drafts.py,README.md",
         "001-reopen-drafts", "001-reopen-drafts"],
        ["002-draft-titles", "2026-09-02-1", None, None, None, None, None],
        ["002-draft-titles", "2026-09-03-1", None, None, None, "999-gone", None],
    ], out["rows"]  # fmt: skip
    assert not mark.exists(), "building the file asked GitHub"


def test_records_answer_in_a_repo_with_no_factory(tmp_path: Path, capsys) -> None:
    """812 R5: a repo with no factory, no remote, no product doc and only changes built by hand
    answers what review found and what got through, and each stage's time, tokens and stops."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", {"findings.md": FINDINGS_MD}, own=(FINDINGS_LINE,),
           trailers=("Sdlc-Mode: manual", BUILD_STAGE, SHIP_STAGE))  # fmt: skip
    _close(
        root, "002-draft-titles", fixes=("2026-09-01-1",),
        trailers=("Sdlc-Mode: manual", SHIP_STAGE,
                  "Sdlc-Fixes: 2026-09-01-1 severity=high reported=2026-09-01 "
                  "introduced_by=001-reopen-drafts paths=scripts/drafts.py"),
    )  # fmt: skip
    assert not (root / ".sdlc" / "factory.toml").exists() and not _git(root, "remote")
    code, out = _records(
        root, capsys,
        "select f.change, f.id, f.rank, f.disposition, b.bug, b.severity from finding f "
        "join fixed_bug b on b.introducer = f.change order by f.id",
    )  # fmt: skip
    assert code == 0, out
    assert out["rows"] == [
        ["001-reopen-drafts", "F1", "important", "fixed", "2026-09-01-1", "high"],
        ["001-reopen-drafts", "F2", "nit", "wrong", "2026-09-01-1", "high"],
    ], out["rows"]
    code, out = _records(
        root, capsys,
        "select stage, count(*), sum(stops), sum(elapsed), sum(tokens_out) from stage "
        "group by stage order by stage",
    )  # fmt: skip
    assert code == 0 and out["rows"] == [["build", 1, 4, 30, 40], ["ship", 2, 2, 14, 16]], out


HOST_MARK = "okapi-marker"
HOST_FINDINGS = f"""\
# Findings

## F1. [important] [correctness] {HOST_MARK} title

Evidence: {HOST_MARK}/drafts.py:10
Class: {HOST_MARK}-class
Disposition: fixed
By: code

## F2. [nit] [context] Another {HOST_MARK}

Evidence: {HOST_MARK}.md:3
Class: stale
Disposition: wrong
Reason: {HOST_MARK} reason
"""


def _marked_host(tmp_path: Path, name: str = "ibex-unique-repo") -> Path:
    """A host whose first change's review and second change's fixed bugs carry `HOST_MARK` in
    every text a row could hold."""
    host = _repo(tmp_path, name)
    _close(host, f"001-{HOST_MARK}-slug", {"findings.md": HOST_FINDINGS}, own=(FINDINGS_LINE,),
           trailers=("Sdlc-Mode: manual", BUILD_STAGE), title=HOST_MARK)  # fmt: skip
    _close(
        host, f"002-{HOST_MARK}-fix", fixes=(f"{HOST_MARK}-bug",),
        trailers=(
            f"Sdlc-Fixes: {HOST_MARK}-bug severity=high reported=2026-09-01 "
            f"introduced_by=001-{HOST_MARK}-slug paths={HOST_MARK}/drafts.py",
            f"Sdlc-Fixes: {HOST_MARK}-two severity={HOST_MARK} reported={HOST_MARK} "
            f"introduced_by={HOST_MARK} paths={HOST_MARK}",
        ),
    )  # fmt: skip
    return host


def _listed(root: Path, *hosts: Path) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "hosts.local").write_text(
        "".join(f"{h.as_posix()}\n" for h in hosts), encoding="utf-8"
    )


def test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone(tmp_path: Path, capsys):
    """812 R6: a listed host's changes get `stage`, `review`, `finding` and `fixed_bug` rows of
    numbers, fixed words, date-shaped days and its own `host-<k>:<n>` labels alone; the marker
    planted in its titles, evidence, classes, reasons, bug ids and paths is in no cell."""
    host = _marked_host(tmp_path)
    root = _own_plugin(tmp_path)
    _listed(root, host)
    code, out = _records(root, capsys, "select change, stage, elapsed, gate, stops, tokens_in "
                         "from stage")  # fmt: skip
    assert code == 0 and out["rows"] == [["host-1:1", "build", 30, 1, 4, 100]], out
    rows = _records(root, capsys, REVIEW_SQL)[1]["rows"]
    assert rows == [["host-1:1", "file", 0, 1, 0, 0, 0, 1],
                    ["host-1:2", "unknown", None, None, None, None, None, None]], rows  # fmt: skip
    rows = _records(root, capsys, FINDING_SQL.replace("order by change, id", "order by rank"))[1]
    assert rows["rows"] == [
        ["host-1:1", None, "important", "correctness", "fixed", "code", None, None, None, None],
        ["host-1:1", None, "nit", "context", "wrong", None, None, None, None, None],
    ], rows
    by_severity = FIXED_SQL.replace("order by change, bug", "order by severity desc")
    rows = _records(root, capsys, by_severity)[1]["rows"]
    assert rows == [["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
                    ["host-1:2", None, None, None, None, None, None]], rows  # fmt: skip
    conn = cr.open_read_only(root / ".git" / sdlc.retro.RECORDS_FILE)
    try:
        for table in cr.TABLES:
            for row in conn.execute(f"select * from {table}"):
                assert not any(HOST_MARK in str(cell) for cell in row), (table, row)
    finally:
        conn.close()
    assert HOST_MARK.encode() not in (root / ".git" / sdlc.retro.RECORDS_FILE).read_bytes()


# ---------------------------------------------------------------- 812: the file is reused


def test_the_file_keeps_the_key_it_was_built_from(tmp_path: Path, capsys) -> None:
    """812 R7: a one-row `built` table holds the SHA-256 `_records_key()` works out; `built` is
    in neither `TABLES`, `--schema` nor the printed `tables`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    code, out = _records(root, capsys, "select key from built")
    assert code == 0 and len(out["rows"]) == 1, out
    key = out["rows"][0][0]
    assert len(key) == 64 and int(key, 16) >= 0
    assert key == sdlc.retro._records_key(root, sdlc.load_config(root)[0], None)
    assert "built" not in cr.TABLES and "built" not in cr.schema()
    assert "built" not in out["tables"]


def _rebuilt(root: Path, capsys, sql: str = "select count(*) from change") -> tuple[bool, list]:
    code, out = _records(root, capsys, sql)
    assert code == 0, out
    return out["rebuilt"], out["rows"]


def test_a_second_query_reuses_the_file(tmp_path: Path, capsys, monkeypatch) -> None:
    """812 R8: with nothing changed, the second query runs on the file as it is, `rebuilt` false,
    and never builds."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _rebuilt(root, capsys) == (True, [[1]])

    def broken(*args, **kwargs):
        raise AssertionError("rebuilt")

    monkeypatch.setattr(cr, "build", broken)
    assert _rebuilt(root, capsys) == (False, [[1]])


def _reuses(root: Path, capsys, sql: str = "select count(*) from change") -> list:
    """The rows after a first query rebuilt and a second reused the file."""
    assert _rebuilt(root, capsys, sql)[0] is True
    again, rows = _rebuilt(root, capsys, sql)
    assert again is False
    return rows


def test_a_commit_on_the_base_branch_rebuilds(tmp_path: Path, capsys) -> None:
    """812 R9: the base branch's commit."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _reuses(root, capsys) == [[1]]
    _close(root, "002-draft-titles")
    assert _rebuilt(root, capsys) == (True, [[2]])


def test_a_commit_on_a_listed_host_rebuilds(tmp_path: Path, capsys) -> None:
    """812 R9: a listed host's base branch's commit."""
    host = _repo(tmp_path, "ibex-unique-repo")
    _close(host, "001-reopen-drafts")
    root = _own_plugin(tmp_path)
    _listed(root, host)
    assert _reuses(root, capsys) == [[1]]
    _close(host, "002-draft-titles")
    assert _rebuilt(root, capsys) == (True, [[2]])


def test_other_kept_test_names_rebuild(tmp_path: Path, capsys) -> None:
    """812 R9: `TEST_CASES` rewritten with another case."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
    other = [{"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py"}]
    sdlc.retro._keep_cases(root, other, date.today())
    sql = "select test from failed_test"
    assert _reuses(root, capsys, sql) == []
    named = [{"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py"}]
    sdlc.retro._keep_cases(root, named, date.today())
    assert _rebuilt(root, capsys, sql) == (True, [["tests.test_drafts::test_a"]])


def test_another_plugin_version_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    """812 R9: `plugin_version()`."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _reuses(root, capsys) == [[1]]
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "0.0.1")
    assert _rebuilt(root, capsys) == (True, [[1]])


def test_a_changed_setting_rebuilds(tmp_path: Path, capsys) -> None:
    """812 R9: a `[retro] guards` entry added to the config."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _reuses(root, capsys) == [[1]]
    _config(root, '[retro]\nguards = ["tests.test_drafts::test_a"]\n')
    assert _rebuilt(root, capsys) == (True, [[1]])


def test_changed_records_code_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    """812 R9: a file edited under `RECORDS_CODE`."""
    code = tmp_path / "scripts"
    (code / "trackers").mkdir(parents=True)
    (code / "records.py").write_text("one = 1\n", encoding="utf-8")
    (code / "trackers" / "a.py").write_text("two = 2\n", encoding="utf-8")
    monkeypatch.setattr(sdlc.retro, "RECORDS_CODE", code)
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    assert _reuses(root, capsys) == [[1]]
    (code / "trackers" / "a.py").write_text("two = 3\n", encoding="utf-8")
    assert _rebuilt(root, capsys) == (True, [[1]])


def test_a_line_added_to_the_host_list_rebuilds(tmp_path: Path, capsys) -> None:
    """812 R9: a line added to `.sdlc/hosts.local`."""
    first = _repo(tmp_path, "ibex-unique-repo")
    _close(first, "001-reopen-drafts")
    second = _repo(tmp_path, "tahr-unique-repo")
    _close(second, "001-reopen-drafts")
    root = _own_plugin(tmp_path)
    _listed(root, first)
    sql = "select name from change order by name"
    assert _reuses(root, capsys, sql) == [["host-1:1"]]
    _listed(root, first, second)
    assert _rebuilt(root, capsys, sql) == (True, [["host-1:1"], ["host-2:1"]])


def _always(root: Path, capsys) -> None:
    """Two queries in a row, each rebuilding, and no key to match."""
    assert _rebuilt(root, capsys)[0] is True
    assert _rebuilt(root, capsys)[0] is True
    assert sdlc.retro._records_key(root, sdlc.load_config(root)[0], None) is None


def test_the_file_811_left_is_rebuilt(tmp_path: Path, capsys) -> None:
    """812 R10: a file with no `built` table."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    path = root / ".git" / sdlc.retro.RECORDS_FILE
    conn = sqlite3.connect(path)
    conn.executescript("".join(f"CREATE TABLE {t} (x);\n" for t in cr.TABLES))
    conn.commit()
    conn.close()
    assert _rebuilt(root, capsys) == (True, [[1]])
    assert _rebuilt(root, capsys) == (False, [[1]])


def test_a_file_that_isn_t_sqlite_is_rebuilt(tmp_path: Path, capsys) -> None:
    """812 R10: a file that isn't SQLite."""
    root = _repo(tmp_path)
    _close(root, "001-reopen-drafts")
    (root / ".git" / sdlc.retro.RECORDS_FILE).write_bytes(b"not a database\n" * 64)
    assert _rebuilt(root, capsys) == (True, [[1]])


def test_a_base_branch_that_doesn_t_resolve_always_rebuilds(tmp_path: Path, capsys) -> None:
    """812 R10: a base branch that doesn't resolve."""
    root = _repo(tmp_path)
    _config(root, '[git]\nbase = "gone"\n')
    assert sdlc.load_config(root)[0]["git"]["base"] == "gone"
    _always(root, capsys)


def test_a_host_that_failed_always_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    """812 R10: a listed host whose state is `failed`."""
    host = _repo(tmp_path, "ibex-unique-repo")
    root = _own_plugin(tmp_path)
    _listed(root, host)
    monkeypatch.setattr(sdlc.retro, "_host_at", lambda path: "failed")
    _always(root, capsys)


def test_unreadable_records_code_always_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    """812 R10: a `RECORDS_CODE` file that can't be read."""
    code = tmp_path / "scripts"
    code.mkdir()
    (code / "records.py").write_text("one = 1\n", encoding="utf-8")
    (code / "gone.py").symlink_to(code / "nowhere.py")
    monkeypatch.setattr(sdlc.retro, "RECORDS_CODE", code)
    root = _repo(tmp_path)
    _always(root, capsys)


def test_the_retrospective_and_the_survey_read_the_same_file(tmp_path: Path, capsys, monkeypatch):
    """812 R11: `_failures()` and `_survey_failures()` read the current file, and give what they
    give built in memory with the file unavailable; a second `retro` run doesn't rebuild."""
    root = _failing_history(tmp_path)
    cfg = sdlc.load_config(root)[0]
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    _, cases = sdlc.retro._kept_cases(root)
    slowest = sdlc.retro._slowest(cases)
    built: list[int] = []
    real = cr.build
    monkeypatch.setattr(cr, "build", lambda *a: built.append(1) or real(*a))

    def surveyed() -> list[dict]:
        files = [{"file": "tests/test_drafts.py"}, {"file": "tests/test_sync.py"}]
        sdlc.retro._survey_failures(root, cfg, files)
        return files

    from_file = (sdlc.retro._failures(root, cfg, cases, slowest), surveyed())
    assert sdlc.retro.cmd_retro(root) == 0
    capsys.readouterr()
    assert built == [], "the file was current"
    assert from_file[0]["rows"] and from_file[1][0]["failures"]["failed"] == 2
    with monkeypatch.context() as m:
        m.setattr(sdlc, "_ledger_dir", lambda home: None)
        in_memory = sdlc.retro._failures(root, cfg, cases, slowest)
    with monkeypatch.context() as m:
        m.setattr(sdlc.retro, "_records_path", lambda home: None)
        assert (in_memory, surveyed()) == from_file
    assert len(built) == 2, "each built in memory"


FIVE_TABLES = (
    "CREATE TABLE change (name TEXT, host TEXT, sha TEXT, close_sha TEXT, close_at TEXT, "
    "tier TEXT, way TEXT, claude TEXT, models TEXT, plugin TEXT);\n"
    "CREATE TABLE session (change TEXT, session TEXT, role TEXT, model TEXT, round INTEGER, "
    "usd REAL, ms INTEGER, ended TEXT);\n"
    "CREATE TABLE gate_attempt (id INTEGER PRIMARY KEY, change TEXT, record TEXT, kind TEXT, "
    "n INTEGER, attempt INTEGER, verdict TEXT, exit TEXT, seconds REAL, waited REAL, "
    "scope TEXT, remote TEXT, source TEXT);\n"
    "CREATE TABLE failed_line (attempt INTEGER, n INTEGER, text TEXT);\n"
    "CREATE TABLE failed_test (attempt INTEGER, test TEXT, file TEXT);\n"
)


def test_811_s_tables_are_kept_byte_for_byte() -> None:
    """812 R12: `--schema` prints 811's five `CREATE`s as they were, then the four new ones."""
    schema = cr.schema()
    assert schema.startswith(FIVE_TABLES), schema
    rest = schema[len(FIVE_TABLES) :].splitlines()
    assert [line.split(" (")[0] for line in rest] == [
        "CREATE TABLE stage", "CREATE TABLE review", "CREATE TABLE finding",
        "CREATE TABLE fixed_bug",
    ]  # fmt: skip
