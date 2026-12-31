"""A change landing through a pull request (527): `run_records.PROPOSAL_LIFECYCLE` declares the
states of its proposal, what moves it from one to the next and which of them close brings up to
date or finishes, and these hold the code to it with the checks every lifecycle shares
(`tests/lifecycles.py`). A state added there fails here until it is built in `_host()` and each
reader in `READERS` has its cell. `test_pull_request.py` holds what each run of close says and
writes; this holds which state it leaves, and what each reader makes of one."""

from __future__ import annotations

import ast
from collections.abc import Callable
from contextlib import suppress
from pathlib import Path

import lifecycles
import pytest
import test_pull_request as pr

sdlc, closing = pr.sdlc, pr.sdlc.closing
land_change = pr.sdlc.land_change
LIFECYCLE = sdlc.run_records.PROPOSAL_LIFECYCLE
STATES = lifecycles.states(LIFECYCLE)
NAME = "001-thing"
fake = pr.fake  # its fake `gh`, whose state each case starts again


@pytest.fixture
def host(tmp_path, fake, capsys, monkeypatch) -> Callable[[str | None, str | None], Path]:
    """Build a repo of its own whose change 001 stands in a state, by a real proposal, a real push
    to its remote and what GitHub, the fake, says of the pull request."""

    def build(state: str | None, way: str | None = None) -> Path:
        where = tmp_path / f"{state}-{way}-{len(list(tmp_path.iterdir()))}"
        where.mkdir()
        bare = pr._bare(where)
        monkeypatch.setenv("FAKE_GH_REMOTE", str(bare))
        fake.set(prs=[], issues=[])
        root = pr._repo(where, DIRECT if "direct" in (state, way) else pr.PR)
        if state is None:
            pr._shipped(root)
            return root
        if state == "direct":
            # 682: the `Close` pushed to the base, and the finish stopped before its first step.
            pr._shipped(root)
            with monkeypatch.context() as m:
                m.setattr(land_change, "_finish_direct", _stopped)
                with suppress(Stepped):
                    _direct(root, capsys, monkeypatch)
            return root
        tree, _ = pr._proposed(root, capsys, monkeypatch)
        if way == "dropped":
            assert pr._dropped(root, tree, NAME, capsys)[0] == 0
        if state == "stale" and way == "again":
            (tree / "thing.txt").write_text("the change, better\n", encoding="utf-8")
            pr._git(tree, "commit", "-q", "-a", "-m", "more of it")
        elif state == "stale" and way == "fixup":
            pr._fixup(pr._teammate(where, bare), NAME, {"fix.txt": "x\n"}, "Fix it")
        elif state == "stale":
            pr._push_theirs(pr._teammate(where, bare), "main", {"theirs.txt": "x\n"}, "Theirs")
        elif state == "merged":
            pr._merge(where, bare, fake, NAME, "squash" if way in WRONG else "rebase")
        elif state == "closed":
            fake.pr(fake()["prs"][0]["number"], state="CLOSED")
        else:
            assert state == "proposed", f"build {state!r} here"
        return root

    return build


# How a merged change was merged when its record can't count it, and close run on it either way.
WRONG = ("squash", "unrecorded")
# A base branch whose qualifying account is offered a direct landing (682).
DIRECT = pr.PR + 'direct = "write"\n'


def _direct(root: Path, capsys, monkeypatch) -> tuple[int, dict]:
    """Close as the skill runs `yes, land it directly`: `--check`, then the run with its key."""
    _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    key = shown["direct"]["approves"]
    return pr._close(root, "001", capsys, monkeypatch, way="direct", approved=key)


def _stopped(c) -> int:
    raise Stepped


