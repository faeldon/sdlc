"""A retrospective and a setup refresh landing through a pull request (554):
`run_records.RETRO_RECORD_LIFECYCLE` and `SETUP_RECORD_LIFECYCLE` declare their states, what moves
one from each to the next and which of them its command proposes, brings up to date or finishes, and
these hold the code to both with the checks every lifecycle shares (`tests/lifecycles.py`), as
`test_release_lifecycle.py` does a release's. `test_record_pull_request.py` holds what each run says
and writes; this holds which state it leaves, and what each reader makes of one."""

from __future__ import annotations

import ast
from collections.abc import Callable
from contextlib import suppress
from pathlib import Path

import lifecycles
import pytest
import test_pull_request as pr
import test_record_pull_request as rec

sdlc, closing = pr.sdlc, pr.sdlc.closing
TABLES = sdlc.run_records.RECORD_LIFECYCLES
STATES = lifecycles.states(TABLES["retro"])
fake = pr.fake  # its fake `gh`, whose state each case starts again
both = rec.both


@pytest.fixture
def host(tmp_path, fake, capsys, monkeypatch) -> Callable[..., Path]:
    """Build a repo of its own whose record of `kind` stands in a state, by a real proposal, a real
    push to its remote and what GitHub, the fake, says of the pull request."""

    def build(kind: str, state: str | None, way: str | None = None) -> Path:
        where = tmp_path / f"{kind}-{state}-{way}-{len(list(tmp_path.iterdir()))}"
        where.mkdir()
        bare = pr._bare(where)
        monkeypatch.setenv("FAKE_GH_REMOTE", str(bare))
        fake.set(prs=[], issues=[])
        root = rec._repo(where)
        if state is None:
            return root
        entry = rec._proposed(root, kind, capsys)
        if state == "stale":
            rec._theirs(where, bare, {"theirs.txt": "x\n"})
        elif state == "merged":
            pr._merge(where, bare, fake, entry["branch"], way or "rebase")
        elif state == "closed":
            rec._shut(fake)
        else:
            assert state == "proposed", f"build {state!r} here"
        return root

    return build


def _state(root: Path, kind: str) -> str | None:
    """The record's state as its command reads it: from the record, the tracker's answer now, and
    whether the remote's base is still the one proposed on and the last run finished."""
    entry = sdlc.record_proposals(root).get(kind)
    if entry is None:
        return None
    number = entry.get("number")
    said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
    tip = pr._git(root, "ls-remote", "origin", "refs/heads/main").split()[0]
    moved = tip != entry["base"] or sdlc.record_unfinished(entry)
    return sdlc.run_records.record_state(entry, said.get("state"), moved)


# ---------------------------------------------------------------- the reader and the moves


@both
@pytest.mark.parametrize("state", STATES)
def test_a_record_put_in_a_state_reads_as_it(host, kind, state) -> None:
    """R8: each declared state, built from a real record, remote and pull request."""
    assert _state(host(kind, state), kind) == state


@pytest.mark.parametrize(
    "entry, answer, moved, state",
    [
        (None, "open", False, None),
        ({"commit": "a"}, None, True, None),
        ({"number": 1}, "open", False, "proposed"),
        ({"number": 1}, "open", True, "stale"),
        ({"number": 1}, "merged", True, "merged"),
        ({"number": 1}, "closed", True, "closed"),
        ({"number": 1}, "unknown", False, "proposed"),
        ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
        ({"number": 1, "seen": {"state": "merged"}}, "unknown", True, "merged"),
    ],
)
@pytest.mark.portable
def test_the_record_s_state(entry, answer, moved, state) -> None:
    """R8: the pure reader, over every state, a reopened pull request and an unread answer."""
    assert sdlc.run_records.record_state(entry, answer, moved) == state


@pytest.mark.portable
def test_both_kinds_go_the_same_way() -> None:
    """R8: the two tables differ in the command that moves them alone."""
    (retro, setup) = (TABLES[k] for k in ("retro", "setup"))
    assert {k: v for k, v in retro.items() if k != "transitions"} == {
        k: v for k, v in setup.items() if k != "transitions"
    }
    renamed = [(a, b, by.replace("retro-", "setup-")) for a, b, by in retro["transitions"]]
    assert renamed == list(setup["transitions"])


