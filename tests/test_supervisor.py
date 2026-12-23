"""The person's instructions about the factory's queue (434): `factory.py instruct` writes a line of
the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir, from the words file
alone; `--close` and a named change's `Close` commit end it; `--list`, `start` and the landing's
`released` read the open ones; and the ledger never acts.

Each test builds a scratch host on `main`, each change in a worktree of its own, as
`tests/test_holding.py` does.
"""

from __future__ import annotations

import json
import threading
from pathlib import Path

import pytest
from factory_helpers import _git, _run, factory
from test_holding import _close, _host, _open, _waits, _write

WORDS = "land 288 alone first, then the rest"

# Every test here runs `instruct` as the person, never an agent (`as_the_person`, 426).
pytestmark = pytest.mark.usefixtures("as_the_person")


def _ledger(root: Path) -> Path:
    return factory._slot_dir(root) / factory.run_records.SUPERVISOR_LEDGER


def _words(root: Path, text: str = WORDS) -> Path:
    path = factory.main_checkout(root) / factory.INSTRUCTION_FILE
    _write(path, text)
    return path


def _rows(root: Path) -> list[dict]:
    path = _ledger(root)
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


def _bytes(root: Path) -> bytes | None:
    path = _ledger(root)
    return path.read_bytes() if path.exists() else None


def _check(root: Path, text: str) -> Path:
    path = factory.main_checkout(root) / factory.INSTRUCTION_CHECK_FILE
    _write(path, text)
    return path


def _from(root: Path, text: str) -> Path:
    """The person's own words a clarified instruction restates (497 R6), beside the words file."""
    path = factory.main_checkout(root) / factory.INSTRUCTION_FROM_FILE
    _write(path, text)
    return path


def _instruct(capsys, tree: Path, names: str | None = "288", rank: str | None = None,
              clarified: bool = False) -> tuple:  # fmt: skip
    return _run(capsys, factory.cmd_instruct, tree, names, rank, clarified)


def _set(capsys, tree: Path, ident: str, rank: str | None = None, *clear: str) -> tuple:
    return _run(capsys, factory.cmd_instruct_set, tree, ident, rank, clear)


def _old_line(root: Path, ident: str, words: str, names: list[str], until: str,
              points: list[str] = ()) -> None:  # fmt: skip
    """A `line` row as `instruct` wrote it before 485: `until` and `points`, no `rank` or
    `check`; `instruct` no longer writes one."""
    row = {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
           "words": words, "names": names, "until": until, "points": list(points)}  # fmt: skip
    path = _ledger(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row) + "\n")