def _state(root: Path) -> str | None:
    """The change's state as close reads it: from its record, the tracker's answer now, and whether
    the remote's base and the change's own commit are the ones proposed (never the commit a drop
    adds, which proposes nothing), with nobody else's commit on its branch there."""
    entry = sdlc.proposals(root).get(NAME)
    if entry is None:
        return None
    if entry.get("direct"):  # no pull request to read (682)
        return sdlc.run_records.proposal_state(entry, None, False)
    number = entry.get("number")
    said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
    tree = root / ".claude" / "worktrees" / NAME
    dropped = tree.exists() and sdlc._stage(tree / ".sdlc" / "work" / NAME) == "dropped"
    at = sdlc._git(root, "rev-parse", f"{NAME}~1" if dropped else NAME)
    tip = pr._git(root, "ls-remote", "origin", "refs/heads/main").split()[0]
    there = pr._git(root, "ls-remote", "origin", f"refs/heads/{NAME}").split()
    ours = (entry["close"], entry.get("folded") or entry.get("pushed"))
    moved = (tip, at) != (entry["base"], entry["commit"]) or land_change._unfinished(entry)
    moved = moved or bool(there) and there[0] not in ours
    return sdlc.run_records.proposal_state(entry, said.get("state"), moved)


# ---------------------------------------------------------------- the reader and the moves


# Each state as `host()` builds it, and `stale` a second way: a teammate's fixup (533 R14).
BUILT = [*((state, None) for state in STATES), ("stale", "fixup")]


@pytest.mark.parametrize("state, way", BUILT)
def test_a_proposal_put_in_a_state_reads_as_it(host, capsys, monkeypatch, state, way) -> None:
    """R27: each declared state, built from a real record, remote and pull request, read here and
    by close."""
    root = host(state, way)
    assert _state(root) == state
    assert pr._close(root, "001", capsys, monkeypatch, check_only=True)[1]["state"] == state


@pytest.mark.parametrize(
    "entry, answer, moved, state",
    [
        (None, "open", False, None),
        ({"close": "a"}, None, True, None),
        ({"number": 1}, "open", False, "proposed"),
        ({"number": 1}, "open", True, "stale"),
        ({"number": 1}, "merged", True, "merged"),
        ({"number": 1}, "closed", False, "closed"),
        ({"number": 1}, "unknown", False, "proposed"),
        ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
        ({"number": 1, "seen": {"state": "closed"}}, None, False, "closed"),
        ({"number": 1, "seen": {"state": "merged"}}, "unknown", False, "merged"),
    ],
)
@pytest.mark.portable
def test_the_proposal_s_state(entry, answer, moved, state) -> None:
    """R27: the pure reader, over every state, a reopened PR and an answer that wasn't read."""
    assert sdlc.run_records.proposal_state(entry, answer, moved) == state


def test_close_makes_its_declared_moves_and_no_other(host, capsys, monkeypatch) -> None:
    """R27: close, run on a change in each state, shipped or dropped, makes the declared moves
    alone, each write of the record on the way read as well as the end; every declared one is
    seen. A run that is refused, or that only says how the pull request stands, moves nothing."""
    ways = {
        (None, "close"): (None, "direct"),
        ("proposed", "close"): ("shipped", "dropped"),
        ("stale", "close"): ("moved", "again", "fixup", "dropped"),
        ("merged", "close"): ("shipped", "dropped", *WRONG),
        ("closed", "close"): ("shipped", "dropped"),
    }
    save, trail = closing._save, []

    def saving(c, **more) -> str | None:
        failed = save(c, **more)
        trail.append(_state(c.main))
        return failed

    def run(state: str | None, command: str, way: str | None) -> list[str | None]:
        assert command == "close"
        root = host(state, way)
        trail[:] = [_state(root)]
        with monkeypatch.context() as m:
            m.setattr(closing, "_save", saving)
            if way == "fixup":  # nothing is folded without its yes
                assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
            elif way == "direct":
                assert _direct(root, capsys, monkeypatch)[0] == 0
            else:
                pr._close(root, "001", capsys, monkeypatch, unrecorded=way == "unrecorded")
        monkeypatch.chdir(lifecycles.ROOT)
        return [*trail, _state(root)]

    wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
    assert not wrong, wrong


# ---------------------------------------------------------------- what each state lets close do


class Stepped(Exception):
    """The step close went on to, stopped before it does anything."""


