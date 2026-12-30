"""A landed change's deploy (523): `run_records.DEPLOY_LIFECYCLE` declares its states, what moves it
from one to the next and which of them let another change close, and these hold the code to it with
the checks every lifecycle shares (`tests/lifecycles.py`). A state added there fails here until it
has its entry in `ENTRIES` and each reader in `READERS` its cell. `test_deploy.py` holds what each
command says and writes; this holds which state it leaves, and what each reader makes of one."""

from __future__ import annotations

import ast
import json
import os
import subprocess
from contextlib import contextmanager, suppress
from pathlib import Path

import intents
import lifecycles
import pytest
from factory_helpers import _git, factory, sdlc

LIFECYCLE = sdlc.run_records.DEPLOY_LIFECYCLE
STATES = lifecycles.states(LIFECYCLE)
AT = "2026-12-20T04:41:00+00:00"
MINE, OTHER, GONE = "001-mine", "009-other", "002-gone"
ENDED = {"command": "make deploy", "exit": 3, "line": "it broke", "at": AT, "started": AT}
# What the record holds in each state; `running` is a `deploying` entry whose lock is held.
ENTRIES = {
    None: None,
    "running": {"state": "deploying", "command": "make deploy", "at": AT},
    "deploying": {"state": "deploying", "command": "make deploy", "at": AT},
    "stopped": {"state": "stopped", **ENDED},
    "waiting": {"state": "waiting", **ENDED, "person_command": "./admin.sh"},
}
# Entries this plugin never writes: an earlier one's, and one with no state at all.
OLD = {"owed": {"state": "owed", "command": "./a"}, "unknown": {"command": "./a"}}
# The host's deploy, exiting as the test says in a file git never lists; 77 is a handover.
CONFIG = """\
[commands]
land_deploy = 'exit $(cat "$(git rev-parse --git-common-dir)/deploy-exit")'
land_deploy_handover = [77]
"""


@pytest.fixture(scope="module")
def made(tmp_path_factory) -> dict[str, Path]:
    """The repos every case copies: `shipped`, change 001 shipped and 002 dropped in their
    worktrees; and `landed`, the same with 001's close stopped before its deploy, its worktree
    still there, which a rerun finishes."""
    where = tmp_path_factory.mktemp("deploys")
    root = where / "shipped"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "config.toml").write_text(CONFIG, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    for slug in ("mine", "gone"):
        assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    mine, gone = (root / ".claude" / "worktrees" / name for name in (MINE, GONE))
    intent = intents.write(mine / ".sdlc" / "work" / MINE / "intent.md")
    text = intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1)
    intent.write_text(text, encoding="utf-8")
    assert sdlc.cmd_ship(root, "001") == 0
    _git(mine, "add", "-A")
    _git(mine, "commit", "-q", "-m", "ship it")
    with (gone / ".sdlc" / "work" / GONE / "intent.md").open("a", encoding="utf-8") as f:
        f.write("\n## Dropped\n\nNo.\n")
    assert sdlc.cmd_drop(gone, "002") == 0
    landed = lifecycles.copy_repo(root, where / "landed")
    with pytest.MonkeyPatch.context() as patched:
        patched.chdir(landed / ".claude" / "worktrees" / MINE)
        assert sdlc.closing.cmd_close(landed, "001", False) == 3
    return {"shipped": root, "landed": landed}


@contextmanager
def _lock(root: Path, change: str, held: bool = True):
    """The change's deploy lock, held as another close holds it, by a descriptor of its own."""
    if not held:
        yield
        return
    path = sdlc.git_common_dir(root) / sdlc.DEPLOY_LOCK.format(change)
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    assert sdlc._try_lock(fd)
    try:
        yield
    finally:
        os.close(fd)


@contextmanager
def _at(root: Path, change: str, state: str | None):
    """`change`'s deploy in `state` in the repo `root`, by a real record and a real lock."""
    assert state in {**ENTRIES, **OLD}, f"give {state!r} its entry in ENTRIES"
    with sdlc.closing._main_lock(root):
        entry = {**ENTRIES, **OLD}[state]
        assert sdlc._write_deploy_record(root, change, entry) is None
    with _lock(root, change, state == "running"):
        yield


def _state(root: Path, change: str) -> str | None:
    entry = sdlc.deploy_record(root).get(change)
    return sdlc.run_records.deploy_state(entry, sdlc.deploy_running(root, change))


def _out(capsys, fn, *args) -> tuple[int, dict]:
    capsys.readouterr()
    code = fn(*args)
    return code, json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- the declaration (R3, R4)