def _scene(tmp_path: Path) -> tuple[Path, Path]:
    """A host with 288 and 290 open, and 008 at design: the host and 008's checkout."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    _open(root, "290-open-two")
    return root, _open(root, "008-reopen-drafts", "design", 2)


# ---------------------------------------------------------------- R1: a line from the words file


def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:
    """R1: one `line` row, its fields as given, the words from the file, stripped, and the file
    removed; ids count on from the highest."""
    root, tree = _scene(tmp_path)
    path = _words(root, f"  {WORDS}  \n")
    code, out = _instruct(capsys, tree, "288,2026-12-18-3")
    assert code == 0 and out["id"] == "S1" and out["words"] == WORDS, out
    assert not path.exists(), "the words file is removed"
    (row,) = _rows(root)
    assert row["kind"] == "line" and row["id"] == "S1" and row["by"] == "person", row
    assert row["words"] == WORDS and row["names"] == ["288", "2026-12-18-3"], row
    assert row["until"] is None and row["points"] == [], row
    assert row["at"].endswith("Z") and len(row["at"]) == 20, row
    _words(root, "and another")
    code, out = _instruct(capsys, tree)
    assert code == 0 and out["id"] == "S2" and out["words"] == "and another", out


def test_instruct_takes_words_of_any_length_with_no_names(tmp_path, capsys) -> None:
    """485 R1: words over several lines, and a call with no `--names`, are taken; the words are
    stripped at both ends and kept byte for byte otherwise, and a line with no names gets
    `names: []`."""
    root, tree = _scene(tmp_path)
    words = "refactor the deploy handling\r\n  first the admin step,\n\nthen the rest\t"
    path = factory.main_checkout(root) / factory.INSTRUCTION_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(f"\n  {words}  \n\n".encode())
    code, out = _instruct(capsys, tree, None)
    assert code == 0 and out["words"] == words.strip() and out["names"] == [], out
    (row,) = _rows(root)
    assert row["words"] == words.strip() and row["names"] == [], row
    assert not path.exists()


def test_a_new_line_reads_under_the_old_keys(tmp_path, capsys) -> None:
    """485 R2: a line written now carries every key the earlier reader required, of its type, and
    `rank` and `check`; `read_instructions()` reports no problem."""
    root, tree = _scene(tmp_path)
    _words(root)
    assert _instruct(capsys, tree, None, "2")[0] == 0
    (row,) = _rows(root)
    assert set(factory.run_records.INSTRUCTION_LINE_KEYS) <= set(row), row
    assert isinstance(row["names"], list) and row["until"] is None and row["points"] == [], row
    assert row["rank"] == 2 and type(row["rank"]) is int and row["check"] is None, row
    rows, problems = factory.run_records.read_instructions(
        _ledger(root).read_text(encoding="utf-8")
    )
    assert problems == [] and [r["id"] for r in rows] == ["S1"]
    _words(root)
    assert _instruct(capsys, tree)[0] == 0
    assert _rows(root)[1]["rank"] is None


def test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed(
    tmp_path, capsys, monkeypatch
) -> None:
    """438 (nit 2026-12-18-7): the line is written, so a words file that can't be removed after
    it is left behind, never a crash that would have the person send it twice."""
    root, tree = _scene(tmp_path)
    path = _words(root)
    real = Path.unlink

    def unlink(self, *args, **kwargs):
        if self.name == path.name:
            raise PermissionError("held open")
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", unlink)
    code, out = _instruct(capsys, tree)
    assert code == 0 and out["id"] == "S1", out
    assert [r["words"] for r in _rows(root)] == [WORDS]


def test_no_flag_takes_the_persons_words() -> None:
    """R2, 485 R6: the parser has no option that takes the words: only ids, a rank, a line's id
    and the list, close and hook forms. `--until` and `--points` are gone."""
    ap = factory._parser("x", True)
    sub = next(a for a in ap._actions if a.dest == "cmd").choices["instruct"]
    flags = sorted(o for a in sub._actions for o in a.option_strings if o not in ("-h", "--help"))
    want = ["--clarified", "--clear", "--close", "--hook", "--list", "--names", "--rank", "--set"]
    assert flags == want, flags
    assert not hasattr(factory, "POINT_RE") and not hasattr(factory, "_point_refusal")


@pytest.mark.parametrize("argv", [
    ["--list", "--names", "8"], ["--close", "S1", "--rank", "1"], ["--hook", "--rank", "1"],
    ["--set", "S1", "--names", "8"], ["--set", "S1", "--clarified"], ["--list", "--clarified"],
    ["--close", "S1", "--clarified"], ["--hook", "--clarified"], ["--clear", "check"],
    ["--list", "--clear", "name"], ["--close", "S1", "--clear", "check"],
])  # fmt: skip
def test_the_forms_that_take_no_line_refuse_its_flags(tmp_path, capsys, monkeypatch, argv) -> None:
    """485 R6, 497 R6: `--names`, `--rank` and `--clarified` go with a new line: refused with
    `--list`, `--close` or `--hook`, and `--names` or `--clarified` with `--set`, writing nothing
    and leaving the words file. `--clear` goes with `--set` alone (539)."""
    root, tree = _scene(tmp_path)
    path = _words(root)
    monkeypatch.chdir(root)
    monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", *argv])
    capsys.readouterr()
    assert factory.main() == 1
    assert json.loads(capsys.readouterr().out)["refusals"]
    assert _bytes(root) is None and path.exists()


# ---------------------------------------------------------------- R2, R3: refusals


@pytest.mark.parametrize("case", [
    "no file", "empty", "bad name", "rank 0", "rank -1", "rank words", "rank 1.5", "rank none",
    "agent session", "clarified no from file", "clarified empty from file",
    "clarified same words", "from file not clarified", "clarified agent session",
])  # fmt: skip
def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    """R2, R3, 485 R3, 497 R6: each case refuses, exit 1 with `refusals`, the ledger, the words
    file, the check file and the person's own words file unchanged."""
    root, tree = _scene(tmp_path)
    _words(root, "first")
    assert _instruct(capsys, tree)[0] == 0
    names, rank, clarified = "288", None, case.startswith("clarified")
    text = {"empty": "  \n"}.get(case, WORDS)
    path = _words(root, text)
    check = _check(root, "count the seeds")
    said = {"clarified empty from file": " \n", "clarified same words": f"\n{WORDS}  \n",
            "from file not clarified": "land it first",
            "clarified agent session": "land it first"}.get(case)  # fmt: skip
    said_path = _from(root, said) if said is not None else None
    if case == "no file":
        path.unlink()
    elif case == "bad name":
        names = "288,not an id"
    elif case.startswith("rank "):
        rank = case.split(" ", 1)[1]
    elif case.endswith("agent session"):
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    before = _bytes(root)
    code, out = _instruct(capsys, tree, names, rank, clarified)
    assert code == 1 and out["refusals"], out
    assert _bytes(root) == before, "a refusal writes nothing"
    if case != "no file":
        assert path.read_text(encoding="utf-8") == text, "the words file is left"
    assert check.read_text(encoding="utf-8") == "count the seeds", "the check file is left"
    if said_path:
        assert said_path.read_text(encoding="utf-8") == said, "the person's words file is left"
    if case == "from file not clarified":
        assert factory.INSTRUCTION_FROM_FILE.as_posix() in out["refusals"][0], out
    if case.endswith("agent session"):
        assert factory.AGENT_SESSION_ENV in out["refusals"][0], out
        assert "the person's write, never an agent's" in out["refusals"][0], out


def test_instruct_refuses_through_an_agents_child_env(tmp_path, capsys, monkeypatch) -> None:
    """R3: run with the environment an agent's own command gets (`child_env()` with the session's
    marker given back), `instruct` refuses as it does with the marker set."""
    root, tree = _scene(tmp_path)
    _words(root)
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    env = {**factory.child_env(), **factory.session_marker()}
    assert env.get(factory.AGENT_SESSION_ENV) == "1"
    monkeypatch.setattr(factory.os, "environ", env)
    code, out = _instruct(capsys, tree)
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    assert _bytes(root) is None


