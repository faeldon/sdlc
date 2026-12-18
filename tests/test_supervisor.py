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
    return factory._slot_dir(root) / factory.SUPERVISOR_LEDGER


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


def _instruct(capsys, tree: Path, names: str = "288", until: str = "said", points=()) -> tuple:
    return _run(capsys, factory.cmd_instruct, tree, names, until, list(points))


def _scene(tmp_path: Path) -> tuple[Path, Path]:
    """A host with 288 and 290 open, and 008 at design: the host and 008's checkout."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    _open(root, "290-open-two")
    return root, _open(root, "008-reopen-drafts", "design", 2)


# ---------------------------------------------------------------- R1: a line from the words file


def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:
    """R1: one `line` row, its fields as given, the words from the file byte for byte, stripped,
    and the file removed; ids count on from the highest."""
    root, tree = _scene(tmp_path)
    path = _words(root, f"  {WORDS}  \n")
    code, out = _instruct(capsys, tree, "288,2026-12-18-3", "lands:290")
    assert code == 0 and out["id"] == "S1" and out["words"] == WORDS, out
    assert not path.exists(), "the words file is removed"
    (row,) = _rows(root)
    assert row["kind"] == "line" and row["id"] == "S1" and row["by"] == "person", row
    assert row["words"] == WORDS and row["names"] == ["288", "2026-12-18-3"], row
    assert row["until"] == "lands:290" and row["points"] == [], row
    assert row["at"].endswith("Z") and len(row["at"]) == 20, row
    _words(root, "and another")
    code, out = _instruct(capsys, tree)
    assert code == 0 and out["id"] == "S2" and out["words"] == "and another", out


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
    """R2: the parser has no option that takes the words: only ids, a condition, pointers and the
    list and close forms."""
    ap = factory._parser("x", True)
    sub = next(a for a in ap._actions if a.dest == "cmd").choices["instruct"]
    flags = sorted(o for a in sub._actions for o in a.option_strings if o not in ("-h", "--help"))
    assert flags == ["--close", "--list", "--names", "--points", "--until"], flags


# ---------------------------------------------------------------- R2, R3: refusals


@pytest.mark.parametrize("case", [
    "no file", "empty", "two lines", "bad name", "bad until", "lands closed", "lands unknown",
    "agent session",
])  # fmt: skip
def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    """R2, R3: each case refuses, the ledger and the words file unchanged."""
    root, tree = _scene(tmp_path)
    _words(root, "first")
    assert _instruct(capsys, tree)[0] == 0
    names, until = "288", "said"
    text = {"empty": "  \n", "two lines": "one\ntwo\n"}.get(case, WORDS)
    path = _words(root, text)
    if case == "no file":
        path.unlink()
    elif case == "bad name":
        names = "288,not an id"
    elif case == "bad until":
        until = "lands:"
    elif case == "lands closed":
        _close(root, "290-open-two")
        until = "lands:290"
    elif case == "lands unknown":
        until = "lands:777"
    elif case == "agent session":
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    before = _bytes(root)
    code, out = _instruct(capsys, tree, names, until)
    assert code == 1 and out["refusals"], out
    assert _bytes(root) == before, "a refusal writes nothing"
    if case != "no file":
        assert path.read_text(encoding="utf-8") == text, "the words file is left"
    if case == "agent session":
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


# ---------------------------------------------------------------- R4: pointers


def _pointed(tmp_path: Path, capsys, kind: str, good: bool) -> tuple[int, dict, Path]:
    root, tree = _scene(tmp_path)
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    if kind == "hold":
        point = "hold:008"
        if good:
            assert _run(capsys, factory.holding.cmd_hold, tree, "008", "288")[0] == 0
    elif kind == "depends_on":
        point = "depends_on:008"
        if good:
            intent = folder / "intent.md"
            text = intent.read_text(encoding="utf-8").replace(
                "depends_on: \n", "depends_on: [288]\n"
            )
            intent.write_text(text, encoding="utf-8", newline="\n")
    elif kind == "direction":
        point = "direction:008/R1"
        if good:
            _write(
                folder / "decisions.md", "# Decisions\n\n- [x] R1 (person, direction): mock it\n"
            )
    else:
        point = "after:2026-12-18-3" if good else "after:nope"
    _words(root)
    code, out = _instruct(capsys, tree, "008", "said", [point])
    return code, out, root


@pytest.mark.parametrize("kind", ["hold", "depends_on", "direction", "after"])
@pytest.mark.parametrize("good", [True, False])
def test_a_pointer_is_found_or_refused(tmp_path, capsys, kind, good) -> None:
    """R4: a pointer at a mechanism that holds is recorded; one the script can't find is refused,
    writing nothing."""
    code, out, root = _pointed(tmp_path, capsys, kind, good)
    if good:
        assert code == 0, out
        assert _rows(root)[0]["points"] == [{"hold": "hold:008", "depends_on": "depends_on:008",
                                             "direction": "direction:008/R1",
                                             "after": "after:2026-12-18-3"}[kind]]  # fmt: skip
    else:
        assert code == 1 and out["refusals"], out
        assert _bytes(root) is None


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
    for until in ("lands:290", "lands:291", "said"):
        _words(root)
        assert _instruct(capsys, tree, "008", until)[0] == 0
    before = _bytes(root)
    _close(root, "290-open-two")
    intent = root / ".claude/worktrees/291-later-dropped/.sdlc/work/291-later-dropped/intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: dropped"),
                      encoding="utf-8", newline="\n")  # fmt: skip
    rows, problems = factory.read_instructions(_ledger(root).read_text(encoding="utf-8"))
    assert problems == []
    closed = list(factory.closes(root, "main")[0])
    states = {s["id"]: s for s in factory.instruction_state(rows, closed, ["288-open-one"])}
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
    rows, problems = factory.read_instructions(text)
    assert [r["id"] for r in rows] == ["S2"] and len(problems) == 2, (rows, problems)


# 442 R13 (nit 2026-12-18-8): a `line` row with every field, of the wrong type.
GOOD_ROW = {"kind": "line", "id": "S1", "at": "2026-12-18T00:00:00Z", "by": "person",
            "words": "w", "names": ["8"], "until": "said", "points": ["hold:8"]}  # fmt: skip
WRONG_TYPES = [{"words": 3}, {"names": "8"}, {"names": [8]}, {"points": None},
               {"points": ["x", 1]}]  # fmt: skip


def test_a_row_of_the_wrong_types_is_a_problem() -> None:
    """442 R13: a `line` row whose `words` isn't text, or whose `names` or `points` isn't a list of
    text, is a problem and no row, so nothing that reads the rows meets it."""
    for n, wrong in enumerate(WRONG_TYPES, 2):
        text = json.dumps(GOOD_ROW) + "\n" + json.dumps(GOOD_ROW | wrong | {"id": f"S{n}"}) + "\n"
        rows, problems = factory.read_instructions(text)
        assert [r["id"] for r in rows] == ["S1"], (wrong, rows)
        assert problems == ["line 2: not a line or close row"], (wrong, problems)
        assert factory.instruction_state(rows, [], None)[0]["id"] == "S1"


def test_list_prints_open_lines_and_writes_nothing(tmp_path, capsys) -> None:
    """R7: `--list` gives each open line's fields, leaves closed ones out, and leaves the ledger's
    bytes and mtime as they were."""
    root, tree = _scene(tmp_path)
    for _ in range(2):
        _words(root)
        assert _instruct(capsys, tree, "288", "said", ["after:2026-12-18-3"])[0] == 0
    assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
    path = _ledger(root)
    (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
    before, mtime = path.read_bytes(), path.stat().st_mtime_ns
    code, out = _run(capsys, factory.cmd_instruct_list, tree)
    assert code == 0, out
    (line,) = out["instructions"]
    assert set(line) == {"id", "at", "words", "names", "until", "points", "stale"}, line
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
    """R12: `start --for build` on a held change reads the same with an open line naming it as
    without, but for `instructions`; `instruct` writes no change folder and makes no commit."""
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
    assert _instruct(capsys, tree, "008", "lands:288", ["hold:008"])[0] == 0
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
    assert _instruct(capsys, tree, "008", "said", ["hold:008"])[0] == 0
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