@pytest.mark.parametrize("state", STATES)
def test_the_state_is_read_from_the_record_and_the_lock(tmp_path, state) -> None:
    """R3: a deploy put in a declared state by its record and its lock reads as that state."""
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    with _at(tmp_path, OTHER, state):
        assert _state(tmp_path, OTHER) == state


@pytest.mark.portable
def test_an_entry_in_a_state_never_written_reads_as_its_own_word() -> None:
    """R3: an entry in a state the plugin doesn't write reads as its own word, its lock held or
    not, and one that names none is never no deploy."""
    read = sdlc.run_records.deploy_state
    for state, entry in OLD.items():
        assert state not in LIFECYCLE["states"]
        assert [read(entry, held) for held in (True, False)] == [state, state]


class Died(BaseException):
    """The close ending under its deploy: its lock goes with it, as when its process ends."""


def test_each_command_makes_its_declared_transitions_and_no_other(
    tmp_path, capsys, monkeypatch, made
) -> None:
    """R4: `close` and `deployed`, run on a change in each state, make the declared moves alone,
    each write of the record on the way read as well as the end; every declared move is seen."""
    trail: list = []
    write = sdlc._write_deploy_record

    def writing(home: Path, change: str, entry: dict | None) -> str | None:
        trail.append(_state(home, change))
        failed = write(home, change, entry)
        trail.append(_state(home, change))
        return failed

    def dies(*args) -> dict:
        raise Died

    # How each close goes: what its deploy exits, or what stops it.
    ways = {
        (None, "close"): ("0", "3", "77", "unlocked", "dies", "landed"),
        ("deploying", "close"): ("0", "3", "77", "started"),
    }

    def run(state: str | None, command: str, way) -> list[str | None]:
        first = state is None and command == "close" and way != "landed"
        name = f"{state}-{command}-{way}"
        root = lifecycles.copy_repo(made["shipped" if first else "landed"], tmp_path / name)
        exits = sdlc.git_common_dir(root) / "deploy-exit"
        exits.write_text(way if way in ("0", "3", "77") else "0", encoding="utf-8")
        trail.clear()
        with _at(root, MINE, state), monkeypatch.context() as patched:
            if way == "started":
                write(root, MINE, {**ENTRIES["deploying"], "started": AT})
            trail.append(_state(root, MINE))
            patched.setattr(sdlc, "_write_deploy_record", writing)
            patched.chdir(root)
            if way == "dies":
                patched.setattr(sdlc.closing, "_run_deploy", dies)
            if command == "deployed":
                sdlc.cmd_deployed(root, "001")
            else:
                with _lock(root, MINE, way == "unlocked"), suppress(Died):
                    sdlc.closing.cmd_close(root, "001", False)
            trail.append(_state(root, MINE))
        capsys.readouterr()
        return list(trail)

    wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
    assert not wrong, wrong


# ---------------------------------------------------------------- the readers (R5)


def _entry(state: str | None) -> dict:
    return ENTRIES[state] or {}


def _report(state: str | None) -> dict:
    """What close's report says of a deploy it left in `state`: a state of its own only once it
    ended (`stopped`, `waiting`); one it didn't run, none (`ran`)."""
    return dict(_entry(state)) if state in ("stopped", "waiting") else {"ran": False}


def _status(root: Path, state, capsys) -> list[str]:
    """The headings `status` shows the deploy's line under."""
    capsys.readouterr()
    assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
    said, under = [], ""
    for line in capsys.readouterr().out.splitlines():
        under = line.split(":")[0] if line.startswith("■") else under
        said += [under] if OTHER in line else []
    return said


def _rerun(root: Path, state, capsys) -> str | None:
    """What a rerun of the change's own close makes of it: why it runs nothing, or that it ran."""
    report: dict = {"done": []}
    c = sdlc.closing._Close(root, report, False, sdlc.load_config(root)[0], False, None)
    c.branch, c.deploy = OTHER, {"command": "true"}
    sdlc.closing._step_deploy(c)
    sdlc.closing._let_deploy_go(c)
    return report["deploy"].get("why") or report["deploy"]["state"]


def _refusals(root: Path, state, capsys) -> list[str]:
    c = sdlc.closing._Close(root, {}, False, {}, False, None)
    c.branch = MINE
    return [why.split("; no other change closes")[0] for why in sdlc.closing._open_deploys(c)]


def _deployed(root: Path, state, capsys) -> str:
    out = _out(capsys, sdlc.cmd_deployed, root, "009")[1]
    return "removed" if "removed" in out else out["refusals"][0]


def _loop(root: Path, state, capsys) -> str | None:
    stop = factory.train._deploy_stop(OTHER, "close", {"deploy": _report(state)})
    return stop and stop["reason"]


