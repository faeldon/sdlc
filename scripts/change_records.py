"""change_records — a repo's change records as SQLite tables, built from what history holds (811).

`retro.py` loads this file by path, as it loads `indicators.py`, and hands it everything it reads:
the closed changes, a reader over each one's folder at its own commit (`retro._records_at()`'s
`show` and `listing`), the test cases `retro.test_times` last gave, the host rows already reduced,
and `run_records`, whose readers parse every record (`read_gate_attempts()`, `gate_kind()`,
`HAND_GATE`, `parse_costs()`, `session_lasts()`). It parses no record text of its own.

Pure, like `run_records.py`: no subprocess, no import of `sdlc.py`, nothing loaded and nothing
done at load but defining names. It fills whatever connection it is given, the file `retro.py`
puts in place (`_records_write()`) or the `:memory:` one the retrospective and the survey fall
back to, and guards the one query a person runs on the file: opened read-only, under an
authorizer that allows reads, selects and functions but `load_extension`, one statement, at most
`ROWS_SHOWN` rows. A repo's saved questions (813) run on an in-memory copy holding this repo's rows
alone (`questions_reading()`, `own_only()`), under that guard with no read of `failed_line`
(`_authorize_question()`), each within a time limit (`run()`'s `seconds`).

Beside the gate records, it fills what closing any change writes (812), each handed in as
`retro.py` read it: each stage's numbers (`metrics.parse_trailers()`' `stages`, with
`metrics.stops()`), the review `_review_at()` reads (the `Sdlc-Findings` counts and
`sdlc._findings_from_text()`'s findings) and each fixed bug, as its `Sdlc-Fixes:` line records it.

The tables hold nothing git doesn't, and the file is rebuilt whole whenever what it was built from
changed: the key `retro._records_key()` works out, kept in a `built` table outside `TABLES`
(`write_key()`, `read_key()`). So deleting it loses nothing. A gate record keeps only its output's
last lines, so `failed_test` is a minimum: a failure fixed before a gate, or found outside one,
leaves no row, and a test another's traceback names is counted too.
"""

from __future__ import annotations

import re
import sqlite3
import time
from pathlib import Path

# The Design's tables, in order: a change, its agents' sessions, each gate attempt its records
# hold, each kept line of a failed attempt's output, and the test cases those lines name.
TABLES = {
    "change": ("name TEXT", "host TEXT", "sha TEXT", "close_sha TEXT", "close_at TEXT",
               "tier TEXT", "way TEXT", "claude TEXT", "models TEXT", "plugin TEXT"),
    "session": ("change TEXT", "session TEXT", "role TEXT", "model TEXT", "round INTEGER",
                "usd REAL", "ms INTEGER", "ended TEXT"),
    "gate_attempt": ("id INTEGER PRIMARY KEY", "change TEXT", "record TEXT", "kind TEXT",
                     "n INTEGER", "attempt INTEGER", "verdict TEXT", "exit TEXT",
                     "seconds REAL", "waited REAL", "scope TEXT", "remote TEXT", "source TEXT"),
    "failed_line": ("attempt INTEGER", "n INTEGER", "text TEXT"),
    "failed_test": ("attempt INTEGER", "test TEXT", "file TEXT"),
    # 812: each stage a `Close` commit measured, each change's review, each finding its
    # `findings.md` held and each bug it fixed: what closing any change writes.
    "stage": ("change TEXT", "stage TEXT", "elapsed INTEGER", "agent INTEGER", "response INTEGER",
              "away INTEGER", "blocked INTEGER", "gate INTEGER", "question INTEGER",
              "extra INTEGER", "stops INTEGER", "prompts INTEGER", "words INTEGER",
              "tokens_in INTEGER", "tokens_cache_create INTEGER", "tokens_cache_read INTEGER",
              "tokens_out INTEGER"),
    "review": ("change TEXT", "state TEXT", "important INTEGER", "nit INTEGER",
               "preexisting INTEGER", "fresh INTEGER", "fresh_wrong INTEGER", "agents INTEGER"),
    "finding": ("change TEXT", "id TEXT", "rank TEXT", "pass TEXT", "disposition TEXT", "by TEXT",
                "title TEXT", "class TEXT", "evidence TEXT", "reason TEXT"),
    "fixed_bug": ("change TEXT", "bug TEXT", "severity TEXT", "reported TEXT", "paths TEXT",
                  "introduced_by TEXT", "introducer TEXT"),
}  # fmt: skip
CHANGE_COLUMNS = tuple(c.split()[0] for c in TABLES["change"])
ATTEMPT_COLUMNS = tuple(c.split()[0] for c in TABLES["gate_attempt"])[2:]
# Each `stage` column but the first two, by the field of `parse_trailers()`' `stages` it holds:
# its own name, or for a token count the short name the trailer writes (`metrics.TOKEN_KEYS`).
STAGE_FIELDS = {c: c.removeprefix("tokens_") for c in (c.split()[0] for c in TABLES["stage"][2:])}
REVIEW_COUNTS = tuple(c.split()[0] for c in TABLES["review"][2:])
FINDING_COLUMNS = tuple(c.split()[0] for c in TABLES["finding"][1:])
FIXED_COLUMNS = tuple(c.split()[0] for c in TABLES["fixed_bug"][1:])
# The key the file was built from (812 R7), outside `TABLES`: never in `--schema` or `tables`.
BUILT = "CREATE TABLE built (key TEXT)"
# The most rows a query prints; the rest are counted as `more`.
ROWS_SHOWN = 200
# How many of SQLite's steps pass between two looks at a time-limited statement's clock (813 R5).
PROGRESS_STEPS = 10_000
# The kind a hand gate's attempts get, beside `gate_kind()`'s.
HAND_KIND = "hand"
RECORD_NUMBER_RE = re.compile(r"-(\d+)\.")
WORD_RE = re.compile(r"\w+")


