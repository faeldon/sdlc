"""A repo's saved questions (813): each `.sql` file the plugin ships in `questions/` or a repo
commits in `.sdlc/questions/`, run by `sdlc.py retro` on an own-rows copy of the change records
under the question guard, and shown in the report's `## Questions`.

The scratch repos and the records' fixtures are `test_change_records.py`'s, reached through its
module so a stand-in reaches the one `sdlc` both load.
"""

from __future__ import annotations

import json
import sqlite3
import time
from datetime import date
from pathlib import Path

import pytest
import test_change_records as tcr

ROOT = tcr.ROOT
sdlc = tcr.sdlc
cr = tcr.cr
retro = sdlc.retro


def _built_with_hosts() -> sqlite3.Connection:
    """`tcr._built()`, with another repo's change beside this repo's two, and its rows in every
    table a host fills."""
    host = {
        "change": {"name": "host-1:1", "host": "host-1", "close_at": "2026-10-03"},
        "attempts": [{"record": "build/gate.md", "kind": "hand", "attempt": 1, "verdict": "FAIL"}],
        "stages": {"build": {"elapsed": 5, "gate": 1, "question": 0, "extra": 0, "stops": 1}},
        "review": {"state": "file", "counts": {"important": 1},
                   "findings": [{"id": "F1", "disposition": "minor"}]},
        "fixed": [{"bug": "b1", "severity": "high", "introducer": "host-1:1"}],
    }  # fmt: skip
    conn = tcr._built(hosts=[host])
    conn.execute("INSERT INTO failed_line (attempt, n, text) VALUES (?, 1, 'a host line')",
                 [conn.execute("SELECT max(id) FROM gate_attempt").fetchone()[0]])  # fmt: skip
    cr.write_key(conn, "k")
    return conn


def _answer(conn, sql: str, **params) -> dict:
    copy = cr.questions_reading(conn)
    try:
        return cr.run(copy, sql, 20, {"window": "[]", "since": None, "today": "x", **params}, 5)
    finally:
        copy.close()


# ---------------------------------------------------------------- the guard (R4)


@pytest.mark.portable
def test_a_question_cannot_read_failed_output_lines() -> None:
    """R4: the question guard refuses every read of `failed_line`, a count of it included, with
    SQLite's reason; the other tables read."""
    conn = tcr._built()
    for sql in ("select text from failed_line", "select count(*) from failed_line",
                "select 1 from change where exists (select 1 from failed_line)"):  # fmt: skip
        out = _answer(conn, sql)
        refused = out.get("error") or ""
        assert "prohibited" in refused or "not authorized" in refused, out
    tested = conn.execute("select count(*) from failed_test").fetchone()[0]
    assert tested and _answer(conn, "select count(*) from failed_test")["rows"] == [[tested]]


@pytest.mark.portable
def test_a_question_that_writes_is_refused_in_its_place() -> None:
    """R4: on the copy, each write, attach, pragma and extension is refused, and the copy still
    holds its rows."""
    conn = tcr._built()
    copy = cr.questions_reading(conn)
    for sql in tcr.REFUSED[:-1]:
        assert "error" in cr.run(copy, sql, 20, {}, 5), sql
    assert copy.execute("select count(*) from change").fetchone() == (2,)
    copy.close()


@pytest.mark.portable
def test_a_question_of_two_statements_is_refused() -> None:
    """R4: a second statement is refused, with why."""
    out = _answer(tcr._built(), "select 1; select 2")
    assert "one statement" in out["error"], out


@pytest.mark.portable
def test_records_still_reads_failed_lines(tmp_path: Path) -> None:
    """R4: `sdlc.py records`' guard is today's: `failed_line` reads, and no parameter is bound."""
    conn = cr.open_read_only(tcr._file(tmp_path))
    out = cr.run(conn, "select count(*) from failed_line", cr.ROWS_SHOWN)
    assert out == {"columns": ["count(*)"], "rows": [[4]], "more": 0}, out
    assert "error" in cr.run(conn, "select :today", cr.ROWS_SHOWN)
    conn.close()