# ---------------------------------------------------------------- 485 R4: how to check


def test_instruct_keeps_the_how_to_check_words_as_given(tmp_path, capsys) -> None:
    """485 R4: the check words are read from their file, stripped, kept as given though they name
    a path outside the repo and a command it doesn't have, and the file removed; with none, or an
    empty one, `check` is null. The output gives `id`, `words`, `rank`, `check` and `names`."""
    root, tree = _scene(tmp_path)
    said = "read ../other-repo/plan.md, then run `count-seeds --open` from there"
    _words(root)
    path = _check(root, f"\n {said} \n")
    code, out = _instruct(capsys, tree, "288", "1")
    assert code == 0, out
    assert {k: out[k] for k in ("id", "words", "rank", "check", "names")} == {
        "id": "S1", "words": WORDS, "rank": 1, "check": said, "names": ["288"]}, out  # fmt: skip
    assert _rows(root)[0]["check"] == said and not path.exists()
    for text in (None, "  \n"):
        _words(root)
        if text is not None:
            _check(root, text)
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["check"] is None and _rows(root)[-1]["check"] is None, out
    assert not path.exists()


# ---------------------------------------------------------------- 494: a short name


def _name(root: Path, text: str) -> Path:
    path = factory.main_checkout(root) / factory.INSTRUCTION_NAME_FILE
    _write(path, text)
    return path


def test_instruct_keeps_the_name_as_given(tmp_path, capsys) -> None:
    """494: the short name is read from its own file, stripped, stored on the `line` row beside
    the person's words, which stay as they were, and the file removed; with none, or an empty
    one, `name` is null. The output and `--list` give it."""
    root, tree = _scene(tmp_path)
    _words(root)
    path = _name(root, "  Land 288 alone \n")
    code, out = _instruct(capsys, tree)
    assert code == 0 and out["name"] == "Land 288 alone" and out["words"] == WORDS, out
    assert _rows(root)[0]["name"] == "Land 288 alone" and not path.exists()
    for text in (None, " \n"):
        _words(root)
        if text is not None:
            _name(root, text)
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["name"] is None and _rows(root)[-1]["name"] is None, out
    assert not path.exists()
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert [i["name"] for i in out["instructions"]] == ["Land 288 alone", None, None], out


def test_set_gives_a_line_a_new_name(tmp_path, capsys) -> None:
    """494: `--set` with the name file alone appends a `set` row holding only `name`, the file
    removed, the latest winning; a line written with none is named so; the words never change."""
    root, tree = _scene(tmp_path)
    _old_line(root, "S1", WORDS, ["288"], "said")
    first = _bytes(root)
    path = _name(root, "Build the newer milestones")
    code, out = _set(capsys, tree, "S1")
    assert code == 0 and out["name"] == "Build the newer milestones", out
    row = _rows(root)[-1]
    assert row["kind"] == "set" and row["name"] == "Build the newer milestones", row
    assert "rank" not in row and "check" not in row and not path.exists(), row
    _name(root, "Build the milestones")
    assert _set(capsys, tree, "S1", "2")[0] == 0
    assert _bytes(root).startswith(first), "the ledger only grows"
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    (line,) = out["instructions"]
    assert (line["name"], line["rank"], line["words"]) == ("Build the milestones", 2, WORDS), line


def test_a_line_with_no_name_reads_as_before() -> None:
    """494: a row written before names reads `name: null`; a `name` that is neither text nor
    null, on a `line` or `set` row, is a problem and no row."""
    rows, problems = factory.run_records.read_instructions(json.dumps(GOOD_ROW) + "\n")
    assert problems == [] and factory.run_records.instruction_state(rows, [])[0]["name"] is None
    for bad in (GOOD_ROW | {"name": 3}, {"kind": "set", "id": "S1", "at": "b", "by": "person",
                                         "name": ["x"]}):  # fmt: skip
        rows, problems = factory.run_records.read_instructions(json.dumps(bad) + "\n")
        assert rows == [] and problems == ["line 1: not a line, close or set row"], bad


# ---------------------------------------------------------------- 497 R6: a clarified line


def test_instruct_records_a_clarified_line_with_the_persons_words(tmp_path, capsys) -> None:
    """497 R6: with `--clarified`, the line's `words` is the approved text and `clarified_from`
    the person's own words, of any length, stripped at both ends and kept byte for byte
    otherwise; all three files are removed and the output reports `clarified_from`. Without it
    the row holds `clarified_from: null`, and an empty from-file is removed with the rest."""
    root, tree = _scene(tmp_path)
    said = "the deploy thing,\r\n  like we said"
    words, check = _words(root), _check(root, "count the open seeds")
    path = factory.main_checkout(root) / factory.INSTRUCTION_FROM_FILE
    path.write_bytes(f"\n {said} \n".encode())
    code, out = _instruct(capsys, tree, "288", "1", True)
    assert code == 0 and (out["words"], out["clarified_from"]) == (WORDS, said), out
    assert not words.exists() and not check.exists() and not path.exists()
    (row,) = _rows(root)
    assert (row["words"], row["clarified_from"], row["check"]) == (
        WORDS, said, "count the open seeds"), row  # fmt: skip
    rows, problems = factory.run_records.read_instructions(
        _ledger(root).read_text(encoding="utf-8")
    )
    assert problems == [] and rows == [row]
    _, listed = _run(capsys, factory.cmd_instruct_list, tree)
    assert [i["clarified_from"] for i in listed["instructions"]] == [said], listed
    _words(root, "and another")
    _from(root, "  \n")
    code, out = _instruct(capsys, tree)
    assert code == 0 and out["clarified_from"] is None, out
    assert _rows(root)[-1]["clarified_from"] is None and not path.exists()