def schema() -> str:
    """Each table's `CREATE` statement, one a line."""
    return "".join(f"CREATE TABLE {t} ({', '.join(cols)});\n" for t, cols in TABLES.items())


def gate_records(show, listing, records) -> list[dict]:
    """Each gate record in a change's `build/`, by path: its `record` path from the folder, its
    `kind` (`gate_kind()`'s, or `HAND_KIND` for `HAND_GATE`), `n`, the number in its name (None for
    the hand gate's), and its `attempts`, `read_gate_attempts()`'s. Other files are passed over."""
    hand = records.HAND_GATE.as_posix()
    found = []
    for rel in sorted((listing("build") or "").splitlines()):
        parts = rel.split("/")
        if len(parts) != 2:
            continue
        kind = HAND_KIND if rel == hand else records.gate_kind(parts[1])
        if kind is None:
            continue
        number = RECORD_NUMBER_RE.search(parts[1]) if kind != HAND_KIND else None
        attempts = records.read_gate_attempts(show(rel) or "")
        found.append({"record": rel, "kind": kind, "n": int(number[1]) if number else None,
                      "attempts": attempts})  # fmt: skip
    return found


def _boundary(word: str) -> re.Pattern:
    return re.compile(rf"(?<!\w){re.escape(word)}(?![\w\[])")


def _indexed(cases: list[dict]) -> dict[str, list[tuple]]:
    """The cases by their name's first word, each with its name's and its stem's patterns."""
    index: dict[str, list[tuple]] = {}
    for case in cases:
        owner, _, name = case["test"].rpartition("::")
        stem = Path(case["file"]).stem if case.get("file") else owner.rsplit(".", 1)[-1]
        first = WORD_RE.match(name)
        if not first or not stem:
            continue
        index.setdefault(first[0], []).append((case, _boundary(name), _boundary(stem)))
    return index