@pytest.mark.portable
def test_json_each_passes_the_question_guard() -> None:
    """R8: `json_each(:window)` reads under the guard, and picks the window's changes by name."""
    out = _answer(
        tcr._built(),
        "select name from change where name in (select value from json_each(:window))",
        window=json.dumps(["002-draft-titles", "009-gone"]),
    )
    assert out == {"columns": ["name"], "rows": [["002-draft-titles"]], "more": 0}, out


# ---------------------------------------------------------------- the time limit (R5)

FOREVER = "with recursive r(x) as (select 1 union all select x + 1 from r) select count(*) from r"


@pytest.mark.portable
def test_a_question_past_its_time_is_stopped_and_the_next_runs() -> None:
    """R5: a statement past its time limit is `timed_out`, stopped near the limit; the handler is
    cleared, so the next statement on the same connection runs to its end, however long."""
    copy = cr.questions_reading(tcr._built())
    started = time.monotonic()
    out = cr.run(copy, FOREVER, 20, {}, 0.3)
    took = time.monotonic() - started
    assert out.get("timed_out") is True and out["error"], out
    assert took < 5, took
    slow = "with recursive r(x) as (select 1 union all select x + 1 from r where x < 300000) "
    out = cr.run(copy, f"{slow} select count(*) as n from r", 20, {}, None)
    assert out == {"columns": ["n"], "rows": [[300000]], "more": 0}, out
    copy.close()


@pytest.mark.portable
def test_counting_the_rest_is_inside_the_time_limit() -> None:
    """R5: rows past the ones kept are counted under the same limit."""
    copy = cr.questions_reading(tcr._built())
    rows = "with recursive r(x) as (select 1 union all select x + 1 from r) select x from r"
    out = cr.run(copy, rows, 20, {}, 0.3)
    assert out.get("timed_out") is True, out
    copy.close()


# ---------------------------------------------------------------- this repo's rows alone (R7)


@pytest.mark.portable
def test_the_copy_holds_this_repo_s_rows_alone() -> None:
    """R7: `questions_reading()` removes every other repo's row, table by table, and the `built`
    table; this repo's rows stay, and the reading it was copied from is unchanged."""
    conn = _built_with_hosts()
    before = cr.counts(conn)
    assert before["change"] == 3 and before["stage"] == 1 and before["failed_line"] == 5
    copy = cr.questions_reading(conn)
    copy.set_authorizer(None)
    after = cr.counts(copy)
    one_less = {t: before[t] - 1 for t in ("change", "gate_attempt", "failed_line")}
    none = {t: 0 for t in ("stage", "review", "finding", "fixed_bug")}
    assert after == {**before, **one_less, **none}, after
    tables = {r[0] for r in copy.execute("select name from sqlite_master where type = 'table'")}
    assert tables == set(cr.TABLES), tables
    assert cr.counts(conn) == before and cr.read_key(conn) == "k"
    copy.close()


@pytest.mark.portable
def test_every_records_table_is_keyed_by_change_or_attempt() -> None:
    """R7: every table but `change` has a `change` or an `attempt` column, so `own_only()` can
    tell another repo's rows; a table with neither is emptied, never left whole."""
    for table, columns in cr.TABLES.items():
        names = {c.split()[0] for c in columns}
        assert table == "change" or {"change", "attempt"} & names, table
    conn = sqlite3.connect(":memory:")
    conn.executescript(cr.schema() + "CREATE TABLE loose (x TEXT); INSERT INTO loose VALUES (1);")
    conn.execute("INSERT INTO change (name, host) VALUES ('a', NULL)")
    cr.own_only(conn)
    assert conn.execute("select count(*) from loose").fetchone() == (0,)
    assert conn.execute("select count(*) from change").fetchone() == (1,)


# ---------------------------------------------------------------- scratch repos

DAY = date(2026, 10, 24)


def _plugin(tmp_path: Path, monkeypatch, files: dict[str, str] | None = None) -> Path:
    """The plugin's `questions/` as `files`, `{stem: text}`, none by default."""
    where = tmp_path / "plugin-questions"
    where.mkdir(exist_ok=True)
    for stem, text in (files or {}).items():
        (where / f"{stem}.sql").write_text(text, encoding="utf-8")
    monkeypatch.setattr(retro, "QUESTIONS_DIR", where)
    return where