# ---------------------------------------------------------------- 485 R5: --set


def test_set_reranks_and_never_rewrites(tmp_path, capsys, monkeypatch) -> None:
    """485 R5: `--set` appends a `set` row holding only what was given, the earlier bytes a prefix
    of the new file, the latest of each field the one read; each refusal leaves the bytes as they
    were."""
    root, tree = _scene(tmp_path)
    for _ in range(3):
        _words(root)
        assert _instruct(capsys, tree, None)[0] == 0
    first = _bytes(root)
    code, out = _set(capsys, tree, "S2", "1")
    assert code == 0, out
    row = _rows(root)[-1]
    assert row["kind"] == "set" and row["id"] == "S2" and row["by"] == "person", row
    assert row["rank"] == 1 and "check" not in row and row["at"].endswith("Z"), row
    path = _check(root, "count what landed")
    code, out = _set(capsys, tree, "S3")
    assert code == 0 and "rank" not in _rows(root)[-1] and not path.exists(), out
    _check(root, "count it again")
    assert _set(capsys, tree, "S2", "3")[0] == 0
    assert _set(capsys, tree, "S3", "2")[0] == 0
    assert _set(capsys, tree, "S2", "none")[0] == 0
    assert _bytes(root).startswith(first), "the ledger only grows"
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    got = {i["id"]: (i["rank"], i["check"]) for i in out["instructions"]}
    assert got == {"S1": (None, None), "S2": (None, "count it again"),
                   "S3": (2, "count what landed")}, got  # fmt: skip
    assert [i["id"] for i in out["instructions"]] == ["S3", "S1", "S2"]
    assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
    for ident, rank, why in (
        ("S9", "1", "no line"), ("S1", "1", "closed"), ("S2", None, "nothing"),
        ("S2", "0", "bad rank"), ("S2", "two", "bad rank"), ("S2", "1", "agent"),
    ):  # fmt: skip
        if why == "agent":
            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        before = _bytes(root)
        code, out = _set(capsys, tree, ident, rank)
        assert code == 1 and out["refusals"], (why, out)
        assert _bytes(root) == before, why


# ---------------------------------------------------------------- 539: --set --clear


def _named_line(root: Path, tree: Path, capsys) -> None:
    """S1, with a name and how-to-check words."""
    _words(root)
    _name(root, "Land 288 alone")
    _check(root, "count what landed")
    assert _instruct(capsys, tree)[0] == 0


@pytest.mark.parametrize("clear", [("check",), ("name",), ("check", "name")], ids="+".join)
def test_clear_sets_a_part_to_none(tmp_path, capsys, monkeypatch, clear) -> None:
    """539: `--set S<n> --clear <part>`, given once or twice, sets each part it names to none and
    no other, over a file left empty for it; `--list` then shows the part as null."""
    root, tree = _scene(tmp_path)
    _named_line(root, tree, capsys)
    first = _bytes(root)
    empty = _check(root, "")
    monkeypatch.chdir(root)
    argv = [x for part in clear for x in ("--clear", part)]
    monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", "--set", "S1", *argv])
    capsys.readouterr()
    assert factory.main() == 0
    assert json.loads(capsys.readouterr().out) == {
        "set": "S1", **dict.fromkeys(clear), "refusals": []
    }  # fmt: skip
    row = _rows(root)[-1]
    assert {k: v for k, v in row.items() if k in ("rank", "check", "name")} == dict.fromkeys(clear)
    assert _bytes(root).startswith(first), "the ledger only grows"
    assert empty.exists() == ("check" not in clear)
    (line,) = _run(capsys, factory.cmd_instruct_list, tree)[1]["instructions"]
    was = {"check": "count what landed", "name": "Land 288 alone"}
    assert {k: line[k] for k in was} == was | dict.fromkeys(clear), line


def test_clear_goes_with_what_else_is_set(tmp_path, capsys) -> None:
    """539: one `--set` can clear a part, replace the other from its file and re-rank."""
    root, tree = _scene(tmp_path)
    _named_line(root, tree, capsys)
    _name(root, "Land 288 first")
    assert _set(capsys, tree, "S1", "2", "check")[0] == 0
    (line,) = _run(capsys, factory.cmd_instruct_list, tree)[1]["instructions"]
    assert (line["check"], line["name"], line["rank"]) == (None, "Land 288 first", 2), line


@pytest.mark.parametrize("case", ["check file", "name file", "no line", "closed", "agent"])
def test_clear_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    """539: `--clear` is refused beside a file that sets the same part, which is left, and, as
    `--set` is, for an id with no line, a closed line and in an agent's session."""
    root, tree = _scene(tmp_path)
    _named_line(root, tree, capsys)
    part, ident, why = "check", "S1", case
    path = None
    if case == "check file":
        path, why = _check(root, "count again"), "--clear check"
    elif case == "name file":
        part, path, why = "name", _name(root, "Another name"), "--clear name"
    elif case == "no line":
        ident = "S9"
    elif case == "closed":
        assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
    else:
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    before = _bytes(root)
    code, out = _set(capsys, tree, ident, None, part)
    assert code == 1 and why in out["refusals"][0], out
    assert _bytes(root) == before and (path is None or path.exists())