def _step(root: Path, state, capsys, monkeypatch) -> str | None:
    """The one of close's steps a run goes on to."""
    went: list[str] = []

    def stop(name: str) -> Callable:
        def stopped(c) -> int:
            went.append(name)
            raise Stepped

        return stopped

    with monkeypatch.context() as m, suppress(Stepped):
        for name in ("_propose", "_wait", "_finish", "_say_closed", "_resume_direct"):
            m.setattr(pr._owner(name), name, stop(name))
        pr._close(root, "001", capsys, monkeypatch)
    return went[0] if went else None


def test_close_goes_on_by_the_table_s_guards(host, capsys, monkeypatch) -> None:
    """R27: `refreshes` holds the states close pushes again from and `finishes` those it tidies up
    from, written out; a state added to either is taken there, so close holds no list of its
    own."""
    assert lifecycles.guards(LIFECYCLE) == {"refreshes": ("stale",), "finishes": ("merged",)}
    root = host("proposed")
    assert _step(root, "proposed", capsys, monkeypatch) == "_wait"
    for guard, step in (("refreshes", "_propose"), ("finishes", "_finish")):
        with monkeypatch.context() as m:
            m.setitem(LIFECYCLE, guard, (*LIFECYCLE[guard], "proposed"))
            assert _step(root, "proposed", capsys, monkeypatch) == step


# ---------------------------------------------------------------- the readers


def _said(root: Path, state, capsys, monkeypatch) -> str | None:
    """What `status` and the board say of it once close has seen it so."""
    entry = sdlc.proposals(root).get(NAME)
    if state in ("merged", "closed"):
        entry = {**entry, "seen": {**entry["seen"], "state": state}}
    said = sdlc.proposal_said(NAME, entry, 1 if state == "stale" else 0)
    return said and said["said"]


def _droppable(root: Path, state, capsys, monkeypatch) -> bool:
    return sdlc._undroppable(root, NAME) is None


def _by_record(root: Path, state, capsys, monkeypatch) -> bool:
    """Whether close still goes by a pull request once the key is back to `local`."""
    c = closing._close_target(root, root, "001", True, False)
    with monkeypatch.context() as m:
        m.setattr(sdlc, "_config_at", lambda *_: {"git": {"land": "local"}})
        return closing._through_pr(c)


def _checked(root: Path, state, capsys, monkeypatch) -> tuple[bool, list[str]]:
    """Whether `--check` asks, and the steps it says the run would take."""
    code, out = pr._close(root, "001", capsys, monkeypatch, check_only=True)
    assert code == 0, out
    return out["asks"], [s.removesuffix(" (--check)") for s in out["skipped"]]


def _covers(root: Path, state, capsys, monkeypatch) -> tuple[bool, bool]:
    """Whether the first yes covers a run on the change proposed, and on one shipped again."""
    c = closing._close_target(root, root, "001", True, False)
    c.entry, c.state = sdlc.proposals(root).get(NAME), state
    c.shown = {"deploy": None, "cleanup": None}
    return land_change._covered(c, True), land_change._covered(c, False)


def _withdrawn(root: Path, state, capsys, monkeypatch) -> tuple[bool, bool]:
    """For a dropped change: whether close goes on to record the drop, and whether it withdraws
    the pull request first."""
    c = closing._close_target(root, root, "001", False, False)
    c.kind, c.entry, asked, went = "dropped", sdlc.proposals(root).get(NAME), [], []
    found = sdlc.tracker(root, c.cfg)
    withdrawn = {"error": None, "number": (c.entry or {}).get("number")}
    with monkeypatch.context() as m:
        m.setattr(found, "propose", lambda ask: asked.append(ask) or withdrawn)
        m.setattr(sdlc, "tracker", lambda *_: found)
        m.setattr(closing, "_checkout_refusals", lambda c: False)
        m.setattr(closing, "_close_here", lambda c: went.append(c) or 0)
        land_change._close_dropped(c)
    return bool(went), any("withdraw" in ask for ask in asked)