def _saved(root: Path, files: dict[str, str | bytes], commit: bool = True) -> None:
    """The repo's `.sdlc/questions/` files, committed on the base branch unless `commit` is off."""
    where = root / ".sdlc" / "questions"
    where.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        path = where / (name if "." in name else f"{name}.sql")
        if isinstance(text, bytes):
            path.write_bytes(text)
        else:
            path.write_text(text, encoding="utf-8")
    if commit:
        tcr._git(root, "add", "-A")
        tcr._git(root, "commit", "-q", "-m", "questions")


def _asked(root: Path) -> list[dict]:
    return retro.retro(root, sdlc.load_config(root)[0], DAY)["questions"]


def _by_name(entries: list[dict]) -> dict[str, dict]:
    return {e["name"]: e for e in entries}


# ---------------------------------------------------------------- the files (R1)


def test_a_repo_question_replaces_the_plugins_of_its_name(tmp_path: Path, monkeypatch) -> None:
    """R1: a repo file of a plugin file's name replaces it, the plugin's other files still run."""
    _plugin(tmp_path, monkeypatch, {"alpha": "-- the plugin's alpha\nselect 'plugin'\n",
                                    "beta": "-- the plugin's beta\nselect 'beta'\n"})  # fmt: skip
    root = tcr._repo(tmp_path)
    _saved(root, {"alpha": "-- the repo's alpha\nselect 'repo' as said\n"})
    got = _by_name(_asked(root))
    assert got["alpha"]["source"] == "repo" and got["alpha"]["asks"] == "the repo's alpha"
    assert got["alpha"]["columns"] == ["said"] and got["alpha"]["rows"] == [["repo"]]
    assert got["beta"]["source"] == "plugin" and got["beta"]["rows"] == [["beta"]]


def test_a_question_with_no_statement_is_off(tmp_path: Path, monkeypatch) -> None:
    """R1, R2: a repo file of comments and blank lines alone turns its name off, the plugin's
    included; an off entry holds its name, source and state alone."""
    _plugin(tmp_path, monkeypatch, {"beta": "-- the plugin's beta\nselect 1\n"})
    root = tcr._repo(tmp_path)
    _saved(root, {"beta": "-- turned off here\n\n  -- nothing to ask\n", "gamma": ""})
    assert _asked(root) == [
        {"name": "beta", "source": "repo", "state": "off"},
        {"name": "gamma", "source": "repo", "state": "off"},
    ]


def test_a_question_only_the_checkout_holds_is_never_read(tmp_path: Path, monkeypatch) -> None:
    """R1: the repo's questions are read at the base branch's commit: an uncommitted file is not
    read, and an uncommitted edit leaves the committed text in force."""
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    _saved(root, {"alpha": "-- committed\nselect 'committed'\n"})
    _saved(root, {"alpha": "-- edited\nselect 'edited'\n", "delta": "-- new\nselect 2\n"},
           commit=False)  # fmt: skip
    got = _asked(root)
    assert [e["name"] for e in got] == ["alpha"], got
    assert got[0]["asks"] == "committed" and got[0]["rows"] == [["committed"]]


# ---------------------------------------------------------------- the JSON (R2)


def test_retro_answers_each_saved_question(tmp_path: Path, monkeypatch, capsys) -> None:
    """R2: `retro`'s JSON holds `questions` in name order, each with its fields; with no base
    branch the repo's aren't read, the problems say so, and the plugin's still run, answered on
    an in-memory reading (the rest of `retro()` needs a base branch)."""
    _plugin(tmp_path, monkeypatch, {"zeta": "-- the last\nselect 1 as one\n"})
    root = tcr._repo(tmp_path)
    tcr._close(root, "001-reopen-drafts")
    _saved(root, {"alpha": "-- how many changes closed\nselect count(*) as closed from change\n"})
    assert retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["questions"] == [
        {"name": "alpha", "asks": "how many changes closed", "source": "repo", "state": "ok",
         "columns": ["closed"], "rows": [[1]], "more": 0, "why": None},
        {"name": "zeta", "asks": "the last", "source": "plugin", "state": "ok",
         "columns": ["one"], "rows": [[1]], "more": 0, "why": None},
    ], printed["questions"]  # fmt: skip
    bare = tcr._repo(tmp_path, "bare")
    tcr._git(bare, "branch", "-m", "main", "work")
    _saved(bare, {"alpha": "-- never read\nselect 2\n"})
    cfg = sdlc.load_config(bare)[0]
    assert cfg["git"]["base"] is None
    asked, problems = retro._saved_questions(bare, cfg)
    assert problems == [retro.QUESTIONS_UNREAD] and "base branch" in problems[0]
    got = retro._questions(tcr._built(), asked, [], None, DAY)
    assert [(e["name"], e["state"], e["rows"]) for e in got] == [("zeta", "ok", [[1]])], got