# ---------------------------------------------------------------- R5: closing by the person


def test_close_appends_and_never_rewrites(tmp_path, capsys, monkeypatch) -> None:
    """R5: `--close` appends a `close` row, the line's row unchanged; refused for an id with no
    line, one already closed, and in an agent's session."""
    root, tree = _scene(tmp_path)
    _words(root)
    assert _instruct(capsys, tree)[0] == 0
    first = _ledger(root).read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_instruct_close, tree, "S1")
    assert code == 0 and out["closed"] == "S1", out
    text = _ledger(root).read_text(encoding="utf-8")
    assert text.startswith(first), "the ledger only grows"
    close = _rows(root)[1]
    assert {k: close[k] for k in ("kind", "id", "by", "why")} == {
        "kind": "close", "id": "S1", "by": "person", "why": "said"}  # fmt: skip
    for ident in ("S1", "S9"):
        code, out = _run(capsys, factory.cmd_instruct_close, tree, ident)
        assert code == 1 and out["refusals"], out
    _words(root)
    assert _instruct(capsys, tree)[0] == 0
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    before = _bytes(root)
    code, out = _run(capsys, factory.cmd_instruct_close, tree, "S2")
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    assert _bytes(root) == before


# ---------------------------------------------------------------- R6, R7: read, never written


def test_a_line_closes_when_its_change_lands(tmp_path, capsys) -> None:
    """R6: `until: lands:<NNN>` reads closed, `why: landed`, once `<NNN>` has a `Close` commit, the
    ledger's bytes unchanged; a `lands:` change dropped since reads open and stale."""
    root, tree = _scene(tmp_path)
    _open(root, "291-later-dropped")
    for n, until in enumerate(("lands:290", "lands:291", "said"), 1):
        _old_line(root, f"S{n}", WORDS, ["008"], until)
    before = _bytes(root)
    _close(root, "290-open-two")
    intent = root / ".claude/worktrees/291-later-dropped/.sdlc/work/291-later-dropped/intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: dropped"),
                      encoding="utf-8", newline="\n")  # fmt: skip
    rows, problems = factory.run_records.read_instructions(
        _ledger(root).read_text(encoding="utf-8")
    )
    assert problems == []
    closed = list(factory.closes(root, "main")[0])
    states = {
        s["id"]: s for s in factory.run_records.instruction_state(rows, closed, ["288-open-one"])
    }
    assert states["S1"]["open"] is False and states["S1"]["why"] == "landed", states
    assert states["S2"]["open"] is True and states["S2"]["stale"] is True, states
    assert states["S3"]["open"] is True and states["S3"]["stale"] is False, states
    assert _bytes(root) == before, "a close by landing is read, never written"
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert code == 0 and [i["id"] for i in out["instructions"]] == ["S2", "S3"], out
    assert out["instructions"][0]["stale"] is True


def test_a_malformed_row_is_skipped_and_counted() -> None:
    """R6: a row that won't read is skipped and named in `problems`."""
    text = 'not json\n{"kind": "line", "id": "S1"}\n' + json.dumps(
        {"kind": "line", "id": "S2", "at": "2026-12-18T00:00:00Z", "by": "person", "words": "w",
         "names": ["8"], "until": "said", "points": []}) + "\n"  # fmt: skip
    rows, problems = factory.run_records.read_instructions(text)
    assert [r["id"] for r in rows] == ["S2"] and len(problems) == 2, (rows, problems)


# 442 R13 (nit 2026-12-18-8): a `line` row with every field, of the wrong type.
GOOD_ROW = {"kind": "line", "id": "S1", "at": "2026-12-18T00:00:00Z", "by": "person",
            "words": "w", "names": ["8"], "until": "said", "points": ["hold:8"]}  # fmt: skip
WRONG_TYPES = [{"words": 3}, {"names": "8"}, {"names": [8]}, {"points": None},
               {"points": ["x", 1]}, {"rank": 0}, {"rank": "1"}, {"rank": False},
               {"check": 3}]  # fmt: skip


def test_a_row_of_the_wrong_types_is_a_problem() -> None:
    """442 R13: a `line` row whose `words` isn't text, or whose `names` or `points` isn't a list of
    text, is a problem and no row, so nothing that reads the rows meets it."""
    for n, wrong in enumerate(WRONG_TYPES, 2):
        text = json.dumps(GOOD_ROW) + "\n" + json.dumps(GOOD_ROW | wrong | {"id": f"S{n}"}) + "\n"
        rows, problems = factory.run_records.read_instructions(text)
        assert [r["id"] for r in rows] == ["S1"], (wrong, rows)
        assert problems == ["line 2: not a line, close or set row"], (wrong, problems)
        assert factory.run_records.instruction_state(rows, [], None)[0]["id"] == "S1"


