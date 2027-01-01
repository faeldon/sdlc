"""The landing train's lifecycle and each of its changes' (523): `run_records.TRAIN_LIFECYCLE` and
`MEMBER_LIFECYCLE` declare their states, what moves them, when a second train may begin and when a
build may start on a change in one, and these hold the code to them with the checks every lifecycle
shares (`tests/lifecycles.py`). A state added there fails here until it has its fixture and each
reader its cell. `test_train.py` and the train's other test files hold what a train does; this
holds which state each command leaves and what each reader makes of one."""

from __future__ import annotations

import ast
import json
import os
import shutil
from collections.abc import Callable
from contextlib import contextmanager
from pathlib import Path

import in_process
import lifecycles
import pytest
from factory_helpers import (
    NAME,
    _change,
    _commit_on_main,
    _escalated,
    _files,
    _gate_config,
    _git,
    factory,
    sdlc,
)
from test_factory_gate import _behind
from train_driver import _run, asked_about, drive_train, file_ruling
from train_helpers import _three

records = factory.run_records
TRAIN, MEMBER = records.TRAIN_LIFECYCLE, records.MEMBER_LIFECYCLE
MINE, NEXT = "001-aa", "002-bb"
# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")
board = sdlc._load_board()


@pytest.fixture(autouse=True)
def _in_process(monkeypatch, as_the_person) -> None:
    in_process.in_process(monkeypatch, factory, sdlc)


@pytest.fixture(scope="module")
def made(tmp_path_factory) -> dict[str, Path]:
    """The repos every case copies: `ready`, two changes ready to land and no train; and `begun`,
    a train begun over both."""
    where = tmp_path_factory.mktemp("trains")
    ready = _three(where, n=2)[0]
    begun = lifecycles.copy_repo(ready, where / "begun")
    # A module fixture runs before `as_the_person`, so it clears the agent's session itself.
    with pytest.MonkeyPatch.context() as patched:
        patched.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
        assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
    return {"ready": ready, "begun": begun}