# ---------------------------------------------------------------- what fails (R6)


def test_a_broken_question_says_why_and_the_retrospective_carries_on(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    """R6: a file that isn't UTF-8, a first line that isn't `-- <text>`, a name of another shape,
    a query SQLite refuses and a parameter the run doesn't bind are each their own `failed`
    entry with why, the rest answer, and `retro` and `retro-commit` exit 0."""
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    _saved(root, {
        "bytes": b"-- not utf-8\nselect '\xff'\n", "no-line": "select 1\n",
        "Bad_Name": "-- a name of another shape\nselect 1\n",
        "refused": "-- a table nobody has\nselect * from nowhere\n",
        "unbound": "-- a parameter nobody binds\nselect :nope\n",
        "good": "-- the one that answers\nselect 1 as one\n",
    })  # fmt: skip
    got = _by_name(_asked(root))
    assert got["good"]["state"] == "ok" and got["good"]["rows"] == [[1]]
    why = {name: e["why"] for name, e in got.items() if e["state"] == "failed"}
    assert set(why) == {"bytes", "no-line", "Bad_Name", "refused", "unbound"}, got
    assert "UTF-8" in why["bytes"] and "first line" in why["no-line"]
    assert "[a-z0-9][a-z0-9-]*" in why["Bad_Name"] and "nowhere" in why["refused"]
    assert "nope" in why["unbound"]
    for e in got.values():
        assert e["state"] == "ok" or (e["rows"] is None and e["more"] is None), e
    assert retro.cmd_retro(root) == 0
    capsys.readouterr()
    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nGoals.\n", encoding="utf-8")
    assert retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
    report = (root / ".sdlc" / "retros" / f"{DAY.isoformat()}.md").read_text(encoding="utf-8")
    assert "**refused**: a table nobody has" in report and "nowhere" in report


# ---------------------------------------------------------------- the window (R8)


def test_a_question_reads_the_window_by_its_names(tmp_path: Path, monkeypatch) -> None:
    """R8: `:window` is the names of the changes `retro` counts, `:since` the last retrospective's
    day and `:today` the run's: a change closed before the last retrospective is left out, though
    its close time is after that retrospective's day."""
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    tcr._close(root, "001-reopen-drafts", closed="2026-10-10")
    tcr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-05")
    tcr._close(root, "002-draft-titles", closed="2026-10-12")
    _saved(root, {
        "window": "-- the window\n"
                  "select name from change where name in (select value from json_each(:window))\n",
        "dates": "-- by date\nselect name from change where close_at >= :since order by name\n",
        "days": "-- the days\nselect :since as since, :today as today\n",
    })  # fmt: skip
    out = retro.retro(root, sdlc.load_config(root)[0], DAY)
    assert [c["name"] for c in out["changes"]] == ["002-draft-titles"]
    got = _by_name(out["questions"])
    assert got["window"]["rows"] == [["002-draft-titles"]], got["window"]
    assert got["dates"]["rows"] == [["001-reopen-drafts"], ["002-draft-titles"]]
    assert got["days"]["rows"] == [["2026-10-05", DAY.isoformat()]]


# ---------------------------------------------------------------- one reading (R9)


def test_one_run_reads_the_records_once(tmp_path: Path, monkeypatch, capsys) -> None:
    """R9: `retro()` and `retro_report()` each open the records once when the failure figures and
    a question both need them, and not at all when neither does."""
    _plugin(tmp_path, monkeypatch)
    root = tcr._failing_history(tmp_path)
    cfg = sdlc.load_config(root)[0]
    opened: list[int] = []
    real = retro._records_current
    monkeypatch.setattr(retro, "_records_current",
                        lambda *a, **k: opened.append(1) or real(*a, **k))  # fmt: skip
    _saved(root, {"alpha": "-- how many\nselect count(*) from change\n"})
    assert retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["tests"]["failures"]["state"] == "ok" and printed["questions"][0]["rows"]
    assert opened == [1]
    opened.clear()
    report = retro.retro_report(root, cfg, date.today())
    assert "**alpha**: how many" in report and sdlc.retro.FAILURES_NOTE in report
    assert opened == [1]
    opened.clear()
    tcr._config(root, "")
    _saved(root, {"alpha": "-- off\n"})
    cfg = sdlc.load_config(root)[0]
    assert retro.retro(root, cfg, DAY)["questions"] == [
        {"name": "alpha", "source": "repo", "state": "off"}
    ]
    retro.retro_report(root, cfg, DAY)
    assert opened == []


# ---------------------------------------------------------------- twenty rows (R10)


def test_a_question_keeps_twenty_rows_and_counts_the_rest(tmp_path: Path, monkeypatch) -> None:
    """R10: at most `QUESTION_ROWS`, 20, rows are kept, in the JSON and the report, and the rest
    counted in `more`."""
    assert retro.QUESTION_ROWS == 20
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    _saved(root, {"many": "-- 25 rows\nwith recursive r(x) as (select 1 union all "
                          "select x + 1 from r where x < 25) select x from r\n"})  # fmt: skip
    got = _asked(root)[0]
    assert got["rows"] == [[x] for x in range(1, 21)] and got["more"] == 5, got
    report = retro.retro_report(root, sdlc.load_config(root)[0], DAY)
    assert "| 20 |" in report and "| 21 |" not in report
    assert "…and 5 more rows." in report


# ---------------------------------------------------------------- read-back tables (R11)


READ_BACK = ("INDICATOR_HEAD", "SCORECARD_HEAD", "TESTS_HEAD", "FAILURES_HEAD", "EXPERIENCE_HEAD")


@pytest.mark.parametrize("head", READ_BACK)
def test_a_question_shaped_as_a_read_back_table_is_refused(
    tmp_path: Path, monkeypatch, head: str
) -> None:
    """R11: a question whose columns are a header the next retrospective reads back is `failed`,
    and its rows are never in the report under that header."""
    names = getattr(retro, head, None) or getattr(sdlc.retro.indicators, head)
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    columns = ", ".join(f'1 as "{n}"' for n in names)
    _saved(root, {"posing": f"-- a table it isn't\nselect {columns}\n"})
    got = _asked(root)[0]
    assert got["state"] == "failed" and "reads back" in got["why"], got
    report = retro.retro_report(root, sdlc.load_config(root)[0], DAY)
    section = report.split("## Questions", 1)[1].split("\n## ", 1)[0]
    assert "| " + " | ".join(names) + " |" not in section, section


# ---------------------------------------------------------------- this repo's rows alone (R7)


def _pooled(tmp_path: Path) -> Path:
    """The plugin's own repo, two changes of its own closed, and a listed host's rows in every
    table a host fills, with a question counting each table."""
    host = tcr._marked_host(tmp_path)
    root = tcr._own_plugin(tmp_path)
    tcr._close(
        root,
        "001-reopen-drafts",
        {"findings.md": tcr.FINDINGS_MD},
        own=(tcr.FINDINGS_LINE,),
        trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE),
    )
    tcr._close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual", tcr.SHIP_STAGE))
    tcr._listed(root, host)
    counts = ", ".join(f"(select count(*) from {t}) as {t}" for t in cr.TABLES
                       if t != "failed_line")  # fmt: skip
    _saved(root, {"tables": f"-- each table's rows\nselect {counts}\n"})
    return root