def match(cases: list[dict], lines: list[str], index: dict | None = None) -> list[dict]:
    """The kept cases `lines` name (R6), each once, in the cases' order: a case whose name and
    file stem both stand as whole words on one line; where the case names no file, its classname's
    last part stands in for the stem. A parametrised case (`test_y[a]`) is a case of its own, and
    a name never matches inside a longer one."""
    index = _indexed(cases) if index is None else index
    hit: set[int] = set()
    for line in lines:
        for word in set(WORD_RE.findall(line)):
            for case, name, stem in index.get(word, ()):
                if id(case) not in hit and name.search(line) and stem.search(line):
                    hit.add(id(case))
    return [c for c in cases if id(c) in hit]


def _sessions(show, records) -> list[dict]:
    """Each session's last line as `parse_costs()` keeps its total, by `session_lasts()`."""
    text = show(records.COSTS.as_posix())
    if text is None:
        return []
    rows = records.parse_costs(text.encode("utf-8"))["rows"]
    return list(records.session_lasts(rows).values())


def _number(value):
    return value if isinstance(value, int | float) and not isinstance(value, bool) else None


def _text(value):
    return value if isinstance(value, str) else None


def build(conn, changes: list[dict], records_of, cases: list[dict] | None, hosts: list[dict],
          records) -> None:  # fmt: skip
    """Fill `conn` with the tables. `changes` are this repo's closed changes, each its
    `CHANGE_COLUMNS` and `rec`, which `records_of(rec)` turns into the `(show, listing)` pair over
    its folder, and what `reviewed()` reads. `cases` are the kept test cases (`{"test", "file",
    ...}`), None with none, when `failed_test` stays empty. `hosts` are other repos' rows, already
    reduced to numbers and fixed words: each `{"change": {...}, "attempts": [...]}` and
    `reviewed()`'s, with no session, line or test rows. `records` is `run_records`, whose readers
    parse every record. Commits nothing."""
    conn.executescript(schema())
    index = _indexed(cases) if cases else None
    for c in changes:
        conn.execute(_insert("change", CHANGE_COLUMNS), [c.get(k) for k in CHANGE_COLUMNS])
        reviewed(conn, c["name"], c)
        show, listing = records_of(c["rec"])
        for s in _sessions(show, records):
            conn.execute(
                _insert("session", ("change", "session", "role", "model", "round", "usd", "ms",
                                    "ended")),
                [c["name"], s["session"], _text(s.get("role")), _text(s.get("model")),
                 _number(s.get("round")), _number(s.get("cost_usd")),
                 _number(s.get("duration_ms")), _text(s.get("ended"))],
            )  # fmt: skip
        for record in gate_records(show, listing, records):
            for i, a in enumerate(record["attempts"], 1):
                row = {"record": record["record"], "kind": record["kind"], "n": record["n"],
                       "attempt": i, **{k: a[k] for k in ATTEMPT_COLUMNS[4:]}}  # fmt: skip
                attempt = _attempt(conn, c["name"], row)
                if a["verdict"] != "FAIL":
                    continue
                conn.executemany(
                    _insert("failed_line", ("attempt", "n", "text")),
                    [(attempt, n, line) for n, line in enumerate(a["tail"], 1)],
                )
                if index:
                    named = match(cases, a["tail"], index)
                    conn.executemany(
                        _insert("failed_test", ("attempt", "test", "file")),
                        [(attempt, t["test"], t.get("file")) for t in named],
                    )
    for h in hosts:
        row = h["change"]
        conn.execute(_insert("change", CHANGE_COLUMNS), [row.get(k) for k in CHANGE_COLUMNS])
        for a in h["attempts"]:
            _attempt(conn, row["name"], a)
        reviewed(conn, row["name"], h)


