"""A release landing through a pull request (534): `run_records.RELEASE_LIFECYCLE` declares its
states, what moves it from one to the next and which of them release proposes, brings up to date
or finishes, and these hold the code to it with the checks every lifecycle shares
(`tests/lifecycles.py`). A state added there fails here until it is built in `host()` and each
reader in `READERS` has its cell. `test_release_pull_request.py` holds what each run says and
writes; this holds which state it leaves, and what each reader makes of one."""

from __future__ import annotations

import ast
import re
from collections.abc import Callable
from contextlib import suppress
from pathlib import Path

import lifecycles
import pytest
import test_pull_request as pr
import test_release_pull_request as rp

sdlc, closing, land_release = pr.sdlc, pr.sdlc.closing, pr.sdlc.land_release
LIFECYCLE = sdlc.run_records.RELEASE_LIFECYCLE
STATES = lifecycles.states(LIFECYCLE)
fake = pr.fake  # its fake `gh`, whose state each case starts again


@pytest.fixture
def host(tmp_path, fake, capsys, monkeypatch) -> Callable[..., Path]:
    """Build a repo of its own whose release stands in a state, by a real proposal, a real push to
    its remote and what GitHub, the fake, says of the pull request."""

    def build(state: str | None, way: str | None = None) -> Path:
        where = tmp_path / f"{state}-{way}-{len(list(tmp_path.iterdir()))}"
        where.mkdir()
        bare = pr._bare(where)
        monkeypatch.setenv("FAKE_GH_REMOTE", str(bare))
        fake.set(prs=[], issues=[])
        root = rp._repo(where)
        if state is None:
            return root
        assert rp._release(root, capsys)[0] == 0
        if state == "stale":
            rp._register(root)
        elif state == "merged":
            pr._merge(where, bare, fake, rp.BRANCH, "squash" if way == "squash" else "rebase")
        elif state == "closed":
            rp._shut(fake)
        else:
            assert state == "proposed", f"build {state!r} here"
        return root

    return build


def _state(root: Path) -> str | None:
    """The release's state as release reads it: from its record, the tracker's answer now, and
    whether the remote's base is still the one proposed on and the last run finished."""
    entry = sdlc.release_proposal(root)
    if entry is None:
        return None
    number = entry.get("number")
    said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
    tip = pr._git(root, "ls-remote", "origin", "refs/heads/main").split()[0]
    moved = tip != entry["base"] or sdlc.release_unfinished(entry)
    return sdlc.run_records.release_state(entry, said.get("state"), moved)


# ---------------------------------------------------------------- the reader and the moves


@pytest.mark.parametrize("state", STATES)
def test_a_release_put_in_a_state_reads_as_it(host, state) -> None:
    """R20: each declared state, built from a real record, remote and pull request."""
    assert _state(host(state)) == state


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
def test_the_release_s_state(entry, answer, moved, state) -> None:
    """R20: the pure reader, over every state, a reopened pull request and an unread answer."""
    assert sdlc.run_records.release_state(entry, answer, moved) == state


def test_release_makes_its_declared_moves_and_no_other(host, capsys, monkeypatch) -> None:
    """R20: release, run in each state, makes the declared moves alone, each write of the record on
    the way read as well as the end; every declared one is seen. A run that is refused, or that
    only says how the pull request stands, moves nothing."""
    ways = {
        ("proposed", "release"): (None, "version"),
        ("merged", "release"): ("rebase", "squash"),
        ("closed", "release"): ("again", "local"),
    }
    save, trail = land_release._save_release, []

    def saving(r, **more) -> str | None:
        failed = save(r, **more)
        trail.append(_state(r.main))
        return failed

    def run(state: str | None, command: str, way: str | None) -> list[str | None]:
        assert command == "release"
        root = host(state, way)
        flags = {"version": "0.6.0"} if way == "version" else {}
        if flags:
            flags["approved"] = rp._check(root, capsys, **flags)["approves"]
        trail[:] = [_state(root)]
        with monkeypatch.context() as m:
            m.setattr(land_release, "_save_release", saving)
            if way == "local":
                m.setattr(sdlc, "_base_land", lambda *_: "local")
            rp._release(root, capsys, **flags)
        return [*trail, _state(root)]

    wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
    assert not wrong, wrong


# ---------------------------------------------------------------- what each state lets release do


class Stepped(Exception):
    """The step release went on to, stopped before it does anything."""