def _moving(root: Path, state, capsys, monkeypatch) -> bool:
    """Whether the preview says that the run moves the base branch, the remote's being ahead."""
    c = closing._close_target(root, root, "001", True, False)
    c.state, c.tip, c.remote = state, "0" * 40, "origin"
    return any("moves to origin's" in line for line in land_change._base_moves(c))


def _told_landed(root: Path, state, capsys, monkeypatch) -> bool:
    """Whether the tracker is told the change's `Close` commit is on the remote already."""
    c = closing._close_target(root, root, "001", True, False)
    c.sha, c.state, told = "a", state, []
    found = sdlc.tracker(root, c.cfg)
    with monkeypatch.context() as m:
        m.setattr(found, "archive", lambda change: told.append(change) or ("issue", None))
        m.setattr(sdlc, "tracker", lambda *_: found)
        assert closing._step_archive(c) is None
    return told[0]["pull_request"]


def _card(root: Path, state, capsys, monkeypatch) -> str:
    """The board's next step for the change, given what `proposal_said()` says of it."""
    said = _said(root, state, capsys, monkeypatch)
    card = {"id": "001", "stage": "shipped", "tier": 1, "problems": [], "change": NAME}
    return pr.board.next_action(card | {"proposal": said and {"said": said, "url": None}})


def _line(root: Path, state, capsys, monkeypatch) -> str:
    """Its line under `status`'s changes to close."""
    said = _said(root, state, capsys, monkeypatch)
    rec = {"id": "001", "slug": "thing", "kind": "shipped"}
    line = sdlc._close_line(rec | {"proposal": said and {"said": said, "url": None}}, {})
    return line.partition("→ ")[2]


SAID = {
    None: None, "proposed": "waiting on review: /sdlc:close 001 once it has merged",
    "stale": "waiting on review, behind by 1: /sdlc:close 001 brings it up to date",
    "merged": "merged: /sdlc:close 001 finishes it",
    "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
    "direct": "landing directly: /sdlc:close 001 finishes it",
}  # fmt: skip
PROPOSING = ["commit", "push branch", "pull request"]
FINISHING = [
    "merge", "verify", "archive", "record landing", "remove worktree", "delete branch",
]  # fmt: skip
# What each function that decides by a proposal's state says of it in each: the function, as
# `<module>.<name>`, how it is asked, and its answer by state.
READERS = {
    "run_records.proposal_state": (
        lambda root, state, capsys, monkeypatch: _state(root),
        {state: state for state in (None, "proposed", "stale", "merged", "closed", "direct")}),
    "sdlc.proposal_said": (_said, SAID),
    "sdlc._close_line": (_line, SAID | {None: "/sdlc:close 001"}),
    "board.next_action": (_card, SAID | {None: "/sdlc:close 001"}),
    "sdlc._undroppable": (_droppable, {
        None: False, "proposed": True, "stale": True, "merged": False, "closed": True,
        "direct": False,
    }),
    "closing._through_pr": (_by_record, {
        None: False, "proposed": True, "stale": True, "merged": True, "closed": True,
        "direct": True,
    }),
    "land_change._close_pr": (_step, {
        None: "_propose", "proposed": "_wait", "stale": "_propose", "merged": "_finish",
        "closed": "_say_closed", "direct": "_resume_direct",
    }),
    "land_change._check_pr": (_checked, {
        None: (True, PROPOSING), "proposed": (False, []), "stale": (False, PROPOSING),
        "merged": (False, FINISHING), "closed": (False, []), "direct": (False, FINISHING),
    }),
    "land_change._covered": (_covers, {
        None: (False, False), "proposed": (True, True), "stale": (True, False),
        "merged": (True, True), "closed": (True, True), "direct": (False, False),
    }),
    # Whether the drop goes on, and withdraws first: one with no record may still have one open.
    # One landing directly is no drop (682).
    "land_change._close_dropped": (_withdrawn, {
        None: (True, True), "proposed": (True, True), "stale": (True, True),
        "merged": (False, False), "closed": (True, False), "direct": (False, False),
    }),
    "land_change._base_moves": (_moving, {
        None: True, "proposed": False, "stale": True, "merged": True, "closed": True,
        "direct": True,
    }),
    "closing._step_archive": (_told_landed, {
        None: False, "proposed": False, "stale": False, "merged": True, "closed": False,
        "direct": True,
    }),
}  # fmt: skip
# The functions that hand a proposal on, or write one, deciding nothing by its state, each why.
PASSES_ON = {
    "sdlc.cli_status": "puts `proposal_said()` in what `print_status()` and `--json` show",
    "sdlc.cmd_drop": "says `_undroppable()`'s refusal, and names the pull request of one it lets",
    "board._entry": "puts `proposal_said()` in `/state.json`, for `next_action()` and the page",
    "pr_reading.asked": "names each change whose pull request has a number, for GitHub to be asked",
    "pr_reading.for_status": "keeps each cached reading of a change the record still names (784)",
    "closing.cmd_close": "sends a change to `_close_pr()` or `_close_here()` by `_through_pr()`",
    "closing._save": "the one writer: reads the record to keep its other entries",
    "run_records.release_state": "a release's (534), held by `test_release_lifecycle.py`",
    "run_records.record_state": "a record's (554), held by `test_record_lifecycle.py`",
    "closing._forget_proposal": "takes the entry out, whatever its state, and keeps the others",
    # 535: `checkout`, on a machine that didn't propose the change.
    "closing.adopt_proposal": "writes the entry of a proposal made elsewhere, and puts one back",
    "sdlc._elsewhere_proposal": "keeps an entry already at the remote's tip, by its `pushed` alone",
}
ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads a proposal's state: it calls one of the readers `ASKED` names,
    takes a `proposal` key, or, in close, reads the state it works on (`c.state`)."""
    states = module in ("closing", "land_change") and any(
        isinstance(n, ast.Attribute) and n.attr == "state" and isinstance(n.ctx, ast.Load)
        for n in ast.walk(fn)
    )
    return bool(
        lifecycles.called(fn) & ASKED or "proposal" in lifecycles.keys_read(fn)
        or states or fn.name in ("proposal_state", "proposal_said")
    )  # fmt: skip


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state() -> None:
    """R27: a state declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    assert not gone, "no cell for " + ", ".join(gone)