def test_a_question_never_counts_another_repos_rows(tmp_path: Path, monkeypatch) -> None:
    """R7: in the plugin's own repo with a host list, the records file holds the host's rows, and a
    question counts this repo's alone."""
    _plugin(tmp_path, monkeypatch)
    root = _pooled(tmp_path)
    got = _asked(root)[0]
    counted = dict(zip(got["columns"], got["rows"][0], strict=True))
    conn = cr.open_read_only(root / ".git" / retro.RECORDS_FILE)
    hosts = conn.execute("select count(*) from change where host is not null").fetchone()[0]
    held = {t: conn.execute(f"select count(*) from {t}").fetchone()[0] for t in counted}
    conn.close()
    assert hosts == 2, "the file holds the host's changes"
    assert counted["change"] == 2 and counted["stage"] == 2 and counted["finding"] == 2
    assert counted["fixed_bug"] == 0 and counted["review"] == 2, counted
    assert all(held[t] >= counted[t] for t in counted) and held != counted, (held, counted)


def test_a_questions_answer_is_the_same_on_every_reading(tmp_path: Path, monkeypatch) -> None:
    """R7: the same answer from a file rebuilt, from that file reused, and from a build in memory,
    which holds no host's rows."""
    _plugin(tmp_path, monkeypatch)
    root = _pooled(tmp_path)
    built: list[int] = []
    real = cr.build
    monkeypatch.setattr(cr, "build", lambda *a: built.append(1) or real(*a))
    rebuilt = _asked(root)
    assert built == [1]
    reused = _asked(root)
    assert built == [1], "the file was current"
    with monkeypatch.context() as m:
        m.setattr(retro, "_records_path", lambda home: None)
        in_memory = _asked(root)
    assert built == [1, 1]
    assert rebuilt == reused == in_memory and rebuilt[0]["state"] == "ok", rebuilt