def _step(root: Path, capsys, monkeypatch, land: str = "pr") -> str | None:
    """The one of release's steps a run goes on to; `local` is a release made here."""
    went: list[str] = []

    def stop(name: str) -> Callable:
        def stopped(*_) -> int:
            went.append(name)
            raise Stepped

        return stopped

    with monkeypatch.context() as m, suppress(Stepped):
        for name in ("_propose_release", "_wait_release", "_finish_release"):
            m.setattr(land_release, name, stop(name))
        m.setattr(sdlc, "_release_edits", stop("local"))
        m.setattr(sdlc, "_base_land", lambda *_: land)
        m.setattr(land_release, "_save_release", lambda r, **more: None)
        rp._release(root, capsys)
    return went[0] if went else None


def test_release_goes_on_by_the_table_s_guards(host, capsys, monkeypatch) -> None:
    """R20: `begins` holds the states a release is proposed from, `refreshes` those it is made again
    from and `finishes` those it is tagged from, written out; a state added to one is taken there,
    so release holds no list of its own."""
    assert lifecycles.guards(LIFECYCLE) == {
        "begins": (None, "closed"), "refreshes": ("stale",), "finishes": ("merged",),
    }  # fmt: skip
    root = host("proposed")
    assert _step(root, capsys, monkeypatch) == "_wait_release"
    for guard, step in (("begins", "_propose_release"), ("refreshes", "_propose_release"),
                        ("finishes", "_finish_release")):  # fmt: skip
        with monkeypatch.context() as m:
            m.setitem(LIFECYCLE, guard, (*LIFECYCLE[guard], "proposed"))
            assert _step(root, capsys, monkeypatch) == step, guard


# ---------------------------------------------------------------- the readers


def _said(root: Path, state, capsys, monkeypatch) -> str | None:
    """What `status` says of it once release has seen it so."""
    entry = sdlc.release_proposal(root)
    if state in ("merged", "closed"):
        entry = {**entry, "seen": {**entry["seen"], "state": state}}
    with monkeypatch.context() as m:
        m.setattr(sdlc, "release_proposal", lambda _: entry)
        said = sdlc.release_said(root, "main")
    return said and said["said"]


def _ways(root: Path, state, capsys, monkeypatch) -> tuple[str | None, str | None]:
    """The step a run goes on to with the key at `pr`, and with it back at `local`."""
    return _step(root, capsys, monkeypatch), _step(root, capsys, monkeypatch, "local")


def _asked_by_record(root: Path, state, capsys, monkeypatch) -> bool:
    """Whether a run with the key at `local` still asks the pull request's ending first."""
    went: list[int] = []
    with monkeypatch.context() as m, suppress(Stepped):
        m.setattr(sdlc, "_base_land", lambda *_: "local")
        m.setattr(land_release, "_release_pr", lambda *_: went.append(1) or 0)
        m.setattr(sdlc, "_release_edits", lambda *_: (_ for _ in ()).throw(Stepped))
        sdlc.cmd_release(root)
    return bool(went)


def _checked(root: Path, state, capsys, monkeypatch) -> tuple[bool, list[str]]:
    """Whether `--check` asks, and the steps it says the run would take."""
    out = rp._check(root, capsys)
    return out["asks"], [s.removesuffix(" (--check)") for s in out["skipped"]]


def _worded(root: Path, state, capsys, monkeypatch) -> str:
    """How the question opens for a run whose plan no yes has named."""
    entry = sdlc.release_proposal(root)
    entry = entry and {**entry, "approved": "another"}
    with monkeypatch.context() as m:
        m.setattr(sdlc, "release_proposal", lambda _: entry)
        question = rp._check(root, capsys)["question"]
    return re.sub(r"#\d+", "#N", " ".join(question.split()[:4]))


def _agreed(root: Path, state, capsys, monkeypatch) -> tuple[bool, bool]:
    """Whether a run with no `--approved` goes ahead on another plan than the one recorded, and on
    that one."""
    r = land_release._ReleasePr(root, sdlc.load_config(root)[0], "pr", False, None)
    r.stands, r.key = state, "another"
    other = land_release._release_agreed(r)
    if r.entry:
        r.entry = {**r.entry, "approved": r.key}
    return other, land_release._release_agreed(r)


def _begun(root: Path, state, capsys, monkeypatch) -> bool | None:
    """Whether making the commit starts the record again, its pull request's number gone; None when
    the run makes none."""
    entry, went = sdlc.release_proposal(root), []
    if state == "closed":  # its commit would be the one already made
        entry = {**entry, "approved": "another"}
    with monkeypatch.context() as m:
        m.setattr(sdlc, "release_proposal", lambda _: entry)
        m.setattr(land_release, "_save_release", lambda r, **more: None)
        m.setattr(land_release, "_finish_release", lambda r: closing._emit(r.report, 0))
        m.setattr(
            land_release, "_make_release", lambda r, e, begun: went.append(bool(begun)) or "no"
        )
        rp._release(root, capsys)
    return went[0] if went else None