def reviewed(conn, change: str, given: dict) -> None:
    """A change's `stage`, `review`, `finding` and `fixed_bug` rows (812 R1-R4), from what
    `given` holds, already read: `stages`, `parse_trailers()`' `stages` with each one's `stops`;
    `review`, `_review_at()`'s `state`, `counts` and `findings`; and `fixed`, each fixed bug's
    `FIXED_COLUMNS`. A count that isn't a number, or a text that isn't a string, is null, never
    0; none of them, no rows."""
    for name, fields in (given.get("stages") or {}).items():
        conn.execute(
            _insert("stage", ("change", "stage", *STAGE_FIELDS)),
            [change, name, *(_number(fields.get(f)) for f in STAGE_FIELDS.values())],
        )
    review = given.get("review")
    if review is not None:
        counts = review.get("counts") if isinstance(review.get("counts"), dict) else {}
        conn.execute(
            _insert("review", ("change", "state", *REVIEW_COUNTS)),
            [change, _text(review.get("state")), *(_number(counts.get(k)) for k in REVIEW_COUNTS)],
        )
        conn.executemany(
            _insert("finding", ("change", *FINDING_COLUMNS)),
            [[change, *(_text(f.get(k)) for k in FINDING_COLUMNS)]
             for f in review.get("findings") or ()],
        )  # fmt: skip
    conn.executemany(
        _insert("fixed_bug", ("change", *FIXED_COLUMNS)),
        [[change, *(_text(f.get(k)) for k in FIXED_COLUMNS)] for f in given.get("fixed") or ()],
    )


def write_key(conn, key: str | None) -> None:
    """Keep `key`, what the file was built from (812 R7), as `built`'s one row, in the open
    transaction; None where it couldn't be told, which matches nothing."""
    conn.execute(BUILT)
    conn.execute("INSERT INTO built (key) VALUES (?)", [key])


def read_key(conn) -> str | None:
    """The key the file was built from, or None: a file with no `built` table, as 811 left it,
    or no file SQLite can read."""
    try:
        row = conn.execute("SELECT key FROM built").fetchone()
    except sqlite3.Error:
        return None
    return row[0] if row and isinstance(row[0], str) else None


def _attempt(conn, change: str, row: dict) -> int:
    columns = ("change", *ATTEMPT_COLUMNS)
    return conn.execute(
        _insert("gate_attempt", columns), [change, *(row.get(k) for k in ATTEMPT_COLUMNS)]
    ).lastrowid


def _insert(table: str, columns: tuple[str, ...]) -> str:
    return f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})"


def counts(conn) -> dict[str, int]:
    """The rows each table holds."""
    return {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in TABLES}


def failures(conn, groups: list[list[str]]) -> dict:
    """The one query behind the failure figures (R10, R12, R13): for each group of case ids, the
    recorded gate attempts of this repo naming any of them (`failed`, each attempt once) and the
    `last`: the change that holds the newest, its close day and the `claude` and `models` it ran
    on, None with none. And `coverage`: this repo's attempts recorded, those failed, and the
    failed ones naming a test."""
    rows = []
    for ids in groups:
        marks = ", ".join("?" * len(ids)) or "NULL"
        named = (
            "FROM failed_test f JOIN gate_attempt g ON g.id = f.attempt "
            "JOIN change c ON c.name = g.change AND c.host IS NULL "
            f"WHERE f.test IN ({marks})"
        )
        failed = conn.execute(f"SELECT COUNT(DISTINCT f.attempt) {named}", ids).fetchone()[0]
        last = conn.execute(
            f"SELECT c.name, c.close_at, c.claude, c.models {named} "
            "ORDER BY c.close_at DESC, g.id DESC LIMIT 1",
            ids,
        ).fetchone()
        rows.append({
            "failed": failed,
            "last": None if last is None else {
                "change": last[0], "closed": (last[1] or "")[:10] or None,
                "claude": _split(last[2]), "models": _split(last[3]),
            },
        })  # fmt: skip
    own = "FROM gate_attempt g JOIN change c ON c.name = g.change AND c.host IS NULL"
    recorded, failed = conn.execute(
        f"SELECT COUNT(*), COALESCE(SUM(g.verdict = 'FAIL'), 0) {own}"
    ).fetchone()
    named = conn.execute(
        f"SELECT COUNT(DISTINCT g.id) {own} JOIN failed_test f ON f.attempt = g.id"
    ).fetchone()[0]
    return {"rows": rows, "coverage": {"attempts": recorded, "failed": failed, "named": named}}


def _split(value) -> list[str]:
    return [v for v in str(value or "").split(",") if v]