# ---------------------------------------------------------------- the nit (R17)


def test_a_records_rebuild_never_lists_the_plugins(tmp_path: Path, monkeypatch) -> None:
    """R17: a rebuild in the plugin's own repo with a host list reads the list without discovery,
    so `sdlc.plugin_installs` is never called."""
    root = _pooled(tmp_path)

    def listed(*a, **k):
        raise AssertionError("a rebuild listed the plugins")

    monkeypatch.setattr(sdlc, "plugin_installs", listed)
    path = root / ".git" / retro.RECORDS_FILE
    retro._records_write(root, sdlc.load_config(root)[0], None, path, "k")
    conn = cr.open_read_only(path)
    assert conn.execute("select count(*) from change where host is not null").fetchone() == (2,)
    conn.close()


# ---------------------------------------------------------------- the report (R3)


def _section(report: str) -> str:
    return report.split("## Questions\n", 1)[1].split("\n## ", 1)[0].strip()


def test_the_report_shows_each_questions_answer(tmp_path: Path, monkeypatch) -> None:
    """R3: `## Questions` sits right after `## Indicators`, each question that isn't off as
    `**<name>**: <asks>` then its table, its cells on one line, cut, null as `—` and a blob as its
    length in bytes, or one line on why it has no answer; with none on, one sentence."""
    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    assert "## Indicators\n\n{{indicators}}\n\n## Questions\n\n{{questions}}\n" in template
    note = template.split("\n## ", 1)[0]
    assert "saved questions" in note and ".sdlc/questions/" in note, note
    _plugin(tmp_path, monkeypatch)
    root = tcr._repo(tmp_path)
    long = "x" * 250
    _saved(root, {
        "cells": f"-- each kind of cell\nselect 'a|b' as \"pipe|d\", 'two\nlines' as lines, "
                 f"null as empty, x'00ff10' as blob, 1.0 as whole, '{long}' as long\n",
        "refused": "-- refused\nselect * from nowhere\n",
        "quiet": "-- nothing\n",
    })  # fmt: skip
    section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
    assert section.startswith("**cells**: each kind of cell\n\n| pipe\\|d | lines | empty |")
    assert f"| a\\|b | two lines | — | 3 bytes | 1 | {'x' * 200} |" in section, section
    refused = "No answer: SQLite refused it: no such table: nowhere."
    assert f"**refused**: refused\n\n{refused}" in section
    assert "quiet" not in section
    _saved(root, {"cells": "", "refused": ""})
    section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
    assert section == retro.QUESTIONS_NONE