@pytest.mark.portable
def test_a_register_move_goes_the_way_setup_does() -> None:
    """589 R12: the register move's table differs from setup's in the command that moves it alone,
    `register`, which `sdlc.py` registers, and its branch is a record's."""
    (setup, register) = (TABLES[k] for k in ("setup", "register"))
    assert {k: v for k, v in register.items() if k != "transitions"} == {
        k: v for k, v in setup.items() if k != "transitions"
    }
    renamed = [(a, b, by.replace("setup-commit", "register")) for a, b, by in setup["transitions"]]
    assert renamed == list(register["transitions"])
    assert "register" in sdlc.COMMANDS and sdlc.RECORD_STEPS["register"] == "/sdlc:setup register"
    assert sdlc.RECORD_BRANCH_RE.fullmatch("sdlc-register-0a1b2c3")
    assert not sdlc.RECORD_BRANCH_RE.fullmatch("sdlc-register-0a1b2c")


@both
def test_its_command_makes_its_declared_moves_and_no_other(host, capsys, monkeypatch, kind) -> None:
    """R8: the command, run in each state, makes the declared moves alone, each write of the record
    on the way read as well as the end; every declared one is seen. A run that only says how the
    pull request stands moves nothing."""
    ways = {
        ("merged", f"{kind}-commit"): ("rebase", "squash"),
        ("closed", f"{kind}-commit"): ("again", "nothing", "local"),
    }
    save, trail = closing._save_record, []

    def saving(r, **more) -> str | None:
        failed = save(r, **more)
        trail.append(_state(r.main, kind))
        return failed

    def run(state: str | None, command: str, way: str | None) -> list[str | None]:
        assert command == f"{kind}-commit"
        root = host(kind, state, way if state == "merged" else None)
        if state is None or way in ("again", "local"):
            rec._draft(root, kind, "Another.")
        key = rec._check(root, kind, capsys)["approves"]
        trail[:] = [_state(root, kind)]
        with monkeypatch.context() as m:
            m.setattr(closing, "_save_record", saving)
            if way == "local":
                m.setattr(sdlc, "_base_land", lambda *_: "local")
            code, out = rec._run(root, kind, capsys, **({"approved": key} if key else {}))
        assert code == 0, out
        return [*trail, _state(root, kind)]

    wrong = lifecycles.wrong_moves(TABLES[kind], run, ways)
    assert not wrong, wrong


# ---------------------------------------------------------------- what each state lets it do


class Stepped(Exception):
    """The step its command went on to, stopped before it does anything."""


STEPS = ("_propose_record", "_refresh_record", "_wait_record", "_finish_record")


def _step(root: Path, kind: str, capsys, monkeypatch, land: str = "pr") -> str | None:
    """The one of the steps a run goes on to; `local` is a commit made here."""
    went: list[str] = []

    def stop(name: str) -> Callable:
        def stopped(*_, **__) -> int:
            went.append(name)
            raise Stepped

        return stopped

    with monkeypatch.context() as m, suppress(Stepped):
        for name in STEPS:
            m.setattr(closing, name, stop(name))
        m.setattr(sdlc, "_base_land", lambda *_: land)
        m.setattr(closing, "_save_record", lambda r, **more: None)
        whole = closing._record_pr
        # A local commit is what the command makes when this hands the run back.
        m.setattr(closing, "_record_pr", lambda *a: whole(*a) if whole(*a) is not None
                  else stop("local")())  # fmt: skip
        if land == "local" and sdlc.record_proposals(root).get(kind) is None:
            return "local"
        rec._run(root, kind, capsys)
    return went[0] if went else None


@both
def test_its_command_goes_on_by_the_table_s_guards(host, capsys, monkeypatch, kind) -> None:
    """R8: `begins` holds the states one is proposed from, `refreshes` those it is made again from
    and `finishes` those it is finished from, written out; a state added to one is taken there, so
    the command holds no list of its own."""
    table = TABLES[kind]
    assert lifecycles.guards(table) == {
        "begins": (None, "closed"), "refreshes": ("stale",), "finishes": ("merged",),
    }  # fmt: skip
    root = host(kind, "proposed")
    assert _step(root, kind, capsys, monkeypatch) == "_wait_record"
    for guard, step in (("begins", "_propose_record"), ("refreshes", "_refresh_record"),
                        ("finishes", "_finish_record")):  # fmt: skip
        with monkeypatch.context() as m:
            m.setitem(table, guard, (*table[guard], "proposed"))
            assert _step(root, kind, capsys, monkeypatch) == step, guard


# ---------------------------------------------------------------- the readers


def _said(root: Path, kind: str, state, capsys, monkeypatch) -> str | None:
    """What `status` says of it once its command has seen it so."""
    entry = sdlc.record_proposals(root).get(kind)
    if state in ("merged", "closed"):
        entry = {**entry, "seen": {**entry["seen"], "state": state}}
    if state == "stale":
        entry = {**entry, "base": "another"}
    with monkeypatch.context() as m:
        m.setattr(sdlc, "record_proposals", lambda _: {kind: entry} if entry else {})
        said = sdlc.record_said(root, "main", kind)
    return said and said["said"].replace(kind, "<kind>")