def test_list_prints_open_lines_and_writes_nothing(tmp_path, capsys) -> None:
    """R7: `--list` gives each open line's fields, leaves closed ones out, and leaves the ledger's
    bytes and mtime as they were."""
    root, tree = _scene(tmp_path)
    _old_line(root, "S1", WORDS, ["288"], "said", ["after:2026-12-18-3"])
    _old_line(root, "S2", WORDS, ["288"], "said", ["after:2026-12-18-3"])
    assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
    path = _ledger(root)
    (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
    before, mtime = path.read_bytes(), path.stat().st_mtime_ns
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert code == 0, out
    (line,) = out["instructions"]
    assert set(line) == {"id", "at", "words", "names", "until", "points", "stale", "rank",
                         "check", "name", "clarified_from"}, line  # fmt: skip
    assert (
        line["id"] == "S2" and line["words"] == WORDS and line["points"] == ["after:2026-12-18-3"]
    )
    assert path.read_bytes() == before and path.stat().st_mtime_ns == mtime
    assert not (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).exists(), "no lock is made"


def test_list_with_no_ledger_is_empty(tmp_path, capsys) -> None:
    root, tree = _scene(tmp_path)
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert code == 0 and out["instructions"] == [], out
    assert _bytes(root) is None


# ---------------------------------------------------------------- 485 R7, R8, R9: rank and order


def test_an_old_ledger_reads_unranked(tmp_path, capsys) -> None:
    """485 R7: lines written before 485 read with their words unchanged, `rank: null` and
    `check: null`, in the order they were written; an old `lands:` line still closes on landing."""
    root, tree = _scene(tmp_path)
    _old_line(root, "S1", "land 288 alone first", ["288"], "said", ["hold:008"])
    _old_line(root, "S2", "wait for 290", ["008"], "lands:290")
    _old_line(root, "S3", "then the rest", ["2026-12-18-3"], "said")
    before = _bytes(root)
    _close(root, "290-open-two")
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert code == 0 and out["problems"] == [], out
    got = [(i["id"], i["words"], i["rank"], i["check"]) for i in out["instructions"]]
    assert got == [("S1", "land 288 alone first", None, None),
                   ("S3", "then the rest", None, None)], got  # fmt: skip
    assert out["instructions"][0]["points"] == ["hold:008"]
    assert _bytes(root) == before


def test_list_puts_ranked_lines_first(tmp_path, capsys) -> None:
    """485 R8: `--list` gives the ranked lines first, by rank and then by id, the unranked after
    them by id; two lines of one rank sort by id, and nothing is renumbered."""
    root, tree = _scene(tmp_path)
    for rank in (None, "2", None, "1", "2"):
        _words(root, f"rank {rank}")
        assert _instruct(capsys, tree, None, rank)[0] == 0
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert [(i["id"], i["rank"]) for i in out["instructions"]] == [
        ("S4", 1), ("S2", 2), ("S5", 2), ("S1", None), ("S3", None)], out  # fmt: skip


SET_TEXT = "".join(json.dumps(r) + "\n" for r in [
    {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "one\ntwo", "names": [],
     "until": None, "points": [], "rank": None, "check": None},
    {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": [],
     "until": None, "points": [], "rank": 2, "check": "c"},
    {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "r", "names": [],
     "until": None, "points": [], "rank": 0, "check": None},
    {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "r", "names": [],
     "until": None, "points": [], "rank": True, "check": None},
    {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "r", "names": [],
     "until": None, "points": [], "rank": None, "check": 3},
    {"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 3},
    {"kind": "set", "id": "S1", "at": "b", "by": "person", "check": "count"},
    {"kind": "set", "id": "S2", "at": "b", "by": "person", "rank": "1"},
    {"kind": "set", "id": "S2", "at": "b", "by": "person", "check": ["x"]},
    {"kind": "set", "id": "S2", "at": "b", "by": "person"},
    {"kind": "set", "id": "S2", "by": "person", "rank": 1},
    {"kind": "set", "id": "S9", "at": "b", "by": "person", "rank": 1},
    {"kind": "set", "id": "S1", "at": "c", "by": "person", "rank": 1},
])  # fmt: skip


def test_set_rows_apply_and_bad_ones_are_problems() -> None:
    """485 R9: a `set` row applies, the latest per field winning; one with a rank that isn't a
    whole number of at least 1 or null, a check that isn't text, nothing to set or a field
    missing is a problem and skipped, as is a `line` row of such a rank or check; a `set` row
    naming no line is ignored, no problem."""
    rows, problems = factory.run_records.read_instructions(SET_TEXT)
    assert problems == [f"line {n}: not a line, close or set row" for n in (3, 4, 5, 8, 9, 10, 11)]
    states = factory.run_records.instruction_state(rows, [], None)
    assert [(s["id"], s["rank"], s["check"]) for s in states] == [
        ("S1", 1, "count"), ("S2", 2, "c")], states  # fmt: skip
    assert states[0]["words"] == "one\ntwo"


# ---------------------------------------------------------------- 485 R12: the hook


def _hook(capsys, monkeypatch, where: Path) -> tuple[int, str]:
    monkeypatch.chdir(where)
    monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", "--hook"])
    factory._COMMON_DIRS.clear()
    capsys.readouterr()
    code = factory.main()
    return code, capsys.readouterr().out


def _common(root: Path) -> dict[str, bytes]:
    common = factory._slot_dir(root)
    return {p.name: p.read_bytes() for p in common.iterdir() if p.is_file()}


def test_the_hook_prints_orienting_and_is_silent_in_an_agents_session(
    tmp_path, capsys, monkeypatch
) -> None:
    """508 R13, R14 (485 R12): outside an agent's session `instruct --hook` prints a line naming
    `orienting.md` in the running plugin, then the file's text whole, then the open lines in rank
    order, or that none is open, then any problem; exit 0 with no ledger, an unreadable one and
    outside git (the line and the text alone); inside an agent's session nothing; and it writes
    nothing to the git common dir, no lock included. A file it can't read (missing, or bad UTF-8)
    gives the old pointer with a problem under it, and the instructions as usual."""
    root, tree = _scene(tmp_path)
    path = factory.PROMPTS_DIR / "orienting.md"
    prompt = path.as_posix()
    text = path.read_text(encoding="utf-8")
    head = f"After a context summary, the factory's {prompt} again, whole:"
    before = _common(root)
    code, out = _hook(capsys, monkeypatch, root)
    assert code == 0 and out.startswith(f"{head}\n{text}"), out[:200]
    assert out.index(text) < out.index("No open instructions."), "the text comes first"
    assert "read " + prompt not in out and " again." not in out.split("\n", 1)[0], out[:200]
    assert _common(root) == before
    _words(root, "second, unranked\nover two lines")
    assert _instruct(capsys, tree, None)[0] == 0
    _words(root, "first, ranked")
    assert _instruct(capsys, tree, None, "1")[0] == 0
    (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
    with _ledger(root).open("a", encoding="utf-8", newline="\n") as f:
        f.write("not json\n")
    before = _common(root)
    code, out = _hook(capsys, monkeypatch, root)
    assert code == 0 and out.startswith(f"{head}\n{text}"), out[:200]
    rest = out[len(head) + 1 + len(text) :]
    assert rest.lstrip("\n").startswith("Your open instructions, ranked first:"), rest
    assert rest.index("S2") < rest.index("first, ranked") < rest.index("S1"), rest
    assert "#1" in rest and "not JSON" in rest, rest
    assert _common(root) == before, "the hook writes nothing and opens no lock"
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    assert _hook(capsys, monkeypatch, root) == (0, "")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    # R14: a file it can't read is the old pointer, a problem, then the instructions.
    for name, body in (("missing", None), ("bad", b"\xff\xfe not utf-8\n")):
        folder = tmp_path / f"prompts-{name}"
        folder.mkdir()
        if body is not None:
            (folder / "orienting.md").write_bytes(body)
        monkeypatch.setattr(factory, "PROMPTS_DIR", folder)
        gone = (folder / "orienting.md").as_posix()
        code, out = _hook(capsys, monkeypatch, root)
        lines = out.splitlines()
        assert code == 0 and lines[0] == f"After a context summary, read {gone} again.", out
        assert lines[1].startswith(f"- problem: couldn't read {gone}: "), out
        assert lines[2] == "Your open instructions, ranked first:", out
    monkeypatch.setattr(factory, "PROMPTS_DIR", path.parent)
    _ledger(root).unlink()
    _ledger(root).mkdir()
    code, out = _hook(capsys, monkeypatch, root)
    assert code == 0 and out.startswith(f"{head}\n{text}") and "couldn't read" in out, out[-300:]
    outside = tmp_path / "outside"
    outside.mkdir()
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    code, out = _hook(capsys, monkeypatch, outside)
    assert code == 0 and out == f"{head}\n{text}\n", out[-300:]


def test_the_hook_leads_a_named_line_with_its_name(tmp_path, capsys, monkeypatch) -> None:
    """504: a named line's hook line leads with its name, as `status` does, each line of its
    words indented beneath; a line with no name prints its words as before; ranked first."""
    root, tree = _scene(tmp_path)
    _words(root, "no name here")
    assert _instruct(capsys, tree, None)[0] == 0
    _words(root, "build 288's milestones\nthen the rest")
    _name(root, "Build the newer milestones")
    assert _instruct(capsys, tree, None, "1")[0] == 0
    code, out = _hook(capsys, monkeypatch, root)
    assert code == 0, out
    lines = out.splitlines()
    assert "- S2 #1: Build the newer milestones" in lines, out
    named = lines.index("- S2 #1: Build the newer milestones")
    assert lines[named + 1 : named + 3] == ["  build 288's milestones", "  then the rest"], out
    assert "- S1: no name here" in lines and lines.index("- S1: no name here") > named, out


# ---------------------------------------------------------------- R10, R12: start


def test_start_names_the_lines_about_the_change(tmp_path, capsys) -> None:
    """R10: a line naming the change is in `start`'s `instructions`; one naming another isn't."""
    root, tree = _scene(tmp_path)
    _words(root, "about 8")
    assert _instruct(capsys, tree, "8")[0] == 0
    _words(root, "about 288")
    assert _instruct(capsys, tree, "288")[0] == 0
    out = _waits(capsys, tree)
    assert [i["id"] for i in out["instructions"]] == ["S1"], out["instructions"]
    assert out["instructions"][0]["words"] == "about 8"


def test_the_seed_start_names_the_lines_about_the_seed(tmp_path, capsys) -> None:
    """R10: on the seed path, a line naming the seed's id is in `instructions`, even when the
    seed start refuses for want of a draft."""
    root, tree = _scene(tmp_path)
    _words(root, "seed waits")
    assert _instruct(capsys, tree, "2026-12-18-3")[0] == 0
    _words(root, "another seed")
    assert _instruct(capsys, tree, "2026-12-18-4")[0] == 0
    code, out = _run(capsys, factory.cmd_seed_start, root, "2026-12-18-3", "build")
    assert [i["id"] for i in out["instructions"]] == ["S1"], out


def test_a_line_changes_nothing_start_decides(tmp_path, capsys) -> None:
    """R12, 485 R15: `start --for build` on a held change reads the same with an open line naming
    it as without, but for `instructions`, which a ranked line naming nothing never joins;
    `instruct` writes no change folder and makes no commit."""
    root, tree = _scene(tmp_path)
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "depends_on: [288]\n")
    intent.write_text(text, encoding="utf-8", newline="\n")
    hold = _waits(capsys, tree)["hold"]
    assert _run(capsys, factory.holding.cmd_hold, tree, "008", "288", hold["approves"],
                hold["run"])[0] == 0  # fmt: skip
    without = _waits(capsys, tree)
    files = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
    heads = [_git(t, "rev-parse", "HEAD") for t in (root, tree)]
    _words(root, "keep 008 held until we've read 288")
    _check(root, "read 288's design doc")
    assert _instruct(capsys, tree, "008", "1")[0] == 0
    _words(root, "ranked first, naming nothing")
    assert _instruct(capsys, tree, None, "1")[0] == 0
    assert {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()} == files
    assert [_git(t, "rev-parse", "HEAD") for t in (root, tree)] == heads
    with_ = _waits(capsys, tree)
    assert with_["released"] == without["released"] and without["released"], with_
    assert without["instructions"] == [] and [i["id"] for i in with_["instructions"]] == ["S1"]
    drop = ("instructions", "head")
    assert {k: v for k, v in with_.items() if k not in drop} == {
        k: v for k, v in without.items() if k not in drop
    }


# ---------------------------------------------------------------- R11: the landing's released


def test_released_names_the_open_lines_on_the_change(tmp_path, capsys) -> None:
    """R11: closing 288 releases 008, held on it; the item names the open line about 008, and
    leaves out a line about another change."""
    root, tree = _scene(tmp_path)
    assert _run(capsys, factory.holding.cmd_hold, tree, "008", "288")[0] == 0
    _words(root, "start 008 only after the design read")
    assert _instruct(capsys, tree, "008")[0] == 0
    _words(root, "about 290")
    assert _instruct(capsys, tree, "290")[0] == 0
    _close(root, "288-open-one")
    (item,) = factory.landing.released_by(root, "288-open-one")
    assert item["change"] == "008-reopen-drafts", item
    assert [(i["id"], i["words"]) for i in item["instructions"]] == [
        ("S1", "start 008 only after the design read")
    ], item


@pytest.mark.parametrize("ledger", ["missing", "unreadable"])
def test_released_survives_a_missing_or_unreadable_ledger(tmp_path, capsys, ledger) -> None:
    """R11: with no ledger each item's `instructions` is empty and nothing is said; with one that
    can't be read, empty too, and the problem is given back for `released_problem`."""
    root, tree = _scene(tmp_path)
    assert _run(capsys, factory.holding.cmd_hold, tree, "008", "288")[0] == 0
    if ledger == "unreadable":
        _ledger(root).mkdir()
    _close(root, "288-open-one")
    problems: list[str] = []
    (item,) = factory.landing.released_by(root, "288-open-one", problems)
    assert item["instructions"] == [], item
    assert bool(problems) is (ledger == "unreadable"), problems


# ---------------------------------------------------------------- R18: two writers


@pytest.mark.portable
def test_two_writers_never_share_an_id(tmp_path) -> None:
    """R18: lines appended from two threads at once, under the lock, get distinct ids."""
    root = tmp_path / "host"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    results: list[str] = []
    errors: list[BaseException] = []

    def write(n: int) -> None:
        try:
            for i in range(5):
                row = factory.append_instruction(root, {"kind": "line", "words": f"{n}-{i}"})
                results.append(row["id"])
        except BaseException as e:  # noqa: BLE001 - reported below
            errors.append(e)

    threads = [threading.Thread(target=write, args=(n,)) for n in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors, errors
    assert sorted(results, key=lambda s: int(s[1:])) == [f"S{n}" for n in range(1, 11)], results


# ---------------------------------------------------------------- 531 R6: an empty file is none


def test_an_empty_file_sets_nothing_and_refuses_nothing(tmp_path, capsys) -> None:
    """531 R6: the instruct skill empties each file its preview showed as `none`, so one left by
    a run that stopped is never recorded unseen. An empty check, name or from-file sets no field
    of a new line, nor of one `--set` changes, and refuses neither."""
    root, tree = _scene(tmp_path)
    for text in ("", " \n"):
        _words(root)
        for write in (_check, _name, _from):
            write(root, text)
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["refusals"] == [], out
        row = _rows(root)[-1]
        assert (row["check"], row["name"], row["clarified_from"]) == (None, None, None), row
    _name(root, "Land 288 alone")
    _check(root, "")
    code, out = _set(capsys, tree, "S1")
    assert code == 0 and out["refusals"] == [], out
    row = _rows(root)[-1]
    assert row["name"] == "Land 288 alone" and "check" not in row and "rank" not in row, row
    _name(root, "")
    _check(root, "count them")
    assert _set(capsys, tree, "S1", "2")[0] == 0
    row = _rows(root)[-1]
    assert (row["check"], row["rank"]) == ("count them", 2) and "name" not in row, row