def test_a_report_template_without_questions_renders_as_before() -> None:
    """R3: a host's template with no `{{questions}}` renders exactly as it did: the answers are
    nowhere in it, and `TEMPLATE_READS` asks nothing new of it."""
    assert "{{questions}}" not in str(sdlc.TEMPLATE_READS["retro.md"])
    template = "# Retrospective report\n\n## Window\n\n{{window}}\n\n## Tests\n\n{{tests}}\n"
    figures = {"process": tcr._process()}
    asked = [{"name": "alpha", "asks": "a", "source": "repo", "state": "ok", "columns": ["n"],
              "rows": [[7]], "more": 0, "why": None}]  # fmt: skip
    before = retro.render_report(template, figures)
    assert retro.render_report(template, figures, questions=asked) == before
    assert "alpha" not in before and "{{" not in before


def test_the_report_and_retro_give_one_answer_a_day(tmp_path: Path, monkeypatch, capsys) -> None:
    """R3, R9: for one day and one history, the report's answers are the JSON run's: a question
    on the failure figures' table reads the same cases either way."""
    _plugin(tmp_path, monkeypatch)
    root = tcr._failing_history(tmp_path)
    _saved(root, {
        "closed": "-- each change closed\nselect name, close_at from change order by name\n",
        "named": "-- the tests the gates named\nselect test, count(*) as n from failed_test "
                 "group by test order by test\n",
    })  # fmt: skip
    assert retro.cmd_retro(root) == 0
    printed = json.loads(capsys.readouterr().out)["questions"]
    assert printed[1]["rows"], printed
    section = _section(retro.retro_report(root, sdlc.load_config(root)[0], date.today()))
    for q in printed:
        assert f"**{q['name']}**: {q['asks']}" in section
        for row in q["rows"]:
            assert "| " + " | ".join(map(retro._question_cell, row)) + " |" in section, row


# ---------------------------------------------------------------- the shipped questions (R12)

SHIPPED = ("bugs-past-review", "stops-by-stage")


def _shipped(root: Path) -> dict[str, dict]:
    got = _by_name(_asked(root))
    assert set(got) == set(SHIPPED), got
    return got


def _fixes(*bugs: tuple[str, str, str | None]) -> dict:
    """`_close()`'s `fixes` and `trailers` for bugs `(id, severity, introduced_by)`."""
    lines = tuple(
        f"Sdlc-Fixes: {bug} severity={severity} reported=2026-09-01 "
        f"introduced_by={by or 'unknown'} paths=scripts/drafts.py"
        for bug, severity, by in bugs
    )
    return {"fixes": tuple(b[0] for b in bugs), "trailers": ("Sdlc-Mode: manual", *lines)}


def test_every_shipped_question_is_well_formed() -> None:
    """R12: the plugin ships these two, each a name of the shape, a `-- ` line and one statement
    that reads only the tables any close fills, never `session`, and reads the window."""
    files = sorted(p.stem for p in retro.QUESTIONS_DIR.glob("*.sql"))
    assert retro.QUESTIONS_DIR == ROOT / "questions" and tuple(files) == SHIPPED, files
    for name in SHIPPED:
        text = (retro.QUESTIONS_DIR / f"{name}.sql").read_text(encoding="utf-8")
        q = retro._parse_question(name, "plugin", text)
        assert q.get("asks") and q.get("sql"), q
        assert sqlite3.complete_statement(q["sql"] + ";"), name
        assert retro._questions(tcr._built(), [q], [], None, DAY)[0]["state"] == "ok", name
        assert "session" not in q["sql"] and "json_each(:window)" in q["sql"], name