@contextmanager
def _lock(root: Path, held: bool = True):
    """The train's run lock, held as a loop holds it, by a descriptor of its own."""
    if not held:
        yield
        return
    fd = os.open(factory._slot_dir(root) / records.TRAIN_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    assert factory._try_lock(fd)
    try:
        yield
    finally:
        os.close(fd)


def _edit(root: Path, **entries: dict) -> None:
    """The state file of the train under way in `root` with each change's entry updated, by the
    change's slug; `_train` updates the train's own."""
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.update(entries.pop("_train", {}))
    for name, entry in state["changes"].items():
        entry.update(entries.get(name.split("-")[-1], {}))
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


# What a member's entry holds in each state it is in a train in.
ENTRY = {
    "live": {}, "landed": {"landed": "0" * 40}, "ejected": {"ejected": "its gate is red"},
    "proposed": {"proposed": {"number": 7, "url": "https://github.com/o/r/pull/7", "commits": 1}},
}  # fmt: skip


def _train_state(root: Path) -> str | None:
    return records.train_state(factory.read_train(root), factory.train.train_running(root))


def _member_state(root: Path) -> str | None:
    return records.member_state(factory.read_train(root), MINE)


# ---------------------------------------------------------------- the declaration (R7, R8)


@pytest.mark.parametrize("state", lifecycles.states(TRAIN))
def test_the_trains_state_is_read_from_its_file_and_its_lock(tmp_path, capsys, made, state) -> None:
    """R7: a train put in a declared state by a real state file and a real lock reads as that
    state; a loop that removed the train and holds its lock still is no train, and no other begins
    until it lets go."""
    root = lifecycles.copy_repo(made["begun" if state else "ready"], tmp_path / "host")
    with _lock(root, state == "running"):
        assert _train_state(root) == state
    if state is None:
        with _lock(root):
            assert _train_state(root) is None
            code, out = _run(capsys, _command(root, "train --begin"))
            assert code == 1 and "train --run is under way" in out["refusals"][0], out
            assert factory.read_train(root) is None


@pytest.mark.parametrize("state", lifecycles.states(MEMBER))
def test_a_changes_state_is_read_from_the_trains_file(tmp_path, made, state) -> None:
    """R7: a change put in a declared state in a real state file reads as that state."""
    root = lifecycles.copy_repo(made["begun"], tmp_path / "host")
    if state is None:
        assert records.member_state(factory.read_train(root), "009-other") is None
        factory.train.train_path(root).unlink()
    else:
        _edit(root, aa=ENTRY[state])
    assert _member_state(root) == state


def _went(root: Path, monkeypatch, read: Callable, act: Callable) -> list[str | None]:
    """The trail of states `read(root)` gives as `act()` runs: before it, as `--run`'s loop takes
    its lock and as it ends, and after. A begin's own writes on the way are no train yet."""
    trail = [read(root)]
    loop = factory.train._run_loop

    def looping(main: Path) -> int:
        trail.append(read(root))
        code = loop(main)
        trail.append(read(root))
        return code

    with monkeypatch.context() as patched:
        patched.setattr(factory.train, "_run_loop", looping)
        act()
    return [*trail, read(root)]


def _command(root: Path, command: str) -> Callable[[], int]:
    """`command` as typed on change 001, or over both changes for `--begin`."""
    name, *flags = command.split()
    if name == "land":
        tree = root / ".claude" / "worktrees" / MINE
        return lambda: factory.landing.cmd_land_close(tree, "001")
    given = {
        "--begin": {"begin": ["001", "002"], "by": "auto"}, "--eject": {"eject": "001"},
        "--stop": {"stop": True}, "--run": {"run": True}, "--cancel": {"cancel": True},
    }  # fmt: skip
    return lambda: factory.train.cmd_train(root, **(given[flags[0]] if flags else {}))


GONE = {"aa": ENTRY["ejected"], "bb": ENTRY["ejected"]}


def test_each_command_makes_the_trains_declared_moves_and_no_other(
    tmp_path, monkeypatch, capsys, made
) -> None:
    """R8: each command, run on a train in each state, makes the declared moves alone, read
    as the loop takes and leaves its lock; `--cancel`'s move is the loop's end."""
    # A train with nothing left is done; one whose base moved too often stops the loop.
    ways = {
        ("under way", "train"): ("next", "nothing left"),
        ("under way", "train --run"): ("stops", "nothing left"),
        ("running", "train --cancel"): ("held", "its loop"),
    }

    def cancelled(root: Path, patched) -> Callable[[], int]:
        """A loop whose first step runs `--cancel`: the trail from there to the loop's end."""
        step = {"next": "stack", "change": MINE, "worktree": str(root), "onto": "x", "by": "auto"}

        def one(main: Path, argv: list[str], cwd: Path) -> tuple:
            trails.append(_train_state(root))
            assert factory.train.cmd_train(root, cancel=True) == 0
            return 0, step, ""

        patched.setattr(factory.train, "_run_one", one)
        patched.setattr(factory.train, "_run_group", lambda main, group: [
            {"argv": argv, "code": 0, "said": "", "out": {}} for argv, _ in group
        ])  # fmt: skip
        return lambda: factory.train.cmd_train(root, run=True)

    trails: list = []

    def run(state: str | None, command: str, way) -> list[str | None]:
        root = tmp_path / f"{state}-{command}-{way}"
        lifecycles.copy_repo(made["begun" if state else "ready"], root)
        if way == "nothing left":
            _edit(root, **GONE)
        if way == "stops":
            _edit(root, _train={"moves": 99})
        if way == "its loop":
            trails.clear()
            with monkeypatch.context() as patched:
                trail = _went(root, patched, _train_state, cancelled(root, patched))
            return [*trails, *trail[-2:]]
        with _lock(root, state == "running"):
            return _went(root, monkeypatch, _train_state, _command(root, command))

    wrong = lifecycles.wrong_moves(TRAIN, run, ways)
    capsys.readouterr()
    assert not wrong, wrong


def test_each_command_makes_a_changes_declared_moves_and_no_other(
    tmp_path, monkeypatch, capsys, made
) -> None:
    """R8: each command, run on a train whose change is in each state, makes the change's declared
    moves alone; `land --close` runs on one the train has brought to its close."""
    ways = {
        (None, "train --begin"): ("ready", "refused", "conflict"),
        # 604 R14: the marshal adds it, or, added, it leaves at its commit.
        (None, "train"): (None, "joins"),
        ("live", "train"): (None, "leaves"),
        ("landed", "train"): ("next", "nothing left"),
        ("ejected", "train"): ("next", "nothing left"),
        ("live", "land --close"): ("here", "pr"),
        # 708 R8: a named check red on its open pull request puts it back in line.
        ("proposed", "land --close"): ("waits", "merged", "red"),
    }

    def run(state: str | None, command: str, way) -> list[str | None]:
        root = tmp_path / f"{state}-{command}-{way}"
        begins = state is None and command == "train --begin"
        lifecycles.copy_repo(made["ready" if begins else "begun"], root)
        with monkeypatch.context() as patched:
            if way in ("refused", "conflict"):
                # Both far behind the base, and the first's move refused: left out, or, a conflict
                # git can't settle, kept for its first stack (580).
                patched.setattr(factory.landing, "_behind_base", lambda tree, base: (99, None))
                patched.setattr(factory.landing, "_behind_count", lambda tree, base: 99)
                patched.setattr(factory, "fresh_branch", lambda tree, name, base: (
                    ("stacked", None, None, None) if name == NEXT
                    else (way, None, "it didn't move", None)
                ))  # fmt: skip
            if state is None and not begins:
                _only_next(root)
                if way == "joins":
                    _marshal_adds_mine(root)
            elif way == "leaves":
                _edit(root, aa={"joined": {"call": 1, "on": NEXT}, "by": "auto"},
                      _train={"marshal": {"plan": None, "calls": []}})  # fmt: skip
                refused = {"refusal": "the gate is the person's: a signal", "before": []}
                patched.setattr(factory.landing, "_land_readiness", lambda *a: refused)
            elif state == "live" and command == "land --close":
                drive_train(factory, root, capsys, until=lambda out: out["next"] == "close")
            elif state:
                gone = {"bb": ENTRY["ejected"]} if way == "nothing left" else {}
                _edit(root, aa={**ENTRY[state], "fault": "its gate is red"}, **gone)
                if state == "landed" and way == "nothing left":
                    # Its close finished: a landed change whose worktree stands is finished
                    # first (792). The worktree is locked, so it takes two `--force`s.
                    tree = str(root / ".claude" / "worktrees" / MINE)
                    _git(root, "worktree", "remove", "--force", "--force", tree)
            if way in ("pr", "waits", "merged", "red"):
                _through_pr(root, patched, way)
            return _went(root, patched, _member_state, _command(root, command))

    wrong = lifecycles.wrong_moves(MEMBER, run, ways)
    capsys.readouterr()
    assert not wrong, wrong


def _through_pr(root: Path, patched, way: str) -> None:
    """The base branch landing through pull requests (555), close's answers stood in for: `pr`
    proposes, `waits` finds the pull request open, `merged` finds it merged and finishes it, the
    base's line then holding its `Close` commit; `red` finds it open with a named check failing,
    the base naming its checks as the gate (708)."""
    patched.setattr(factory.landing, "through_pr", lambda root: True)
    patched.setattr(factory.landing, "pr_refusals", lambda root, **_: [])
    stand = {"pr": None, "waits": "proposed", "merged": "merged", "red": "proposed"}[way]
    pr = {k: v for k, v in ENTRY["proposed"]["proposed"].items() if k != "commits"}
    gated = {}
    if way == "red":
        patched.setattr(factory.landing, "gate_checks", lambda root, state=None: ["check"])
        gated = {"pr_checks": {"check": "failing"}, "pr_gate": "red"}

    def close(args: list[str], cwd: Path, **more) -> tuple[int, dict, str]:
        if "--check" in args:
            return 0, {"land": "pr", "state": stand, "asks": False, "refusals": [], "pr": pr,
                       **gated}, ""  # fmt: skip
        if stand is None:
            return 0, {"state": "proposed", "pr": pr, "done": ["pull request"]}, ""
        tree = _git(root, "rev-parse", "main^{tree}")
        # As close writes it (580 R10): the train finds it by its trailer, not its subject alone.
        commits = ENTRY["proposed"]["proposed"]["commits"]
        body = f"Close {MINE}\n\nSdlc-LandedVia: way=pr commits={commits}"
        made = _git(root, "commit-tree", tree, "-p", "main", "-m", body)
        _git(root, "update-ref", "refs/heads/main", made)
        return 0, {"state": "merged", "done": ["merge"]}, ""

    patched.setattr(factory, "_sdlc", close)


def _marshal_adds_mine(root: Path) -> None:
    """The train over 002 alone, begun before 001 was ready, its marshal's call on 002 answered,
    vouched, with an `ADD:` of 001 (604): the next reading adds it."""
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["ready_at_begin"] = [NEXT]
    state["marshal"] = {"plan": None, "calls": [{"k": 1, "why": "round", "change": NEXT,
                                                 "failure": None, "ruling": None,
                                                 "outcome": None}]}  # fmt: skip
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    tree = root / ".claude" / "worktrees" / NEXT
    folder = tree / ".sdlc" / "work" / NEXT
    file_ruling(factory, root, folder, "runs/marshal-1.md", "RULING: CONTINUE\nADD: 001\n")


def _only_next(root: Path) -> None:
    """The train under way in `root` as one over 002 alone, so 001 is in none."""
    path = factory.train.train_path(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["order"].remove(MINE)
    del state["changes"][MINE]
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


# A train state as `status` may meet it: good, and garbled in each way a reader can meet.
TRAIN_TEXTS = [
    json.dumps({"order": ["002-bb", "001-aa", "003-cc"], "changes": {
        "001-aa": {}, "002-bb": {"landed": "0" * 40}, "003-cc": {"ejected": "its gate is red"}}}),
    '{"order": ["002-bb", "001-aa"], "changes": {"002-bb": {}}}',
    '{"order": [], "changes": {}, "base": "main"}',
    '{"order": ["002-bb"], "changes": {}', '{"order": "002-bb", "changes": {}}',
    '{"order": ["002-bb"], "changes": []}', '{"order": ["002-bb"]}', '{"changes": {}}',
    '["002-bb"]', "null", "", "not json",
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("text", TRAIN_TEXTS)
def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
    """524 R7: `train_members()` accepts exactly the texts `read_train()` accepts, and gives each
    change of its order the state `member_state()` gives it."""
    path = tmp_path / records.TRAIN_STATE
    path.write_text(text, encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory.train, "train_path", lambda root: path)
    theirs = factory.read_train(tmp_path)
    assert records.train_members(text) == (None if theirs is None else [
        {"change": n, "state": records.member_state(theirs, n)} for n in theirs["order"]
    ])  # fmt: skip


@pytest.mark.portable
def test_train_members_never_raises_on_a_garbled_entry() -> None:
    """524 R7: a text `read_train()` accepts whose order holds no name, or whose entry is no table:
    the reading passes over the first and gives the second no state, where status would stop."""
    text = '{"order": [1, {}, "002-bb", "001-aa"], "changes": {"002-bb": 1, "001-aa": {}}}'
    assert records.train_members(text) == [
        {"change": "002-bb", "state": None}, {"change": "001-aa", "state": "live"}
    ]  # fmt: skip
    # 604 R13: the train's `next` read the same way, an entry that doesn't read passed over.
    good = {"change": "003-cc", "why": "touches sensitive paths: a.py"}
    garbled = [1, "003-cc", {"change": 3, "why": "x"}, {"change": "004-dd"}, good]
    text = json.dumps({"order": [], "changes": {}, "next": garbled})
    assert records.train_next(text) == [good]
    for text in ('{"order": [], "changes": {}, "next": "003-cc"}', '{"order": [], "changes": {}}'):
        assert records.train_next(text) == [], text
    assert records.train_next("not json") is None


# ---------------------------------------------------------------- when a train may begin (R10)


def test_a_train_begins_only_in_the_states_the_table_lets_it(
    tmp_path, monkeypatch, capsys, made
) -> None:
    """R10: `train --begin` begins with no train and refuses in every state `begins` leaves out;
    a state added to the table begins one, so the table is what it reads."""
    assert TRAIN["begins"] == (None,)

    def begins(state: str | None) -> bool:
        root = tmp_path / f"{state}-{len(list(tmp_path.iterdir()))}"
        lifecycles.copy_repo(made["begun" if state else "ready"], root)
        before = factory.read_train(root)
        with _lock(root, state == "running"):
            code, out = _run(capsys, _command(root, "train --begin"))
        assert (code == 0) == (out.get("state") == "begun"), out
        assert code == 0 or factory.read_train(root) == before, "a refusal writes nothing"
        return code == 0

    assert [s for s in lifecycles.states(TRAIN) if begins(s)] == list(TRAIN["begins"])
    monkeypatch.setitem(TRAIN, "begins", (None, "under way"))
    assert begins("under way")


# ---------------------------------------------------------------- when a build may start (R11)


def _member(where: Path, state: str | None, build: Callable[[Path], object]) -> Path:
    """Change 008 at `stage: test`, as `build` leaves it, and a train whose entry for it is in
    `state`; in none, the train is over another change."""
    root = _change(where, 2, "test")
    _gate_config(root, "true")
    build(root)
    changes = {"009-next": {"worktree": str(root)}}
    if state:
        changes = {NAME: {"worktree": str(root), **ENTRY[state]}, **changes}
    factory.train.write_train(root, {
        "base": "main", "by": "person", "order": list(changes), "changes": changes, "gates": [],
        "ejections": [], "moves": 0, "base_tip": "", "expected": "", "began": "x",
    })  # fmt: skip
    return root


def _passed(root: Path) -> None:
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
    (folder / "decisions.md").write_text("- [x] R1 (person, patch): More.\n", encoding="utf-8")


# Each command that starts a build on a change at `stage: test`, and the run it starts from.
STARTS = {
    "start --for build": (_passed, lambda root: factory.cmd_start(root, "008", "build")),
    "patch": (_passed, lambda root: factory.patch_round.cmd_patch(root, "008", "R1")),
    "restart": (_escalated, lambda root: factory.cmd_restart(root, "008", None)),
}


@pytest.mark.parametrize("command", STARTS)
def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
    """R11: `start --for build`, `patch` and `restart` refuse a change exactly in the states the
    member table's `builds` leaves out, `live` alone, naming the train and the way on and writing
    nothing; a state added to the table goes ahead, so the table is what they read."""
    assert set(lifecycles.states(MEMBER)) - set(MEMBER["builds"]) == {"live", "proposed"}
    build, start = STARTS[command]

    def held(state: str | None) -> list[str]:
        root = _member(tmp_path / f"{state}-{len(list(tmp_path.iterdir()))}", state, build)
        before = _files(root / ".sdlc")
        code, out = _run(capsys, start, root)
        why = [r for r in out.get("refusals") or [] if "landing train" in r]
        assert bool(why) == bool(code), out
        assert not why or _files(root / ".sdlc") == before, "a refusal writes nothing"
        return why

    for state in lifecycles.states(MEMBER):
        assert bool(held(state)) == (state not in MEMBER["builds"]), state
    [why] = held("live")
    assert f"{NAME}, 009-next" in why and "/sdlc-factory:land" in why and "train --stop" in why
    monkeypatch.setitem(MEMBER, "builds", (*MEMBER["builds"], "live"))
    assert not held("live")


@pytest.mark.parametrize("state", lifecycles.states(MEMBER))
def test_fresh_never_moves_the_branch_of_a_change_live_in_a_train(tmp_path, capsys, state) -> None:
    """R11: `fresh` brings a change behind the base up to its tip in each state the member table's
    `builds` holds, and refuses one a train still has to land and no run holds, its branch where the
    train has it."""
    root, tree = _behind(tmp_path)
    _commit_on_main(root, "one.txt", "1\n")
    changes = {"002-next": {"worktree": str(root)}}
    if state:
        changes[tree.name] = {"worktree": str(tree), **ENTRY[state]}
    factory.train.write_train(root, {"base": "main", "order": list(changes), "changes": changes})
    head, tip = _git(tree, "rev-parse", "HEAD"), _git(root, "rev-parse", "main")
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    if state in MEMBER["builds"]:
        assert (code, out["state"]) == (0, "fast-forwarded"), out
        assert _git(tree, "rev-parse", "HEAD") == tip
    else:
        assert _git(tree, "rev-parse", "HEAD") == head, "the branch stays where the train has it"
        assert (code, out["state"]) == (1, "refused"), out
        assert "in the landing train under way" in out["refusals"][0]


# ---------------------------------------------------------------- a relanded change's kinds (817)


def test_a_relanded_change_records_the_kinds_the_persons_question_showed(tmp_path, capsys) -> None:
    """817 R6: a change committed `by=auto` before a person's train took it lands `by=person`,
    its `signals=` rewritten from this train's entry in the same amend, `checks` as the question
    showed it, where `by=auto` had written `none`; `gate=` is still the line's last field."""
    root, trees = _three(tmp_path, n=1)
    tree, name = trees[0], trees[0].name
    capsys.readouterr()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    line = _git(tree, "log", "-1", "--format=%B").rstrip().splitlines()[-1]
    assert line == "Sdlc-Landed: by=auto signals=none", line
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    asked = {"asked": "2027-01-01T10:00:00Z", "lines": [name], "checks_sha": None,
             "kinds": ["checks"]}  # fmt: skip
    (common / factory.landing.LAND_SHOWN).write_text(json.dumps(
        {"asked": asked["asked"], "batch": [name], "changes": {name: asked}}
    ), encoding="utf-8")  # fmt: skip
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[name], by="person")
    assert (code, out["state"]) == (0, "begun"), out
    assert factory.read_train(root)["changes"][name]["relanded"] is True
    drive_train(factory, root, capsys, strict=True)
    close = _git(root, "log", "-1", "--format=%H", "--grep", f"^Close {name}", "main")
    body = _git(root, "log", "-1", "--format=%B", f"{close}^")
    landed = sdlc.metrics.parse_trailers(body)["landed"]
    assert (landed["by"], landed["signals"]) == ("person", "checks"), landed
    assert list(landed)[-1] == "gate", landed
    assert "Landing signals unrecorded" not in body, body


# ---------------------------------------------------------------- the readers (R9)

TREE_STATES = {**dict.fromkeys(("under way", "running"), True), None: False}


@pytest.fixture(scope="module")
def stood(tmp_path_factory) -> Path:
    """Change 008 landing at `stage: test` on a branch of two commits, the base's gate named, each
    record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
    root = _member(tmp_path_factory.mktemp("stood"), None, _passed)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decisions.md").write_text(
        "- [ ] D1 (code round 1, finding): Slow.\n"
        "- [x] D2 (code round 1, default): Log it? → settled by the approver: spec R4\n",
        encoding="utf-8",
    )
    below = root / ".sdlc" / "work" / "007-below"
    below.mkdir()
    (below / "intent.md").write_text("---\nid: 007\nstage: test\n---\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "below")
    (root / "mine.txt").write_text("mine\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "mine\n\nSdlc-Landed: by=auto")
    return root


def _stands(root: Path, member: str | None, train: str | None = "under way") -> None:
    """008's entry in `member`'s state in a train over a live change below it, both stacked, the
    train's gate green on them; or no train, with `train` None."""
    if train is None:
        factory.train.write_train(root, None)
        return
    head, on = _git(root, "rev-parse", "HEAD"), _git(root, "rev-parse", "HEAD~1")
    entry = {
        "worktree": str(root), "pre": head, "on": on, "stacked": head, "stacking": None,
        "impact": "major", "findings": ["D1"], "settled": ["D2"], "relanded": True,
        "failed": "it refused",
        "rounds_before": 0, "checks": [], "checks_sha": None,
    }  # fmt: skip
    below = {"worktree": str(root), "pre": on, "on": on, "stacked": on}
    changes = {"007-below": below}
    if member:
        changes[NAME] = {**entry, **ENTRY[member]}
    gate = {"change": "009-tip", "commit": head, "attempt": 1, "verdict": "PASS", "exit": "0",
            "prefix": 3, "file": "x"}  # fmt: skip
    factory.train.write_train(root, {
        "base": "main", "by": "person", "order": list(changes), "changes": changes, "moves": 0,
        "gates": [gate], "ejections": [], "base_tip": on, "expected": "moved", "began": "x",
    })  # fmt: skip


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


def _by_live(yes, no, proposed=None) -> dict:
    """The cells of a reader that takes a change as in the train only while it is live; one
    proposed (555) as `no`, unless `proposed` says otherwise."""
    return {None: no, "live": yes, "landed": no, "ejected": no,
            "proposed": no if proposed is None else proposed}  # fmt: skip


def _failed_now(root: Path, act: Callable[[], object]) -> str | None:
    act()
    entry = factory.read_train(root)["changes"].get(NAME)
    return entry and entry.get("failed")


def _after(act: object, said: Callable[[], object]) -> object:
    return said()


def _refused(run, fn, *args, **kwargs) -> str:
    out = run(fn, *args, **kwargs)[1]
    return "; ".join(out.get("refusals") or []) or out.get("state") or out.get("verdict") or ""


LEAK = "notes.md:1"
PATCHED_ONLY = "land --patched is a train's step"


def _leaks(root: Path, run) -> list[str]:
    """The lines a landing gate refuses, with a home path in 008's folder and in the one below."""
    for name in ("007-below", NAME):
        text = "/".join(("", "Users", "someone", "notes")) + "\n"
        (root / ".sdlc" / "work" / name / "notes.md").write_text(text, encoding="utf-8")
    return factory.train.leak_scan(root, _folder(root))[0]


def _judged(root: Path, run) -> str:
    """What `agent --task land-checks` says of 008, a landing round open and its checks as shown."""
    (_folder(root) / "reviews" / "land-1").mkdir(parents=True)
    said = factory._land_task(root, _folder(root), "land-checks", "approver")
    return said.split(f" {NAME}")[0].split(" of")[0]


def _closed(root: Path, run) -> str:
    """`land --close` once the base has moved: the train's to follow, or refused outside one."""
    _git(root, "checkout", "-q", "main")
    _git(root, "commit", "-q", "--allow-empty", "-m", "a move")
    _git(root, "checkout", "-q", NAME)
    state = factory.read_train(root)
    state["order"].remove("007-below")
    factory.train.write_train(root, state)
    said = _refused(run, factory.landing.cmd_land_close, root, "008")
    return said if said == "moved" else said.split(":")[0]


# What each function that decides by a change's state in the train makes of it: the function, as
# `<module>.<name>`, how it is asked, and its answer by state.
MEMBER_READERS = {
    "run_records.member_state": (
        lambda root, run: records.member_state(factory.read_train(root), NAME),
        {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
         "proposed": "proposed"}),
    "run_records.train_members": (
        lambda root, run: _state_of(records.train_members(_text(root))),
        {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
         "proposed": "proposed"}),
    "sdlc.train_of": (
        lambda root, run: _state_of(sdlc.train_of(root)["changes"]),
        {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
         "proposed": "proposed"}),
    "sdlc._train_lines": (
        lambda root, run: _said_of(root),
        {None: None, "live": "no step recorded", "landed": "landed", "ejected": "put back",
         "proposed": "waiting on #7"}),
    "holding._being_landed": (
        lambda root, run: NAME in factory.holding._being_landed(root),
        {None: False, "live": True, "landed": False, "ejected": False, "proposed": True}),
    "train.train_live": (
        lambda root, run: factory.train.train_live(factory.read_train(root)),
        _by_live(["007-below", NAME], ["007-below"])),
    "train.train_names": (
        lambda root, run: factory.train.train_names(root, _folder(root)) is not None,
        _by_live(True, False)),
    "train._train_fail": (
        lambda root, run: _failed_now(
            root, lambda: factory.train._train_fail(root, _folder(root), "again")),
        {None: None, "live": "again", "landed": "it refused", "ejected": "it refused",
         "proposed": "it refused"}),
    "landing._train_cleared": (
        lambda root, run: _failed_now(
            root, lambda: factory.landing._train_cleared(root, _folder(root))),
        {None: None, "live": None, "landed": "it refused", "ejected": "it refused",
         "proposed": "it refused"}),
    "train.train_gating": (
        lambda root, run: _after(
            factory.train.train_gating(root, _folder(root), "gate"),
            lambda: (root / ".sdlc/work/007-below/runs/land-step.md").is_file()),
        _by_live(True, False)),
    "train.leak_scan": (
        _leaks, _by_live([f"007-below/{LEAK}", f"{NAME}/{LEAK}"], [f"{NAME}/{LEAK}"])),
    "train._clearance_now": (
        lambda root, run: "no train under way" in factory.train._clearance_now(
            root, {"change": NAME, "worktree": str(root)}).get("why", ""),
        _by_live(False, True)),
    "train.cmd_resolve": (
        lambda root, run: _refused(
            run, factory.train.cmd_resolve, root, "008", False,
            onto=_git(root, "rev-parse", "HEAD~1"),
        ).split(",")[0],
        _by_live("current", "outside a train")),
    "landing.persons_impact": (
        lambda root, run: factory.landing.persons_impact(root, _folder(root)),
        _by_live("breaking", None)),
    "landing._see_findings": (
        lambda root, run: factory.landing._see_findings(root, _folder(root)),
        _by_live(["D1"], [])),
    "landing._see_settled": (
        lambda root, run: factory.landing._see_settled(root, _folder(root)),
        _by_live(["D2"], [])),
    "landing._relanded_by_person": (
        lambda root, run: _after(
            factory.landing._relanded_by_person(root, _folder(root)),
            lambda: _git(root, "log", "-1", "--format=%B").split("by=")[1].split()[0]),
        _by_live("person", "auto")),
    "landing.gate_kind": (
        lambda root, run: factory.landing.gate_kind(root, _folder(root)), _by_live("train", None)),
    "landing._land_gate_state": (
        lambda root, run: factory.landing._land_gate_state(root, _folder(root), 1)["current"],
        _by_live("PASS", None)),
    # 792: a landed one whose worktree stands is finished, its close run again.
    "landing._land_close_step": (
        _closed, {
            **_by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped"),
            # Its `Close` not on the base, as `_stands()` leaves it: refused (D2).
            "landed": f"{NAME} is recorded landed, but main no longer holds its Close {NAME} "
            "commit, so nothing is merged or closed again"}),
    "train._unfinished": (
        lambda root, run: [n for n, _ in factory.train._unfinished(
            root, factory.read_train(root), {NAME: root})],
        {**_by_live([], []), "landed": [NAME]}),
    "factory.accept_base": (
        lambda root, run: factory.accept_base(root, _folder(root)) is not None,
        _by_live(True, False)),
    "factory._land_fork": (
        lambda root, run: factory._land_fork(root, "main") == _git(root, "rev-parse", "HEAD~1"),
        _by_live(True, False)),
    "factory._land_task": (
        _judged, _by_live("the train names no judgement", "no train under way names")),
    "factory._gate_step": (
        lambda root, run: _refused(run, factory.cmd_gate, root, "008", True),
        _by_live("PASS", "no landing round is under way: run land first")),
    "train._train_eject": (
        lambda root, run: _refused(run, factory.train.cmd_train, root, eject="008").split(",")[0],
        _by_live("ejected", "008 isn't a live change of the train",
                 f"{NAME} is proposed as #7")),
    "train._train_patch": (
        lambda root, run: _refused(run, factory.train.cmd_train, root, patch="008"),
        _by_live(f"the train's reading names no patch round on {NAME}: run train first",
                 "008 isn't a live change of the train")),
    "landing.cmd_land_patched": (
        lambda root, run: _refused(run, factory.landing.cmd_land_patched, root, "008"),
        _by_live("patched", f"no landing train holds {NAME} live: {PATCHED_ONLY}")),
    "train._train_stop": (
        lambda root, run: NAME in [
            p["change"] for p in run(factory.train.cmd_train, root, stop=True)[1]["put_back"]],
        _by_live(True, False)),
    "factory.train_refusal": (
        lambda root, run: factory.train_refusal(root, _folder(root)) is not None,
        _by_live(True, False, True)),
    "board._mark_proposed": (
        lambda root, run: _card(root).get("waiting_on"), _by_live(None, None, 7)),
}  # fmt: skip


def _state_of(members: list[dict]) -> str | None:
    """008's state in a reading of the train's changes; None when the reading leaves it out."""
    return next((m["state"] for m in members if m["change"] == NAME), None)


def _said_of(root: Path) -> str | None:
    """What `status`'s Train section says of 008, whose landing has recorded no step."""
    lines = sdlc._train_lines(sdlc.train_of(root))
    return next((ln.split(NAME)[1].strip() for ln in lines if f" {NAME}  " in ln), None)


def _idles(root: Path, run) -> bool:
    """Whether `status` says the landing's loop isn't running, its step recorded in the train."""
    factory._record_land(root, _folder(root), "gate")
    return sdlc._loop_reading(root)(_folder(root), "test")


def _card(root: Path) -> dict:
    """008's card on the board, its landing step recorded in the train as it stands."""
    factory._record_land(root, _folder(root), "gate")
    return next(c for c in board.state(root)["changes"] if c["change"] == NAME)


def _marked(root: Path, run) -> tuple[bool, bool]:
    """What the board marks a train card as: its loop idle, or running unattended."""
    card = _card(root)
    return bool(card.get("loop_idle")), (card.get("progress") or {}).get("unattended", False)


def _said(root: Path, runs, **asked) -> str:
    out = runs(factory.train.cmd_train, root, **asked)[1]
    if out.get("refusals"):
        return out["refusals"][0].split(":")[0]
    return out.get("state") or ("running" if out.get("running") else str(out["under_way"]))


NONE, WAY = "no train is under way", "a train --run is under way"
LOOP = f"landing loop not running: rerun /sdlc-factory:land {NAME.split('-')[0]}"
RERUN = "the landing loop isn't running: /sdlc-factory:land 008 takes it from its last step"


# And by the train's own.
TRAIN_READERS = {
    "run_records.train_state": (lambda root, run: _train_state(root), {
        None: None, "under way": "under way", "running": "running",
    }),
    "factory.read_train": (lambda root, run: factory.read_train(root) is not None, TREE_STATES),
    "run_records.train_order": (
        lambda root, run: bool(records.train_order(_text(root))), TREE_STATES),
    "sdlc._train_order": (lambda root, run: bool(sdlc._train_order(root)), TREE_STATES),
    "run_records.train_members": (
        lambda root, run: records.train_members(_text(root)) is not None, TREE_STATES),
    "sdlc.train_of": (lambda root, run: (sdlc.train_of(root) or {}).get("running"), {
        None: None, "under way": False, "running": True,
    }),
    "sdlc._train_lines": (lambda root, run: _loop_said(root), {
        None: None, "under way": "no loop runs it: /sdlc-factory:land 007",
        "running": "its loop is running",
    }),
    "sdlc.deploys_of": (lambda root, run: _deploy_named(root), TREE_STATES),
    "sdlc.train_run_held": (lambda root, run: sdlc.train_run_held(root), {
        None: False, "under way": False, "running": True,
    }),
    "board.train_run_held": (lambda root, run: board.train_run_held(root), {
        None: False, "under way": False, "running": True,
    }),
    "train.train_running": (lambda root, run: factory.train.train_running(root), {
        None: False, "under way": False, "running": True,
    }),
    "sdlc._loop_reading": (_idles, {None: False, "under way": True, "running": False}),
    "board._mark_loops": (_marked, {
        None: (False, False), "under way": (True, False), "running": (False, True),
    }),
    "sdlc.needs_of": (lambda root, run: LOOP in _card(root)["needs"], {
        None: False, "under way": True, "running": False,
    }),
    "board.next_action": (lambda root, run: _card(root)["next"] == RERUN, {
        None: False, "under way": True, "running": False,
    }),
    "train._train_command": (_said, {None: "False", "under way": "True", "running": "running"}),
    "train._train_begin": (
        lambda root, run: (asked_about(factory, root, [NAME]),
                           _said(root, run, begin=["008"], by="person"))[1].split(" (")[0],
        {None: "begun", "under way": "a train is under way", "running": WAY}),
    "train._train_run": (
        lambda root, run: _said(root, run, run=True),
        {None: NONE, "under way": "ran", "running": WAY}),
    "train._train_cancel": (
        lambda root, run: _said(root, run, cancel=True),
        {None: "no train --run is under way", "under way": "no train --run is under way",
         "running": "cancelling"}),
    "autopilot.begin_refusals": (
        lambda root, run: factory.train.RUN_UNDER_WAY in _bounds(root),
        {None: False, "under way": False, "running": True}),
    "factory._record_land": (lambda root, run: _placed(root), TREE_STATES),
    "autopilot.train_there": (
        lambda root, run: (factory.autopilot.train_there(root, {"changes": {}}) or {}).get(
            "moving"), {None: None, "under way": False, "running": True}),
}  # fmt: skip


def _text(root: Path) -> str:
    path = factory.train.train_path(root)
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _loop_said(root: Path) -> str | None:
    """The Train section's last line, which says whether a loop runs it; None with no section."""
    found = sdlc.train_of(root)
    return sdlc._train_lines(found)[-1].strip() if found else None


def _deploy_named(root: Path) -> bool:
    with sdlc.closing._main_lock(root):
        assert sdlc._write_deploy_record(root, NAME, {"state": "stopped", "exit": 3}) is None
    return sdlc.deploys_of(root)[0]["train"]


def _placed(root: Path) -> bool:
    """Whether a landing step recorded now says its change's place in the train."""
    factory._record_land(root, _folder(root), "gate")
    return "TRAIN: " in (_folder(root) / records.LAND_STEP).read_text(encoding="utf-8")


def _bounds(root: Path) -> list[str]:
    bounds = {"usd": 1, "hours": 1, "level": 2, "seeds": [], "themes": []}
    return factory.autopilot.begin_refusals(root, bounds, {"enabled": True})


# The functions that read either state and hand it on, each why.
PASSES_ON = {
    "run_records.in_train": "whether a landing's own record gives it a place in a train",
    "train.run_lock": "takes the run lock, or tries it for `train_running()`",
    "board._entry": "puts `in_train()` on the card, for `_mark_loops()`",
    "board.state": "calls `_mark_loops()` on the cards it made",
    "sdlc.cli_status": "puts `_loop_reading()`'s answer on each change, for `needs_of()`, and "
    "`train_of()`'s in what it shows",
    "sdlc.print_status": "prints `_train_lines()`",
    "landing._close_guards": "the checks `_land_close_step()` makes before a close, its cells",
    "landing._close_here": "records a live change landed by its local close, for "
    "`_land_close_step()`",
    "landing._pr_first": "refuses a proposal unless the change is live and next, for "
    "`_land_close_step()`",
    "patch_round._patch_task": "finds the checkout holding a red the marshal laid on another "
    "change (596), deciding nothing by the train's state",
    "landing._land_commit": "reads whether the marshal added the change, for its commit's "
    "`joined=` (604), deciding nothing by its state",
    "landing.red_at_landing": "reads the train's gate entries for the change, whether one read "
    "red at landing (651 R1), deciding nothing by its state",
    "autopilot.preview": "warns of a train under way (729), deciding nothing by its state",
    "autopilot.end_stopped": "names the train a crashed run left, with its ways on (729), "
    "touching nothing",
    "autopilot.resume_train": "the run's own train, which `train_there()` found standing still, "
    "its live changes' `land-check` (D3), checks and `train --run`, or `train --stop` (729)",
}
# The train's own steps, each on a train it was handed: they choose or take its next step, record
# it, or read the gates under it. A schedule from many inputs, not a lifecycle's state.
SCHEDULES = {
    "train._train_reading": "names the next step, over the live changes in order",
    "train._train_gate": "whether the tip's gate is reused, or named",
    "train._named_gate": "the prefix of live changes to gate, and the one at fault",
    "train._tip_red": "the live tip's newest red that isn't a bisect, which a bisect is told",
    "train.bisect_for": "what a live prefix below a red tip runs in `check`'s place",
    "train._gating": "the live changes the gate reads, a change added above a red waiting (604)",
    "train._join_refusal": "whether a change the marshal adds is in the train already, in any "
    "state (604)",
    "train.addition_refusal": "whether an addition's dependencies are in the train and not "
    "ejected, and the batch limit, over its changes (604)",
    "train._train_build": "whether the live changes' tip is built",
    "train._reusable_build": "the earlier build the live changes' tip may stand on",
    "train.reusable_gate": "the round gate the tip may stand on, no live change calling a build",
    "train._read_gates": "copies the live changes' gate records into the train",
    "train._read_builds": "copies the live changes' build records into the train",
    "train.train_onto": "the live change before one, which it stacks on",
    "train._train_waits": "records what each live change after this one waits on",
    "train.train_record": "a change's place and what it stacked on, for its commit",
    "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
    "train.unseen_notes": "the notes of each landed change no person's yes covered (831)",
    "train._act": "acts on the marshal's checked ruling over the live changes (596)",
    "train._order_live": "puts the marshal's order in the live changes' places",
    "train._change_said": "a live change's line in the marshal's prompt",
    "train._reds_said": "the live changes' earlier reds, for the marshal's fault call",
    "train._marshal_due": "whether two or more live changes let the marshal be called",
    "train.marshal_check": "whether a ruling names a live change, before it is acted on",
    "train.order_refusal": "whether an order names exactly the live changes, in their order",
    "train._fault_refusal": "whether a fault's evidence names a path only that live change edits",
    "train.marshal_prompt": "the train's order and its live changes, for the marshal's prompt",
    "train._fault_proof": "which of two live changes each line of a fault's evidence proves, by "
    "the paths only one of them edits (614)",
    "train.pair_open": "whether a live upper change's round opens beside the lower's (614)",
    "train._paired_above": "the live change whose round runs beside a live change's (614)",
    "train._round_step": "a set-aside round waits for every live change below it to restack (614)",
    "train._train_aside": "sets aside a live change's paired round the reading named (614)",
    "landing._train_moved": "unstacks every live change once the base moved",
    "landing.finished": "records a merged change landed, unstacking the live ones if the base "
    "moved",
}
ASKED = {
    "read_train", "train_live", "_gating", "train_names", "train_running", "train_run_held",
    "_train_order",
    "train_order", "in_train", "train_state", "member_state", "run_lock", "_loop_reading",
    "_mark_loops", "train_members", "train_of", "_train_lines",
}  # fmt: skip


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads the train's state or a change's in it: it is one of the readers
    `ASKED` names or calls one, takes a card's `loop_idle`, or, in `train.py`, a change's `landed`
    or `ejected`."""
    keys = lifecycles.keys_read(fn)
    own = module == "train" and keys & {"landed", "ejected"}
    return bool({fn.name, *lifecycles.called(fn)} & ASKED or "loop_idle" in keys or own)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("table", "readers"),
    [(TRAIN, TRAIN_READERS), (MEMBER, MEMBER_READERS)],
    ids=["train", "member"],
)
def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    """R9: a state declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(table, readers)
    assert not gone, "no cell for " + ", ".join(gone)


def _asking(stood: Path, where: Path, capsys, state: str | None, stand: Callable) -> Callable:
    """How `wrong_cells()` asks one reader: on a copy of its own, put in its state by `stand`."""

    def answer(ask):
        root = shutil.copytree(stood, where / str(len(list(where.iterdir()))), symlinks=True)
        stand(root)
        with _lock(root, state == "running"):
            return ask(root, lambda fn, *args, **kwargs: _run(capsys, fn, *args, **kwargs))

    return answer


@pytest.mark.parametrize("state", lifecycles.states(MEMBER))
def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    tmp_path, capsys, stood, state
) -> None:
    """R9: each reader, asked of a change in `state` in a train under way, says its cell."""
    answer = _asking(stood, tmp_path, capsys, state, lambda root: _stands(root, state))
    wrong = lifecycles.wrong_cells(MEMBER_READERS, state, answer)
    assert not wrong, wrong


@pytest.mark.parametrize("state", lifecycles.states(TRAIN))
def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    tmp_path, monkeypatch, capsys, stood, state
) -> None:
    """R9: each reader, asked of a train in `state`, its change live in it, says its cell."""
    monkeypatch.setattr(factory.train, "_run_loop", lambda main: factory.emit({"state": "ran"}))
    answer = _asking(stood, tmp_path, capsys, state, lambda root: _stands(root, "live", state))
    wrong = lifecycles.wrong_cells(TRAIN_READERS, state, answer)
    assert not wrong, wrong


@pytest.mark.portable
def test_no_reader_of_either_state_is_left_out() -> None:
    """R9: every function in the scripts that reads the train's state or a change's in it is
    listed, and none that no longer does. The finder is shown to catch a sample."""
    sample = (
        "def asked(root):\n    return factory.read_train(root)\n"
        "def carded(card):\n    return card.get('loop_idle')\n"
        "def taken(state):\n    return state['ejected']\n"
        "def other(state):\n    return state['order']\n"
    )
    assert lifecycles.found_in("train", sample, _reads) == {
        "train.asked", "train.carded", "train.taken"
    }  # fmt: skip
    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
    left = lifecycles.unlisted(
        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
    )
    assert not left, left