def _kept(root: Path) -> tuple[list[str], dict]:
    """The repo's own refs and the record: a fetch moves only `refs/remotes/`."""
    refs = pr._refs(root).splitlines()
    return [ref for ref in refs if not ref.startswith("refs/remotes/")], pr._record(root)


@pytest.mark.parametrize("state, way", BUILT)
def test_every_reader_says_what_its_cell_does(host, capsys, monkeypatch, state, way) -> None:
    """R27: each reader, asked of a proposal in `state`, says its cell, and none of them writes. A
    fixup's `stale` reads as any other's, but that `--check` asks and names the fold (533)."""
    root = host(state, way)
    before, readers = _kept(root), dict(READERS)
    if way == "fixup":
        readers["land_change._check_pr"] = (_checked, {"stale": (True, ["fold", *PROPOSING])})
    wrong = lifecycles.wrong_cells(
        readers, state, lambda ask: ask(root, state, capsys, monkeypatch)
    )
    assert not wrong, "\n".join(wrong)
    assert _kept(root) == before


@pytest.mark.portable
def test_no_reader_of_the_state_is_left_out() -> None:
    """R27: every function in the scripts that reads a proposal's state is listed, and none that no
    longer does. The finder is shown to catch a sample."""
    sample = (
        "def asked(home):\n    return proposals(home)\n"
        "def shown(rec):\n    return rec['proposal']\n"
        "def went(c):\n    return c.state == 'stale'\n"
        "def other(d):\n    return d.get('state')\n"
    )
    assert lifecycles.found_in("closing", sample, _reads) == {
        "closing.asked", "closing.shown", "closing.went",
    }  # fmt: skip
    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    assert not left, "\n".join(left)