def _authorize(action, arg1, arg2, db, trigger) -> int:
    """Reads, selects and functions alone, `load_extension` refused by name (R4)."""
    if action in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ):
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_FUNCTION and (arg2 or "").lower() != "load_extension":
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def _authorize_question(action, arg1, arg2, db, trigger) -> int:
    """A saved question's guard (813 R4): `_authorize()`'s, with a recursive query allowed, since
    the question's time limit bounds it (R5), and every read of `failed_line` refused, since the
    report the answer goes into is committed and those lines hold whatever a test printed."""
    if action == sqlite3.SQLITE_READ and arg1 == "failed_line":
        return sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_RECURSIVE:
        return sqlite3.SQLITE_OK
    return _authorize(action, arg1, arg2, db, trigger)


def open_read_only(path: Path) -> sqlite3.Connection:
    """The file at `path`, opened `mode=ro` under `_authorize()`, extensions never enabled."""
    conn = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    conn.set_authorizer(_authorize)
    return conn


def own_only(conn) -> None:
    """Remove from `conn` every row of another repo (813 R7): a `change` row with a `host`; in
    any other table, by its `change` column, a row whose change isn't one of this repo's, or by
    its `attempt` column, one whose attempt isn't one of theirs. A table with neither column is
    emptied, and `built` is dropped. Commits."""
    conn.execute("DELETE FROM change WHERE host IS NOT NULL")
    own = "SELECT name FROM change"
    tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
    for table in sorted(tables, key=lambda t: t != "gate_attempt"):
        columns = {r[1] for r in conn.execute(f'PRAGMA table_info("{table}")')}
        if table in ("change", "built"):
            continue
        if "change" in columns:
            conn.execute(f'DELETE FROM "{table}" WHERE change IS NULL OR change NOT IN ({own})')
        elif "attempt" in columns:
            conn.execute(
                f'DELETE FROM "{table}" WHERE attempt IS NULL '
                "OR attempt NOT IN (SELECT id FROM gate_attempt)"
            )
        else:
            conn.execute(f'DELETE FROM "{table}"')
    conn.execute("DROP TABLE IF EXISTS built")
    conn.commit()


def questions_reading(conn) -> sqlite3.Connection:
    """An in-memory copy of `conn` (`Connection.backup`), this repo's rows alone (`own_only()`),
    under the question guard (`_authorize_question()`), for a run's saved questions (813 R7);
    `conn`'s rows are left as they were. An open transaction on `conn`, as an in-memory build
    leaves one, is committed first: a backup from it waits for ever."""
    if conn.in_transaction:
        conn.commit()
    copy = sqlite3.connect(":memory:")
    conn.backup(copy)
    own_only(copy)
    copy.set_authorizer(_authorize_question)
    return copy


def run(conn, sql: str, limit: int, params: dict | None = None, seconds: float | None = None):
    """The one statement `sql` on `conn`, with `params` bound by name: its `columns`, its first
    `limit` `rows` and `more`, the number left out; or `error`, why SQLite refused it, a second
    statement included. With `seconds`, a statement still running past them, its counting of
    `more` included, is stopped (813 R5): `error` with `timed_out` true. The limit is checked every
    `PROGRESS_STEPS` of SQLite's steps, and cleared before this returns."""
    deadline = None if seconds is None else time.monotonic() + seconds
    if deadline is not None:
        conn.set_progress_handler(lambda: time.monotonic() > deadline, PROGRESS_STEPS)
    try:
        cursor = conn.execute(sql) if params is None else conn.execute(sql, params)
        columns = [d[0] for d in cursor.description or ()]
        rows = [list(r) for r in cursor.fetchmany(limit)]
        more = sum(1 for _ in cursor)
    except (sqlite3.Error, sqlite3.Warning) as e:
        if deadline is not None and time.monotonic() > deadline:
            return {"error": str(e), "timed_out": True}
        return {"error": str(e)}
    finally:
        if deadline is not None:
            conn.set_progress_handler(None, 0)
    return {"columns": columns, "rows": rows, "more": more}