NOTHING = "its record holds no deploy to run"
RUNS = f"{OTHER}'s deploy is running since 04:41 UTC: make deploy"
CLOSE = f"{OTHER}'s close stopped before its deploy finished: rerun /sdlc:close 009"
STOP = (f"{OTHER}'s deploy stopped (exit 3): it broke; once you've done what it says, "
        "sdlc.py deployed 009")  # fmt: skip
HANDED = (f"{OTHER}'s deploy is waiting on you (exit 3): ./admin.sh; once you've done it, "
          "sdlc.py deployed 009")  # fmt: skip
# What each function that decides by a deploy's state says of it in each: the function, as
# `<module>.<name>`, how it is asked, and its answer by state.
READERS = {
    "run_records.deploy_state": (lambda root, state, capsys: _state(root, OTHER), {
        None: None, "running": "running", "deploying": "deploying", "stopped": "stopped",
        "waiting": "waiting",
    }),
    "sdlc.deploys_of": (
        lambda root, state, capsys: [(d["state"], d["running"]) for d in sdlc.deploys_of(root)], {
            None: [], "running": [("deploying", True)], "deploying": [("deploying", False)],
            "stopped": [("stopped", False)], "waiting": [("waiting", False)],
        }),
    "sdlc.deploy_line": (
        lambda root, state, capsys: state and sdlc.deploy_line(
            OTHER, _entry(state), running=state == "running"),
        {None: None, "running": RUNS, "deploying": CLOSE, "stopped": STOP, "waiting": HANDED}),
    "sdlc.print_status": (_status, {
        None: [], "running": ["■ Landing"], "deploying": ["■ Needs you"],
        "stopped": ["■ Needs you"], "waiting": ["■ Needs you"],
    }),
    "sdlc.cmd_deployed": (_deployed, {
        None: "'009' names no recorded deploy(s)",
        "running": f"{OTHER}'s deploy is running: its close holds its lock; run this once it ends",
        "deploying": "removed", "stopped": "removed", "waiting": "removed",
    }),
    "closing._open_deploys": (_refusals, {
        None: [], "running": [RUNS], "deploying": [CLOSE], "stopped": [STOP], "waiting": [HANDED],
    }),
    "closing._running": (
        lambda root, state, capsys: sdlc.closing._running(
            sdlc.closing._Close(root, {}, False, {}, False, None), OTHER, _entry(state)),
        {None: False, "running": True, "deploying": False, "stopped": False, "waiting": False}),
    "closing._step_deploy": (_rerun, {
        None: NOTHING, "running": "its deploy is running in another close", "deploying": "done",
        "stopped": NOTHING, "waiting": NOTHING,
    }),
    "train.deploy_said": (
        lambda root, state, capsys: state in ("stopped", "waiting") and factory.train.deploy_said(
            _report(state)),
        {None: False, "running": False, "deploying": False, "stopped": "stopped (exit 3): it broke",
         "waiting": "is waiting on you (exit 3): ./admin.sh"}),
    "train._deploy_stop": (_loop, {
        None: None, "running": None, "deploying": None,
        "stopped": f"{OTHER} landed, but its deploy stopped (exit 3): it broke",
        "waiting": f"{OTHER} landed, but its deploy is waiting on you (exit 3): ./admin.sh",
    }),
    "autopilot.deploy_stop": (
        lambda root, state, capsys: factory.autopilot.deploy_stop(
            [{"change": OTHER, **_report(state)}], [OTHER]),
        {None: None, "running": None, "deploying": None,
         "stopped": f"{OTHER}'s deploy stopped (exit 3): it broke",
         "waiting": f"{OTHER}'s deploy is waiting on you (exit 3): ./admin.sh"}),
}  # fmt: skip
# The functions that hand a deploy's state on, deciding nothing by it, each why.
PASSES_ON = {
    "sdlc._write_deploy_record": "the one writer: reads the record to keep its other entries",
    "sdlc.cli_status": "puts `deploys_of()` in what `print_status()` and `--json` show",
    "board.state": "puts `deploys_of()` in `/state.json`, for the page",
    "closing._close_refusals": "adds `_open_deploys()`'s refusals to close's",
    "closing._step_merge": "asks `_open_deploys()` again under the lock",
    "land_change._landing_refusals": "adds `_open_deploys()`'s refusals to a proposal's or a "
    "direct landing's",
    "land_change._land_direct": "asks `_open_deploys()` again under the lock",
    "land_change._step_take_direct": "asks `_open_deploys()` again under the lock",
    "land_change._direct_preview": "names the base branch's deploy command, never how one stands",
    "land_change._finish_direct": "compares the base branch's deploy command with the one the yes "
    "named, never a deploy's state",
    "land_change._make_proposal": "asks `_open_deploys()` again under the lock",
    "land_change._check_pr": "adds `_open_deploys()`'s refusals to `--check`'s",
    "land_change._finish": "adds `_open_deploys()`'s refusals to a merged change's",
    "land_change._step_take_base": "asks `_open_deploys()` again under the lock",
    "land_change._step_record_landing": "opens the merged change's own deploy, as `_step_merge()` "
    "does",
    "closing._commands": "takes the command from the base branch's plan, never how one stands",
    "land_change._question": "names that command in close's question",
    "land_change.cmd_pr_check": "says `deploy_line()` of each one still open",
    "landing.land_blocks": "says the base branch's deploy command, never how one stands",
    "train._run_steps": "hands each close's deploy to `_deploy_stop()` and the exit JSON",
    "autopilot.train_ran": "hands a train's `deploys` to `deploy_stop()`",
    "landing._approved": "compares the deploy command `close --check` names with the one the "
    "landing's yes named (555 R6), never a deploy's state",
}
ASKED = {
    "deploy_record", "deploy_running", "deploy_state", "deploys_of", "deploy_line", "_open_deploys",
}  # fmt: skip


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads a deploy's state: it calls one of the readers `ASKED` names, takes
    a `deploy` or `deploys` key, or is named for a deploy and takes a `state`."""
    keys = lifecycles.keys_read(fn)
    named = "deploy" in fn.name and "state" in keys
    return bool(lifecycles.called(fn) & ASKED or keys & {"deploy", "deploys"} or named)


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state() -> None:
    """R5: a state declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    assert not gone, "no cell for " + ", ".join(gone)