def _nudged(root: Path, kind: str, state, capsys, monkeypatch) -> bool:
    """Whether the setup nudge gives way to it, which only a setup's does."""
    said = sdlc._setup_proposed(root)
    assert said is None or kind == "setup"
    return kind == "setup" and said is not None


def _ways(root: Path, kind: str, state, capsys, monkeypatch) -> tuple[str | None, str | None]:
    """The step a run goes on to with the key at `pr`, and with it back at `local`."""
    return tuple(_step(root, kind, capsys, monkeypatch, land) for land in ("pr", "local"))


def _checked(root: Path, kind: str, state, capsys, monkeypatch) -> tuple[bool, list[str]]:
    """Whether `--check` asks, and the steps it says the run would take."""
    out = rec._check(root, kind, capsys)
    return out["asks"], [s.removesuffix(" (--check)") for s in out["skipped"]]


def _worded(root: Path, kind: str, state, capsys, monkeypatch) -> str:
    """How the question opens for a run no yes covers."""
    entries = sdlc.record_proposals(root)
    held = {k: {**e, "approved": "another"} for k, e in entries.items()}
    with monkeypatch.context() as m:
        m.setattr(sdlc, "record_proposals", lambda _: held)
        question = rec._check(root, kind, capsys)["question"]
    return " ".join(question.replace(rec.SUBJECTS[kind], "<it>").split()[:2])


def _record(root: Path, kind: str, state) -> object:
    r = closing._RecordPr(root, sdlc.load_config(root)[0], kind, "pr", False, None, {})
    r.stands, r.subject, r.tip = state, rec.SUBJECTS[kind], pr._git(root, "rev-parse", "main")
    return r


def _agreed(root: Path, kind: str, state, capsys, monkeypatch) -> tuple[bool, bool]:
    """Whether a run with no `--approved` goes ahead on what no yes covers, and on what the recorded
    one did."""
    r = _record(root, kind, state)
    r.key = "another"
    other = closing._record_agreed(r)
    if r.entry:
        r.entry = {**r.entry, "approved": r.key}
    return other, closing._record_agreed(r)


def _clashed(root: Path, kind: str, state, capsys, monkeypatch) -> bool:
    """Whether a conflict sends the person to close a pull request, or to settle it here."""
    return "on GitHub" in closing._conflicted(_record(root, kind, state), ["a.md"])


def _beaten(root: Path, kind: str, state, capsys, monkeypatch) -> bool | None:
    """The same, of another retrospective that landed first; None for a setup, which it stops
    nothing of."""
    base = pr._git(root, "rev-parse", "main")
    pr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-12-09")
    try:
        why = closing._other_retrospective(_record(root, kind, state), base)
    finally:
        pr._git(root, "reset", "-q", "--hard", base)
    return why and "on GitHub" in why