PROPOSING = ["version files", "commit", "push branch", "pull request"]
FINISHING = ["fast-forward", "tag", "push", "delete branch"]
AGAIN = "Release 0.5.0 again, in"
# What each function that decides by a release's state says of it in each, as in
# `test_proposal_lifecycle.py`.
READERS = {
    "run_records.release_state": (
        lambda root, state, capsys, monkeypatch: _state(root),
        {state: state for state in (None, "proposed", "stale", "merged", "closed")}),
    "sdlc.release_said": (_said, {
        None: None, "proposed": "waiting on review: /sdlc:release once it has merged",
        "stale": "waiting on review, and main has moved or its last push didn't finish: "
        "/sdlc:release brings it up to date, or tags it once merged",
        "merged": "merged: /sdlc:release finishes it",
        "closed": "its pull request was closed: /sdlc:release starts it afresh",
    }),
    "sdlc.cmd_release": (_asked_by_record, {
        None: False, "proposed": True, "stale": True, "merged": True, "closed": True,
    }),
    "land_release._release_pr": (_ways, {
        None: ("_propose_release", "local"), "proposed": ("_wait_release", "_wait_release"),
        "stale": ("_propose_release", "_propose_release"),
        "merged": ("_finish_release", "_finish_release"),
        "closed": ("_propose_release", "local"),
    }),
    "land_release._ask_release": (_checked, {
        None: (True, PROPOSING), "proposed": (False, []), "stale": (False, PROPOSING),
        "merged": (False, FINISHING), "closed": (True, PROPOSING[2:]),
    }),
    "land_release._release_question": (_worded, {
        None: "Release 0.5.0: set it", "proposed": AGAIN, "stale": AGAIN,
        "merged": "Finish Release 0.5.0, merged", "closed": "#N was closed without",
    }),
    "land_release._release_agreed": (_agreed, {
        None: (True, True), "proposed": (False, True), "stale": (False, True),
        "merged": (False, True), "closed": (True, True),
    }),
    "land_release._propose_release": (_begun, {
        None: True, "proposed": None, "stale": False, "merged": None, "closed": True,
    }),
}  # fmt: skip
# The functions that hand a release's record or state on, deciding nothing by it, each why.
PASSES_ON = {
    "sdlc.release_proposal": "reads the record, whatever its state",
    "sdlc.cli_status": "puts `release_said()` in what `print_status()` shows",
    "sdlc.cmd_unreleased": "puts `release_said()` in its JSON, for the release skill",
    "land_release._tell_release": "reads the state it leaves, for the report",
}
ASKED = {"release_proposal", "release_state", "release_said"}


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads a release's state: it is or calls one of the readers `ASKED` names,
    or, in close or a release's landing (`land_release.py`), reads the state it works on
    (`r.stands`, `r.fresh`); a record's (`land_record.py`) has the same names. The factory's
    `release_state()` is a hold's."""
    if module not in ("sdlc", "closing", "land_release", "run_records", "board", "retro"):
        return False
    states = module in ("closing", "land_release") and any(
        isinstance(n, ast.Attribute) and n.attr in ("stands", "fresh")
        and isinstance(n.ctx, ast.Load) for n in ast.walk(fn)
    )  # fmt: skip
    return bool(lifecycles.called(fn) & ASKED or states or fn.name in ASKED)


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state() -> None:
    """R20: a state declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    assert not gone, "no cell for " + ", ".join(gone)


def _kept(root: Path) -> tuple[list[str], dict | None]:
    """The repo's own refs and the record: a fetch moves only `refs/remotes/`."""
    refs = pr._refs(root).splitlines()
    return [ref for ref in refs if not ref.startswith("refs/remotes/")], rp._record(root)


@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(host, capsys, monkeypatch, state) -> None:
    """R20: each reader, asked of a release in `state`, says its cell, and none of them writes."""
    root = host(state)
    before = _kept(root)
    wrong = lifecycles.wrong_cells(
        READERS, state, lambda ask: ask(root, state, capsys, monkeypatch)
    )
    assert not wrong, "\n".join(wrong)
    assert _kept(root) == before


@pytest.mark.portable
def test_no_reader_of_the_state_is_left_out() -> None:
    """R20: every function in the scripts that reads a release's state is listed, and none that no
    longer does. The finder is shown to catch a sample."""
    sample = (
        "def asked(home):\n    return release_proposal(home)\n"
        "def went(r):\n    return r.stands == 'stale'\n"
        "def first(r):\n    return r.fresh\n"
        "def other(r):\n    return r.state\n"
    )
    assert lifecycles.found_in("land_release", sample, _reads) == {
        "land_release.asked", "land_release.went", "land_release.first",
    }  # fmt: skip
    assert lifecycles.found_in("land_record", sample, _reads) == set(), "a record's"
    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    assert not left, "\n".join(left)