def test_each_shipped_question_answers_in_a_repo_with_no_factory(tmp_path: Path) -> None:
    """R12: on changes built by hand alone, each shipped question is `ok` with a row."""
    root = tcr._repo(tmp_path)
    tcr._close(
        root,
        "001-reopen-drafts",
        {"findings.md": tcr.FINDINGS_MD},
        own=(tcr.FINDINGS_LINE,),
        trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE),
    )
    tcr._close(root, "002-draft-titles", **_fixes(("2026-09-01-1", "high", "001-reopen-drafts")))
    assert not (root / ".sdlc" / "factory.toml").exists()
    for name, q in _shipped(root).items():
        assert q["state"] == "ok" and q["rows"], (name, q)


def test_a_first_retrospective_answers_every_shipped_question(tmp_path: Path) -> None:
    """R12: on an empty history, each shipped question is `ok` with no rows."""
    root = tcr._repo(tmp_path)
    for name, q in _shipped(root).items():
        assert q["state"] == "ok" and q["rows"] == [] and q["more"] == 0, (name, q)


def test_stops_by_stage_leaves_a_null_out_of_its_sums(tmp_path: Path) -> None:
    """R12: per stage, in the order the `Close` commits first record them, the changes measured
    and the sums of the stops, response and away minutes; a null is left out of a sum, and a sum
    of nulls alone is null, never 0."""
    root = tcr._repo(tmp_path)
    tcr._close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE,
                                                     tcr.SHIP_STAGE))  # fmt: skip
    tcr._close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual", tcr.OLD_STAGE))
    tcr._close(
        root,
        "003-keep-one-draft",
        trailers=("Sdlc-Mode: manual", "Sdlc-Stage: intent segments=1 elapsed=3"),
    )
    q = _shipped(root)["stops-by-stage"]
    assert q["columns"] == ["stage", "measured", "stops", "response_minutes", "away_minutes"]
    assert q["rows"] == [
        ["build", 2, 4, 10, 6],
        ["ship", 1, 1, 1, 0],
        ["intent", 1, None, None, None],
    ], q["rows"]


FIXED_ONLY = tcr.FINDINGS_MD.replace("Disposition: wrong", "Disposition: fixed")
LEFT_MINOR = tcr.FINDINGS_MD.replace("Disposition: wrong", "Disposition: minor")


def test_bugs_past_review_counts_each_step_apart(tmp_path: Path) -> None:
    """R12: per severity, over the bugs the window's changes fixed: `fixed`, `traced` to a closed
    change, `reviewed` when that change's review is on file, and `left_unfixed` when that review
    left a finding unfixed; each bug counted once at each step, a null severity apart."""
    root = tcr._repo(tmp_path)
    tcr._close(root, "001-trailer-only", own=(tcr.OLD_FINDINGS_LINE,))
    tcr._close(root, "002-all-fixed", {"findings.md": FIXED_ONLY}, own=(tcr.FINDINGS_LINE,))
    tcr._close(root, "003-one-minor", {"findings.md": LEFT_MINOR}, own=(tcr.FINDINGS_LINE,))
    tcr._close(root, "004-the-fixes", **_fixes(
        ("2026-09-01-1", "high", None), ("2026-09-01-2", "high", "001-trailer-only"),
        ("2026-09-01-3", "high", "002-all-fixed"), ("2026-09-01-4", "high", "003-one-minor"),
        ("2026-09-01-5", "unknown", "003-one-minor"),
    ))  # fmt: skip
    q = _shipped(root)["bugs-past-review"]
    assert q["columns"] == ["severity", "fixed", "traced", "reviewed", "left_unfixed"]
    assert q["rows"] == [["high", 4, 3, 2, 1], [None, 1, 1, 1, 1]], q["rows"]
    section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
    assert "| — | 1 | 1 | 1 | 1 |" in section, section


def test_a_bug_fixed_before_the_window_is_not_counted(tmp_path: Path) -> None:
    """R12: a bug a change fixed before the last retrospective is left out of the count."""
    root = tcr._repo(tmp_path)
    tcr._close(root, "001-reopen-drafts", **_fixes(("2026-09-01-1", "high", None)))
    tcr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-05")
    tcr._close(root, "002-draft-titles", closed="2026-10-06",
               **_fixes(("2026-09-02-1", "high", None)))  # fmt: skip
    assert _shipped(root)["bugs-past-review"]["rows"] == [["high", 1, 0, 0, 0]]