def _nothing_left(root: Path, kind: str, state, capsys, monkeypatch) -> bool:
    """The same, of a commit whose every change the base branch holds."""
    r = _record(root, kind, state)
    commit = pr._git(root, "commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "x")
    return "on GitHub" in closing._remake_record(r, commit, pr._git(root, "rev-parse", "HEAD"))[1]


PROPOSING = ["commit", "files put back", "push branch", "pull request"]
FINISHING = ["fast-forward", "delete branch"]
OPEN = {None: False, "proposed": True, "stale": True, "merged": True, "closed": False}
# What each function that decides by a record's state says of it in each, as in
# `test_release_lifecycle.py`.
READERS = {
    "run_records.record_state": (
        lambda root, kind, state, capsys, monkeypatch: _state(root, kind),
        {state: state for state in STATES}),
    "sdlc.record_said": (_said, {
        None: None, "proposed": "waiting on review: /sdlc:<kind> once it has merged",
        "stale": "waiting on review, and main has moved or its last push didn't finish: "
        "/sdlc:<kind> brings it up to date, or finishes it once merged",
        "merged": "merged: /sdlc:<kind> finishes it",
        "closed": "its pull request was closed: /sdlc:<kind> starts afresh",
    }),
    "closing._record_pr": (_ways, {
        None: ("_propose_record", "local"), "proposed": ("_wait_record", "_wait_record"),
        "stale": ("_refresh_record", "_refresh_record"),
        "merged": ("_finish_record", "_finish_record"),
        "closed": ("_propose_record", "local"),
    }),
    "closing._ask_record": (_checked, {
        None: (True, PROPOSING), "proposed": (False, []), "merged": (False, FINISHING),
        "stale": (False, ["commit", "push branch", "pull request"]), "closed": (True, PROPOSING),
    }),
    "closing._record_question": (_worded, {
        None: "<it>: commit", "proposed": "Go on", "stale": "Go on", "merged": "Finish <it>,",
        "closed": "<it>: delete",
    }),
    "closing._record_agreed": (_agreed, {
        None: (False, False), "proposed": (False, True), "stale": (False, True),
        "merged": (False, True), "closed": (False, False),
    }),
    "closing._conflicted": (_clashed, OPEN),
    "closing._remade_on_tip": (_nothing_left, OPEN),
}  # fmt: skip
# The two whose answer is one kind's alone.
OF_ONE_KIND = {
    "sdlc._setup_proposed": (_nudged, "setup", {**OPEN, "closed": True}),
    "closing._other_retrospective": (_beaten, "retro", OPEN),
}
# The functions that hand a record or its state on, deciding nothing by it, each why.
PASSES_ON = {
    "sdlc.record_proposals": "reads the records, whatever their state",
    "sdlc.cli_status": "puts `record_said()` in what `print_status()` shows",
    "sdlc.cmd_setup_commit": "goes the pull request's way while one is in flight, whatever its key",
    "sdlc.cmd_register_move": "as `cmd_setup_commit()`, and reads whether one left the checkout",
    "retro._retro_commit": "as `cmd_setup_commit()`",
    "closing._tell_record": "reads the state it leaves, for the report",
    "closing._save_record": "keeps the other kind's record beside it",
    "closing._forget_record": "keeps the other kind's record",
}
ASKED = {"record_proposals", "record_state", "record_said"}
MODULES = ("sdlc", "closing", "run_records", "board", "retro")


def of_a_record(fn: ast.AST) -> bool:
    """Whether a function of `closing.py` works on a `_RecordPr`, by its first argument's type: a
    `_ReleasePr` has the same two names."""
    args = getattr(fn, "args", None)
    first = args.args[0].annotation if args and args.args else None
    return getattr(first, "id", None) == "_RecordPr"


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads a record's state: it is or calls one of the readers `ASKED` names,
    or, on a `_RecordPr`, reads the state it works on (`r.stands`, `r.fresh`)."""
    if module not in MODULES:
        return False
    states = module == "closing" and of_a_record(fn) and any(
        isinstance(n, ast.Attribute) and n.attr in ("stands", "fresh")
        and isinstance(n.ctx, ast.Load) for n in ast.walk(fn)
    )  # fmt: skip
    return bool(lifecycles.called(fn) & ASKED or states or fn.name in ASKED)


@both
@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state(kind) -> None:
    """R8: a state declared and left out of a reader is named."""
    alone = {name: (ask, cells) for name, (ask, _, cells) in OF_ONE_KIND.items()}
    gone = lifecycles.missing_cells(TABLES[kind], {**READERS, **alone})
    assert not gone, "no cell for " + ", ".join(gone)


def _kept(root: Path) -> tuple[list[str], dict]:
    """The repo's own refs and the records: a fetch moves only `refs/remotes/`."""
    refs = pr._refs(root).splitlines()
    return [ref for ref in refs if not ref.startswith("refs/remotes/")], rec._record(root)


@both
@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(host, capsys, monkeypatch, kind, state) -> None:
    """R8: each reader, asked of a record in `state`, says its cell, and none of them writes."""
    root = host(kind, state)
    before = _kept(root)
    readers = {**READERS, **{n: (a, c) for n, (a, k, c) in OF_ONE_KIND.items() if k == kind}}
    wrong = lifecycles.wrong_cells(
        readers, state, lambda ask: ask(root, kind, state, capsys, monkeypatch)
    )
    assert not wrong, "\n".join(wrong)
    assert _kept(root) == before


@pytest.mark.portable
def test_no_reader_of_the_state_is_left_out() -> None:
    """R8: every function in the scripts that reads a record's state is listed, and none that no
    longer does. The finder is shown to catch a sample, and to leave a release's alone."""
    sample = (
        "def asked(home):\n    return record_proposals(home)\n"
        "def went(r: _RecordPr):\n    return r.stands == 'stale'\n"
        "def first(r: _RecordPr):\n    return r.fresh\n"
        "def other(r: _ReleasePr):\n    return r.fresh\n"
    )
    assert lifecycles.found_in("closing", sample, _reads) == {
        "closing.asked", "closing.went", "closing.first",
    }  # fmt: skip
    found = lifecycles.found_in_scripts(_reads)
    left = lifecycles.unlisted(found, READERS, OF_ONE_KIND, PASSES_ON)
    assert not left, "\n".join(left)