@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(tmp_path, capsys, state) -> None:
    """R5: each reader, asked of a deploy in `state`, says its cell."""

    def answer(ask):
        root = tmp_path / str(len(list(tmp_path.iterdir())))
        _git(tmp_path, "init", "-q", "-b", "main", str(root))
        with _at(root, OTHER, state):
            return ask(root, state, capsys)

    wrong = lifecycles.wrong_cells(READERS, state, answer)
    assert not wrong, wrong


@pytest.mark.portable
def test_no_reader_of_the_state_is_left_out() -> None:
    """R5: every function in the scripts that reads a deploy's state is listed, and none that no
    longer does. The finder is shown to catch a sample."""
    sample = (
        "def asked(home):\n    return deploy_record(home)\n"
        "def shown(a):\n    return a['deploys']\n"
        "def deploy_of(d):\n    return d.get('state')\n"
        "def other(d):\n    return d.get('state')\n"
    )
    assert lifecycles.found_in("m", sample, _reads) == {"m.asked", "m.shown", "m.deploy_of"}
    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    assert not left, left


# ---------------------------------------------------------------- the guard on a close (R6)


def _held(root: Path, ident: str, check: bool, capsys, monkeypatch) -> bool:
    """Whether `close` is refused for 009's deploy; for any other reason is a failure."""
    monkeypatch.chdir(root)
    out = _out(capsys, sdlc.closing.cmd_close, root, ident, check)[1]
    held = [why for why in out["refusals"] if "no other change closes until then" in why]
    assert out["refusals"] == held, out["refusals"]
    return bool(held)


def test_a_close_goes_ahead_only_in_the_states_the_table_lets_it(
    tmp_path, capsys, monkeypatch, made
) -> None:
    """R6: another change's deploy holds `close` and `close --check` in every state but those
    `closes` lists, one no state the table declares included; a dropped change is never held; and
    the table is what close reads, before the merge and again under the lock."""
    assert LIFECYCLE["closes"] == (None,)
    root = lifecycles.copy_repo(made["shipped"], tmp_path / "held")
    (sdlc.git_common_dir(root) / "deploy-exit").write_text("0", encoding="utf-8")
    for state in (*LIFECYCLE["states"], *OLD):
        with _at(root, OTHER, state):
            assert _held(root, "001", True, capsys, monkeypatch), state
            assert _held(root, "001", False, capsys, monkeypatch), state
            assert not _held(root, "002", True, capsys, monkeypatch), state
    with _at(root, OTHER, None):
        assert not _held(root, "001", True, capsys, monkeypatch)
    # A state added to the guard lets the close through, all the way.
    monkeypatch.setitem(LIFECYCLE, "closes", (None, "stopped"))
    with _at(root, OTHER, "stopped"):
        assert not _held(root, "001", True, capsys, monkeypatch)
        assert not _held(root, "001", False, capsys, monkeypatch)
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {MINE}"
