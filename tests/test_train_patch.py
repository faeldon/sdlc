"""581: the landing's yes covers the patch rounds a train opens on a red laid on a change, and a
put-back keeps a stopped round's edits (634).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import in_process
import pytest
import train_helpers
from factory_helpers import (
    ROOT,
    _folder,
    needs_uv,
)
from train_driver import drive_train, fake_claude, verdict
from train_helpers import (
    FIXED_REPORT,
    SAYS_FAIL,
    SCRIPT,
    STARTED_WITHIN,
    _adding,
    _begin,
    _claiming,
    _closes,
    _fixing,
    _git,
    _keeping,
    _keeping_all,
    _loop,
    _ready,
    _red_middle,
    _repo,
    _ruling,
    _run,
    _saying_more,
    _state_file,
    _three,
    _undoing,
    factory,
    sdlc,
)

# A fixture of the family's, found by its name.
ejecting = train_helpers.ejecting

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


@pytest.mark.portable
def test_this_files_steps_run_in_process() -> None:
    """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
    loop step and an `sdlc.py` call run in this process, and a script process is refused."""
    assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
    assert factory.train._run_one.__module__ == "in_process"
    assert factory.train._run_group.__module__ == "in_process"
    with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


@pytest.fixture(autouse=True)
def _editor_fails(monkeypatch) -> None:
    """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
    rather than taking the shell's."""
    monkeypatch.setenv("GIT_EDITOR", "false")


# ---------------------------------------------------------------- 581: the yes covers patch rounds


def _named(r: dict) -> bool:
    return r["next"] in ("patch", "eject")


@needs_uv
def test_a_red_laid_on_a_change_patches_it_in_place(tmp_path, capsys) -> None:
    """581 R1: under a person's or an auto yes, the red the bisection lays on change 2 names
    `patch` for it, `cause` `gate` and the red's record, never `eject`: its branch stays at its
    stacked commit, no ejection is recorded, and once its round is done the batch lands whole,
    change 2 with its `Patched (patch-1):` paragraph and without what the gate refused."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    named = readings[-1]
    assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "gate"), named
    assert named["gate"]["file"].startswith(f"{names[1]}/build/land-1.gate.md"), named
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert state["ejections"] == [], "nothing put back"
    assert _git(trees[1], "rev-parse", "HEAD") == state["changes"][names[1]]["stacked"]
    readings += drive_train(factory, root, capsys, builder=_fixing)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names, last
    assert last["ejected"] == [], last
    own = _closes(root)
    message = _git(root, "log", "-1", "--format=%B", own[names[1]])
    assert "Patched (patch-1): " in message, message
    assert not (root / "bad.txt").exists() and (root / "bb.txt").exists()


@needs_uv
def test_kept_lines_alone_patch_and_other_stops_eject(tmp_path, capsys) -> None:
    """581 R2: a landing round that stops only because its arbiter kept a change names `patch`
    for that change, the kept lines its direction (`land-<n>: <role>: <change>`), and the change
    lands once its round is done; a landing round that stops for anything else, here acceptance
    checks that fail as stacked, still ejects with `cause` `review`."""
    root, trees = _three(tmp_path, check="true")
    names = [t.name for t in trees]
    _begin(root, capsys, "auto")
    review, arbitrate = _keeping(names[1])
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, until=_named)
    named = readings[-1]
    assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "review"), named
    assert named["kept"] == ["land-1: behaviour: bb.txt:1: say more"], named
    readings += drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more
    )
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names and last["ejected"] == [], last
    assert _git(root, "show", "main:bb.txt") == "bb, and more"

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## No aa.txt\n\n```sh\ntest ! -f aa.txt\n```\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    named = readings[-1]
    assert (named["next"], named["cause"]) == ("eject", "review"), named
    assert "acceptance checks failed" in named["reason"], named


@needs_uv
def test_autopilot_s_train_never_opens_a_round(tmp_path, capsys, monkeypatch) -> None:
    """581 R3: a train begun `--by autopilot` reads a red laid on a change as `eject` `cause`
    `gate`, and a landing round's kept lines as `eject` `cause` `review`, as before; `train
    --patch` refuses with `NO_PATCH_AUTOPILOT` and writes nothing; no round's ask appears. 596
    R20: the kept lines call no marshal, which is asked for the plan alone."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "autopilot")
    readings = drive_train(factory, root, capsys, until=_named)
    assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "gate"), readings[-1]
    before = _state_file(root).read_bytes()
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    assert _state_file(root).read_bytes() == before, "nothing written"
    drive_train(factory, root, capsys)
    assert not list(_folder(trees[1]).glob("build/patch-*.ask.md"))

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true")
    _begin(root, capsys, "autopilot")
    review, arbitrate = _keeping(trees[1].name)
    marshal = _ruling()
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           marshal=marshal, until=_named)  # fmt: skip
    assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "review"), readings[-1]
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           marshal=marshal)  # fmt: skip
    assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
    assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
        (trees[1].name, "review")
    ]
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]


def _sensitive_bad(tmp_path: Path) -> tuple[Path, list[Path]]:
    """`_red_middle()`, its base branch naming `bad.txt` a sensitive path, so the terms the
    landing shows hold one: its own `[review]` list, in place of the light listing."""
    root = _repo(tmp_path, "test ! -f bad.txt", light=False)
    config = root / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8") + '\n[review]\nsensitive = ["bad.txt"]\n',
        encoding="utf-8",
    )
    _git(root, "commit", "-q", "-am", "bad.txt is sensitive")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
    ]
    return root, trees


@needs_uv
def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys, monkeypatch) -> None:
    """581 R4: `train --patch` writes nothing until the reading names `patch` for the change, nor
    for another change; then it writes `build/patch-1.ask.md`, vouched, with `OPENED-BY: train
    <began>`, `CAUSE: gate`, the red's `GATE:` line, the terms as `TERMS:` lines and its
    `BASE-TREE:`; a second call refuses while the round is open, and the person's `patch` refuses
    a change the train holds."""
    root, trees = _sensitive_bad(tmp_path)
    names = [t.name for t in trees]
    folder = _folder(trees[1])
    began = _begin(root, capsys, "person")
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1 and "names no patch round" in out["refusals"][0], out
    readings = drive_train(factory, root, capsys, until=_named)
    assert readings[-1]["next"] == "patch", readings[-1]
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 1 and "names no patch round" in out["refusals"][0], out
    assert not list(folder.glob("build/patch-*"))
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 0 and out["round"] == 1, out
    ask = factory.patch_path(folder, 1, "ask")
    assert factory.vouched(trees[1], folder, ask)
    lines = ask.read_text(encoding="utf-8").splitlines()
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert lines[:2] == [f"OPENED-BY: train {state['began']}", "CAUSE: gate"], lines
    assert lines[2] == f"GATE: {names[1]}/build/land-1.gate.md attempt 1", "the tip's red"
    assert "TERMS: sensitive: bad.txt" in lines, lines
    assert any(line.startswith("BASE-TREE: ") for line in lines), lines
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1, out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's command
    code, out = _run(capsys, factory.patch_round.cmd_patch, trees[1], "002", None)
    assert code == 1 and "train" in out["refusals"][0], out
    assert began["by"] == "person"


@pytest.mark.portable
def test_a_train_round_gates_and_reviews_in_one_group(tmp_path) -> None:
    """581 R6: the loop's `patch-check` starts the round's gate and each reviewer it names in one
    group, so the landing waits on the longer of the two; with the gate already green on the build,
    the reviewers alone; R17: the step's commands are `RUN_STEPS`' own."""
    reading = {"next": "patch-check", "change": "002-bb", "worktree": str(tmp_path), "by": "auto",
               "round": 1, "roles": ["code", "test"], "gate": True}  # fmt: skip
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert stopped is None and len(groups) == 1, groups
    assert [argv for argv, _ in groups[0]] == [
        ["gate", "002-bb", "--patch"],
        ["agent", "002-bb", "--task", "patch-review", "--role", "code"],
        ["agent", "002-bb", "--task", "patch-review", "--role", "test"],
    ]
    groups, _ = factory.train._run_plan(tmp_path, {**reading, "gate": False})
    assert [argv[0] for argv, _ in groups[0]] == ["agent", "agent"], groups


@needs_uv
def test_a_fix_after_a_red_round_gates_again(tmp_path, capsys) -> None:
    """581 R6: a round whose gate goes red sends the builder its record (`patch-fix`); the fix
    changes the build, so the next `patch-check` gates it afresh. A round opened for a red that
    builds no kept line names no reviewer (651 R7); a reply counting only for the build its
    session read is `test_a_train_round_is_reviewed_by_its_kept_roles`."""
    root, trees = _red_middle(tmp_path)
    calls: list[str] = []

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        calls.append(reading["next"])
        if reading["next"] == "patch-build":
            (tree / "bb.txt").write_text("bb, touched\n", encoding="utf-8")  # misses the cause
            return "Touched bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"
        return _fixing(tree, folder, k, reading)

    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, builder=builder)
    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
    steps = [r for r in readings if r["next"].startswith("patch-")]
    checks = [r for r in steps if r["next"] == "patch-check"]
    assert [r["next"] for r in steps[:4]] == ["patch-build", "patch-check", "patch-fix",
                                             "patch-check"], steps  # fmt: skip
    assert checks[0]["roles"] == checks[1]["roles"] == [], checks
    assert checks[1]["gate"] is True, "the fixed build gated afresh"
    assert calls == ["patch-build", "patch-fix"]


@needs_uv
def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
    """581 R9: while change 2's train round runs, or is done and not yet amended, every reading
    names change 2's round; `patch-end` amends it into the landing commit, change 3 restacks on
    the new commit next, and the tip's old red reads for no stacked commit: the new tip is gated
    afresh, green."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    ending = drive_train(
        factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "patch-end"
    )
    # Its round recorded done but not yet amended in, as a loop killed between the two leaves it.
    code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, trees[1], "002", True)
    assert code == 0 and done["next"] == "done", done
    code, again = _run(capsys, factory.train.cmd_train, root)
    assert (again["next"], again["change"]) == ("patch-end", names[1]), again
    readings = ending[:-1] + drive_train(
        factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "stack"
    )
    steps = [r["next"] for r in readings]
    end = steps.index("patch-end")
    assert steps[: end + 1] == ["patch", "patch-build", "patch-check", "patch-end"], steps
    assert {r["change"] for r in readings[: end + 1]} == {names[1]}, readings
    assert (readings[end + 1]["next"], readings[end + 1]["change"]) == ("stack", names[2])
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    stacked = state["changes"][names[1]]["stacked"]
    assert stacked != before[names[1]]["stacked"], "the round amended into the landing commit"
    assert _git(trees[1], "rev-parse", "HEAD") == stacked
    assert "Patched (patch-1): " in _git(trees[1], "log", "-1", "--format=%B")
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] not in ("stack",))
    tip = readings[-1]
    assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
    assert _git(trees[2], "rev-parse", "HEAD~1") == stacked, "change 3 restacked on the patch"
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]


def _nothing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that finds nothing to fix, and changes nothing."""
    return "Found nothing to fix: the red didn't reproduce.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _narrow(tmp_path: Path, check: str) -> Path:
    """A host whose base branch names `check` and a `round_check` that always passes, so a patch
    round's own gate is green and only the train's full check can find the red."""
    root = _repo(tmp_path, check)
    config = root / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8") + 'round_check = "true"\n', encoding="utf-8"
    )
    _git(root, "commit", "-q", "-am", "a narrow round check")
    return root


@needs_uv
def test_an_empty_gate_round_gates_again(tmp_path, capsys) -> None:
    """581 R10: a round opened for a red that ends `done` changing nothing outside the change
    folders gates the change's prefix once more before another round: a pass there (the red was
    flaky: here a flag outside the repo the builder sets) settles it and the batch lands; a red
    names the next round, which counts, and a second empty round halts the train, `eject` with
    `cause` `patch`."""
    flag = tmp_path / "flaky-passes"
    root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
    edits = (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
             ("cc", {"cc.txt": "cc\n"}))  # fmt: skip
    names = [_ready(root, s, e).name for s, e in edits]

    def flaky(tree: Path, folder: Path, k: int, reading: dict) -> str:
        flag.write_text("", encoding="utf-8")
        return _nothing(tree, folder, k, reading)

    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, builder=flaky)
    steps = [(r["next"], r.get("change")) for r in readings]
    end = steps.index(("patch-end", names[1]))
    gates = [s for s in steps[end:] if s[0] == "gate"]
    assert gates[0] == ("gate", names[1]), steps  # its prefix, before the tip
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    assert [s for s in steps if s[0] == "patch"] == [("patch", names[1])], "one round"

    other = tmp_path / "other"
    other.mkdir()
    root = _narrow(other, "test ! -f bad.txt")
    names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
             ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_nothing, until=lambda r: r["next"] == "eject"
    )
    steps = [(r["next"], r.get("change")) for r in readings]
    ends = [i for i, s in enumerate(steps) if s == ("patch-end", names[1])]
    assert len(ends) == 2 and steps[ends[0] + 1] == ("gate", names[1]), steps
    last = readings[-1]
    assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
    assert "changed nothing for a red" in last["reason"], last
    tree = Path(last["worktree"])
    assert len(list(_folder(tree).glob("build/patch-*.ask.md"))) == 2


@needs_uv
def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    """581 R11: three train rounds on a change that never fix its red (each changing something,
    gated green by a narrow round check) and the reading names `eject`, `cause` `patch`, its
    reason naming the change and its three rounds, before a fourth round's ask appears; the
    loop's plan halts there for the person rather than leave the change out itself."""
    root = _narrow(tmp_path, "test ! -f bad.txt")
    names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
             ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_adding, until=lambda r: r["next"] == "eject"
    )
    last = readings[-1]
    assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
    assert "fourth patch round" in last["reason"], last
    assert "3 patch rounds in this train (patch-1, patch-2, patch-3)" in last["reason"], last
    tree = Path(last["worktree"])
    asks = sorted(p.name for p in _folder(tree).glob("build/patch-*.ask.md"))
    assert asks == ["patch-1.ask.md", "patch-2.ask.md", "patch-3.ask.md"], asks
    assert [r["next"] for r in readings].count("patch") == 3
    groups, stopped = factory.train._run_plan(root, last)
    assert groups is None and stopped["cause"] == "patch", (groups, stopped)
    assert stopped["way_on"].endswith(f"to leave 002 out and go on, or {factory.train.PUT_BACK}")


def _asking_again(folder: Path, k: int, role: str) -> None:
    """A patch round's reviewers: behaviour asks again for what the landing round kept."""
    asks = role == "behaviour"
    text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    reply.write_text(text or verdict(factory, role), encoding="utf-8")


@needs_uv
def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before
    another round opens, its reason naming the loop: (a) a red whose output holds what an earlier
    round's `- FIXED:` line said it fixed; (b) a train round's arbiter keeping a finding the
    landing round kept; (c) a round taking out a line an earlier round added."""
    ending = {"until": lambda r: r["next"] == "eject"}
    rows = []
    a = tmp_path / "a"
    a.mkdir()
    root = _narrow(a, SAYS_FAIL)
    for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
        _ready(root, s, e)
    _begin(root, capsys, "person")
    rows.append(drive_train(factory, root, capsys, builder=_claiming, **ending))

    b = tmp_path / "b"
    b.mkdir()
    root, trees = _three(b, check="true", n=2)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping(trees[1].name)
    rows.append(drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
        patch_review=_asking_again, patch_arbitrate=_keeping_all, **ending,
    ))  # fmt: skip

    b2 = tmp_path / "b2"
    b2.mkdir()
    root, trees = _three(b2, check="true", n=2)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping(trees[1].name)
    readings = drive_train(
        factory,
        root,
        capsys,
        review=review,
        arbitrate=arbitrate,
        builder=_saying_more,
        until=lambda r: r["next"] == "close",
    )
    # The base branch moves under the train: a fresh landing round keeps the same line again.
    (root / "base.txt").write_text("moved\n", encoding="utf-8")
    _git(root, "add", "base.txt")
    _git(root, "commit", "-q", "-m", "the base moves")
    rows.append(
        readings
        + drive_train(
            factory,
            root,
            capsys,
            review=review,
            arbitrate=arbitrate,
            builder=_saying_more,
            **ending,
        )
    )

    c = tmp_path / "c"
    c.mkdir()
    root = _narrow(c, "test ! -f bad.txt")
    for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
        _ready(root, s, e)
    _begin(root, capsys, "person")
    rows.append(drive_train(factory, root, capsys, builder=_undoing, **ending))

    said = ("loop: the same failure again in 002-bb/build/land-1.gate.md attempt",
            "patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more",
            "loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in",
            "loop: patch round 2 undoes patch round 1 in bb.txt: alpha line")  # fmt: skip
    rounds = (1, 1, 1, 2)
    for readings, words, n in zip(rows, said, rounds, strict=True):
        last = readings[-1]
        assert (last["next"], last["change"], last.get("cause")) == ("eject", "002-bb", "patch")
        assert words in last["reason"], last["reason"]
        asks = list(_folder(Path(last["worktree"])).glob("build/patch-*.ask.md"))
        assert len(asks) == n, (words, asks)


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    """581 R14: a `train --run` killed with its process group while a train round's reviewer
    blocks, after the round's builder reported, resumes from the round's records: the second run
    takes the round's next step, opens no second round and calls the builder no second time, and
    the batch lands whole. The round builds the line change 2's landing review kept, so its
    behaviour reviewer reads it (651 R6); reviewed at the light depth, so the landing runs its own
    behaviour review (651 R1)."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"}), _ready(root, "bb", {"bb.txt": "bb\n"})]
    name = trees[1].name
    # The build's builder session, which a patch round resumes, as a factory run leaves it.
    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
    (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    flag = tmp_path / "blocked"
    asks = "VERDICT: CHANGES\n- CHANGE: bb.txt:1: say more\n\n## Evidence\n$ true\nexit: 0\n"
    passes = "VERDICT: PASS\n\n## Evidence\n$ true\nexit: 0\n"
    calls = fake_claude(tmp_path, monkeypatch, {
        f"{name}:builder": {"write": {"bb.txt": "bb, and more\n"}, "reply": FIXED_REPORT},
        f"{name}:reviewer-behaviour": {"replies": [asks, passes], "block": str(flag),
                                       "block_call": 2},
        f"{name}:arbiter": {"reply": "- KEPT: behaviour: bb.txt:1: say more\n"},
    })  # fmt: skip
    _begin(root, capsys, "person")
    said = tmp_path / "loop.out"
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        start_new_session=True,
        stdout=said.open("w", encoding="utf-8"),
        stderr=subprocess.STDOUT,
    )
    started = Path(str(flag) + ".started")
    try:
        deadline = time.monotonic() + STARTED_WITHIN
        while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
            time.sleep(0.05)
        assert started.exists(), said.read_text(encoding="utf-8")[-2000:]
    finally:
        with contextlib.suppress(OSError):
            os.killpg(loop.pid, signal.SIGKILL)
        loop.wait(30)
    folder = _folder(trees[1])
    assert factory.patch_state(trees[1], folder)["state"] == "running"
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["change"], out.get("round")) == ("patch-check", name, 1), out
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees] and out["ejected"] == [], out
    own = _closes(root)[name]
    built = _git(root, "ls-tree", "-r", "--name-only", own, f".sdlc/work/{name}/build/")
    asks = [p for p in built.splitlines() if p.endswith(".ask.md") and "/patch-" in p]
    assert asks == [f".sdlc/work/{name}/build/patch-1.ask.md"], "no second round"
    builders = [c for c in calls() if c["agent"] == "builder"]
    assert len(builders) == 1, builders
    assert (root / "bb.txt").read_text(encoding="utf-8") == "bb, and more\n"


def _fixing_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """`_fixing()`, and a line more in the change's own file."""
    (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
    return _fixing(tree, folder, k, reading)


@needs_uv
def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    """581 R15: `train --stop` after change 2's round was amended in puts it back on its
    pre-train commit with the round's code carried onto it, its `Patched (patch-1):` paragraph
    kept, and nothing of change 1 below it brought along; a round still running is recorded
    stopped first, its edits left in the worktree."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=_named)
    pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][names[1]]["pre"]
    drive_train(factory, root, capsys, builder=_fixing_more, until=lambda r: r["next"] == "stack")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and not out.get("problems"), out
    bb = trees[1]
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert "Patched (patch-1): " in _git(bb, "log", "-1", "--format=%B")
    files = _git(bb, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    assert "bad.txt" not in files and "aa.txt" not in files, files
    assert _git(bb, "show", "HEAD:bb.txt") == "bb\nfixed"
    assert _git(bb, "status", "--porcelain") == "", "nothing left uncommitted"

    other = tmp_path / "running"
    other.mkdir()
    root, trees = _red_middle(other)
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "patch-check")
    bb = trees[1]
    pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][bb.name]["pre"]
    (bb / "bb.txt").write_text("bb\nmid-round\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    # 634 R2, R4, R8: back on its pre-train commit, the round's edit kept and never committed.
    assert not [p for p in out["problems"] if bb.name in p], out["problems"]
    folder = _folder(bb)
    now = factory.patch_state(bb, folder)
    assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nmid-round\n", "kept"
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert _git(bb, "status", "--porcelain") == "M bb.txt", "the round's edit alone, uncommitted"
    assert "Patched (patch-1): " not in _git(bb, "log", "-1", "--format=%B")
    entry = next(e for e in out["put_back"] if e["change"] == bb.name)
    assert entry["edits"]["paths"] == ["bb.txt"], entry
    assert _git(bb, "show", f"{entry['edits']['tree']}:bb.txt") == "bb\nmid-round"
    assert all(e["edits"] is None for e in out["put_back"] if e["change"] != bb.name), out


def _clashing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that rewrites the line change 1 changed, and claims a fix it didn't make."""
    (tree / "README.md").write_text("bb's one\ntwo\nthree\n", encoding="utf-8")
    return _claiming(tree, folder, k, reading)


@needs_uv
def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    """581 R15: a train round whose diff won't apply to its change's pre-train commit (it rewrote
    a line the change below it changed) leaves the branch at its stacked commit: `--eject`
    refuses naming the rounds, and `--stop` reports it as a problem, nothing reset; each ends
    with its own caller's way on (640)."""
    root = _narrow(tmp_path, SAYS_FAIL)
    trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    name = trees[1].name
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_clashing, until=lambda r: r["next"] == "eject"
    )
    assert (readings[-1]["change"], readings[-1]["cause"]) == (name, "patch"), readings[-1]
    head = _git(trees[1], "rev-parse", "HEAD")
    back = _back_of(root, name)
    by_hand = f"git -C {trees[1]} reset --keep {back[:12]}"
    num = name[:3]
    code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
    assert code == 1, out
    said = out["refusals"][0]
    assert "won't apply to its pre-train commit" in said and "(patch-1)" in said, out
    # 640: the eject's way on, the stacked commit named as what holds the rounds' code.
    assert by_hand in said and head[:12] in said, said
    assert f"train --eject {num} again" in said and f"/sdlc-factory:build {num}" in said, said
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    problem = next(p for p in out["problems"] if "won't apply" in p)
    # 640: the stop's way on, never an eject a stopped train can't run.
    assert by_hand in problem and head[:12] in problem, problem
    assert "train --eject" not in problem, problem
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"


# ------------------------------------------- a put-back keeps a stopped round's edits (634)


def _pre_of(root: Path, name: str) -> str:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["pre"]


def _back_of(root: Path, name: str) -> str:
    """The commit a put-back of change `name` returns it to, as the train's state has it."""
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    return factory.train._back_to(state["changes"][name])


@needs_uv
def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    """634 R1: a refusal of the put-back's own amend of the records is its `why`, nothing reset:
    `--eject` exits 1 with its words, `--stop` lists it as a problem. One from the eject's or the
    stop's own amend after the move is in that command's `problems`."""
    refused = "uncommitted outside the change's folder: stand-in.txt"
    real = factory.landing._amend_record

    def refusing(*args, **kwargs):
        return refused

    root, trees = _red_middle(tmp_path)
    name = trees[1].name
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "eject")
    head = _git(trees[1], "rev-parse", "HEAD")
    monkeypatch.setattr(factory.landing, "_amend_record", refusing)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
    assert code == 1 and refused in out["refusals"][0], out
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert any(name in p and refused in p for p in out["problems"]), out
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"

    def after_the_move(*args, **kwargs):
        if sys._getframe(1).f_code.co_name != "_put_back":
            return refused
        return real(*args, **kwargs)

    for way in ("eject", "stop"):
        monkeypatch.setattr(factory.landing, "_amend_record", real)
        where = tmp_path / way
        where.mkdir()
        root, trees = _red_middle(where)
        name = trees[1].name
        _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "eject")
        monkeypatch.setattr(factory.landing, "_amend_record", after_the_move)
        kwargs = {"eject": name} if way == "eject" else {"stop": True}
        code, out = _run(capsys, factory.train.cmd_train, root, **kwargs)
        assert code == 0, out
        assert any(refused in p for p in out["problems"]), (way, out)
        pre = _pre_of(root, name) if way == "eject" else None
        if pre:
            assert _git(trees[1], "rev-parse", "HEAD~1") == _git(trees[1], "rev-parse", f"{pre}~1")


def _stopping_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that edits the change's own file, then raises a decision, so its round stops."""
    (tree / "bb.txt").write_text("bb\nhalf-made\n", encoding="utf-8")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:
    """634 R3, R4, R8: `--eject` of a change whose train round stopped with an edit outside its
    folder puts it back on its pre-train commit, the edit kept uncommitted and never in a commit,
    its ejection records amended in, so the edit is the one path left dirty."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_stopping_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    pre = _pre_of(root, bb.name)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert (code, out["state"]) == (0, "ejected"), out
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert _git(bb, "status", "--porcelain") == "M bb.txt", "the stopped round's edit alone"
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nhalf-made\n"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert "Patched (patch-1): " not in _git(bb, "log", "-1", "--format=%B")
    rel = f".sdlc/work/{bb.name}"
    held = _git(bb, "ls-tree", "-r", "--name-only", "HEAD", f"{rel}/runs/").splitlines()
    for record in ("ejections.jsonl", "land-step.md", "land-train.md"):
        assert f"{rel}/runs/{record}" in held, (record, held)
    assert out["edits"]["paths"] == ["bb.txt"], out
    assert _git(bb, "show", f"{out['edits']['tree']}:bb.txt") == "bb\nhalf-made"


def _appending_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that adds a line under the one change 1 changed in `shared.txt`, then raises a
    decision: its round stops with the edit left, which applies three-way below the stack."""
    (tree / "shared.txt").write_text("aa's one\ntwo\nthree\nbb's line\n", encoding="utf-8")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
@pytest.mark.parametrize("below", [False, True], ids=["apart", "changed_below"])
def test_a_round_after_a_put_back_takes_in_the_stopped_train_rounds_edits(
    tmp_path, capsys, below
) -> None:
    """789 R11: a train round that stopped on a change the train then put back left its edit
    carried, uncommitted, onto the pre-train commit; the person's next round, done, takes it in
    where the stack below never changed the file, and `land` commits it with that round. Where
    the stack below changed the file, the carried edit differs from what the round stopped on,
    so it is refused as 780 refuses it, nothing moved."""
    root = _repo(tmp_path, "test ! -f bad.txt")
    (root / "shared.txt").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    _git(root, "add", "--", "shared.txt")
    _git(root, "commit", "-q", "-m", "a file two changes share")
    aa = {"aa.txt": "aa\n", "shared.txt": "aa's one\ntwo\nthree\n"} if below else {"aa.txt": "aa\n"}
    trees = [_ready(root, "aa", aa), _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
             _ready(root, "cc", {"cc.txt": "cc\n"})]  # fmt: skip
    bb, folder = trees[1], _folder(trees[1])
    _begin(root, capsys, "person")
    builder = _appending_halfway if below else _stopping_halfway
    drive_train(factory, root, capsys, builder=builder, until=lambda r: r["next"] == "eject")
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert (code, out["state"]) == (0, "ejected"), out
    path = "shared.txt" if below else "bb.txt"
    assert out["edits"]["paths"] == [path], out
    ledger = folder / "decisions.md"
    held = ledger.read_text(encoding="utf-8") if ledger.is_file() else "# Decisions\n\n"
    ledger.write_text(held + "- [x] R1 (person, patch): finish it\n", encoding="utf-8")
    code, out = _run(capsys, factory.patch_round.cmd_patch, bb, bb.name[:3], "R1")
    assert (code, out["round"]) == (0, 2), out
    (bb / "patched.txt").write_text("round 2's own\n", encoding="utf-8", newline="\n")
    ended = {"round": 2, "next": "done", "review": {"due": True}}
    assert factory.patch_round._record_patch_end(bb, folder, ended) is None
    head, status = _git(bb, "rev-parse", "HEAD"), _git(bb, "status", "--porcelain")
    code, out = _run(capsys, factory.landing.cmd_land, bb, bb.name[:3], "person")
    if below:
        said = f"{factory.landing.UNMADE_SAID}: shared.txt: remove each, then rerun the landing"
        assert (code, out.get("refusals")) == (1, [said]), out
        assert _git(bb, "rev-parse", "HEAD") == head
        assert _git(bb, "status", "--porcelain") == status
        return
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(bb, "show", "HEAD:bb.txt") == "bb\nhalf-made"
    assert "bb.txt" in factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8")


def _renaming_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that renames the change's own file with `git mv`, its round stopping."""
    if (tree / "bb.txt").exists():
        _git(tree, "mv", "bb.txt", "moved.txt")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_an_eject_never_commits_a_renamed_path_s_deletion(tmp_path, capsys) -> None:
    """634 R4, D2: a stopped round's `git mv bb.txt moved.txt` counts both paths as left edits,
    so `--eject` commits neither the old path's staged deletion nor the new path: both stay
    uncommitted on the pre-train commit, the stacked commit it would undo to still holds the old
    path, and the output's `edits` names both."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_renaming_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    pre = _pre_of(root, bb.name)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert (code, out["state"]) == (0, "ejected"), out
    kept = out["undo"].split()[-1]
    assert "bb.txt" in _git(bb, "ls-tree", "--name-only", kept).splitlines(), "never committed"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert not (bb / "bb.txt").exists(), "the rename's deletion kept in the worktree"
    assert (bb / "moved.txt").read_text(encoding="utf-8") == "bb\n"
    status = sorted(_git(bb, "status", "--porcelain", "--untracked-files=all").splitlines())
    assert [s.strip() for s in status] == ["?? moved.txt", "D bb.txt"], status
    assert out["edits"]["paths"] == ["bb.txt", "moved.txt"], out


def _fixing_then_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """Round 1 adds a line to the change's own file and leaves what the gate refuses."""
    (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
    return None


@needs_uv
def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    """634 R5, R4: a change with train round 1 done and amended in, and round 2 running with an
    edit to the same file, is put back with round 1's code amended into its pre-train commit under
    its `Patched (patch-1):` paragraph, and round 2's edit uncommitted on top."""
    root = _narrow(tmp_path, "test ! -f bad.txt")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    bb = trees[1]
    _begin(root, capsys, "person")
    drive_train(
        factory, root, capsys, builder=_fixing_then_more,
        until=lambda r: r["next"] == "patch-build" and r.get("round") == 2,
    )  # fmt: skip
    assert 1 in factory.patch_round.patch_amended(bb, _folder(bb))
    pre = _pre_of(root, bb.name)
    (bb / "bb.txt").write_text("bb\nfixed\nleft\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and not out["problems"], out
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    message = _git(bb, "log", "-1", "--format=%B")
    assert "Patched (patch-1): " in message and "Patched (patch-2): " not in message, message
    assert _git(bb, "show", "HEAD:bb.txt") == "bb\nfixed", "round 1 carried and committed"
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nfixed\nleft\n", "round 2 kept"
    assert _git(bb, "status", "--porcelain") == "M bb.txt"
    entry = next(e for e in out["put_back"] if e["change"] == bb.name)
    assert entry["edits"]["paths"] == ["bb.txt"], entry


def _clashing_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that rewrites the line change 1 changed, then raises a decision: its round
    stops with the edit left."""
    (tree / "README.md").write_text("bb's one\ntwo\nthree\n", encoding="utf-8")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    """634 R6: a stopped round's uncommitted edit that won't apply three-way to its change's
    pre-train commit (it rewrote a line the change below it changed) moves nothing: `--eject`
    exits 1 naming the path and the way on, `--stop` reports it as a problem with a stop's way on
    (640), HEAD and the edit as they were."""
    root = _narrow(tmp_path, SAYS_FAIL)
    trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_clashing_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    head = _git(bb, "rev-parse", "HEAD")
    by_hand = f"git -C {bb} reset --keep {_back_of(root, bb.name)[:12]}"
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert code == 1, out
    said = out["refusals"][0]
    assert "README.md" in said and f"train --eject {bb.name[:3]} again" in said, said
    assert str(bb) in said and by_hand not in said, said
    assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
    assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    problem = next(p for p in out["problems"] if bb.name in p and "README.md" in p)
    # 640: the stop's way on, the branch put back by hand, never an eject.
    assert by_hand in problem and "train --eject" not in problem, problem
    assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
    assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"


@needs_uv
def test_a_refused_reset_gives_the_edits_back(tmp_path, capsys, monkeypatch) -> None:
    """634 R7: the train state names the put-back's undo (`put_back_from`: the stacked commit, the
    worktree's tree, the left paths) before the branch moves; a reset git refuses after the left
    paths were cleared writes them back as they were, and the `why` names the tree and paths."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "patch-check")
    (bb / "bb.txt").write_text("bb\nmid-round\n", encoding="utf-8")
    (bb / "new.txt").write_text("new\n", encoding="utf-8")
    before = {p: (bb / p).read_bytes() for p in ("bb.txt", "new.txt")}
    status = _git(bb, "status", "--porcelain", "--", "bb.txt", "new.txt")
    head = _git(bb, "rev-parse", "HEAD")
    seen = []
    real = factory.landing._git_run

    def refusing(tree, args, **kwargs):
        if args[:3] == ["reset", "-q", "--keep"]:
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            seen.append(state["changes"][bb.name].get("put_back_from"))
            return subprocess.CompletedProcess(args, 1, "", "refused by the test")
        return real(tree, args, **kwargs)

    monkeypatch.setattr(factory.landing, "_git_run", refusing)
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    undo = seen[-1]
    assert undo and undo["commit"] == head and undo["paths"] == ["bb.txt", "new.txt"], seen
    problem = next(p for p in out["problems"] if bb.name in p)
    assert undo["tree"] in problem and "new.txt" in problem, problem
    after = {p: (bb / p).read_bytes() if (bb / p).exists() else None for p in before}
    assert after == before, "given back byte for byte"
    assert _git(bb, "status", "--porcelain", "--", "bb.txt", "new.txt") == status


def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
    """639: a left path the put-back's target lacks, under a parent that is a symlink out of the
    worktree, is never removed: `_clear()` refuses naming it before it removes any other path,
    `_give_back()` says it couldn't give them all back, and the file outside survives. A symlink
    at the left path itself is removed as a link, never followed."""
    root = _repo(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "b").write_text("outside\n", encoding="utf-8")
    (root / "a").symlink_to(outside, target_is_directory=True)
    _git(root, "add", "a")
    _git(root, "commit", "-q", "-m", "a symlink out")
    kept = _git(root, "rev-parse", "HEAD")
    (root / "0.txt").write_text("left\n", encoding="utf-8")
    why = factory.train._clear(root, kept, ["0.txt", "a/b"])
    assert why and "a/b" in why, why
    assert (outside / "b").read_text(encoding="utf-8") == "outside\n"
    assert (root / "0.txt").is_file(), "nothing removed before every path was checked"
    said = factory.train._give_back(root, f"{kept}^{{tree}}", ["a/b"], [], "refused")
    assert "couldn't give them all back" in said and "a/b" in said, said
    assert (outside / "b").is_file()
    (root / "l").symlink_to(outside, target_is_directory=True)
    assert factory.train._clear(root, kept, ["l"]) is None
    assert not (root / "l").is_symlink() and (outside / "b").is_file()


def test_a_left_path_turned_directory_gives_a_why_not_a_traceback(tmp_path) -> None:
    """639: a left path the put-back's target lacks that is a directory in the worktree is never
    removed: `_clear()` returns why naming it and `_give_back()` says it couldn't give them all
    back, rather than raising out of `unlink`."""
    root = _repo(tmp_path)
    kept = _git(root, "rev-parse", "HEAD")
    (root / "d").mkdir()
    (root / "d" / "f").write_text("f\n", encoding="utf-8")
    why = factory.train._clear(root, kept, ["d"])
    assert why and "d" in why.split(":")[-1], why
    said = factory.train._give_back(root, f"{kept}^{{tree}}", ["d"], [], "refused")
    assert "couldn't give them all back" in said, said
    assert (root / "d" / "f").is_file()


@needs_uv
def test_amend_record_leaves_what_it_is_told_to(tmp_path, capsys) -> None:
    """634 R9: a dirty path `leave` names is neither refused nor staged, and alone makes no amend;
    every other path outside the change's folder is refused as before."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    folder = _folder(tree)
    amend = factory.landing._amend_record
    head = _git(tree, "rev-parse", "HEAD")
    (tree / "lone.txt").write_text("lone\nleft\n", encoding="utf-8")
    assert amend(tree, folder, leave=["lone.txt"]) is None
    assert _git(tree, "rev-parse", "HEAD") == head, "a left path alone makes no amend"
    (tree / "stray.txt").write_text("stray\n", encoding="utf-8")
    said = amend(tree, folder, leave=["lone.txt"])
    assert said and "stray.txt" in said and "lone.txt" not in said, said
    (tree / "stray.txt").unlink()
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "record.md").write_text("a record\n", encoding="utf-8")
    _git(tree, "add", "lone.txt")
    assert amend(tree, folder, leave=["lone.txt"]) is None
    assert _git(tree, "rev-parse", "HEAD") != head, "the record amended in"
    assert _git(tree, "show", "HEAD:lone.txt") == "lone", "the left path never committed"
    assert (tree / "lone.txt").read_text(encoding="utf-8") == "lone\nleft\n"
    assert _git(tree, "status", "--porcelain") == "M lone.txt", "left in the worktree, unstaged"
    assert "lone.txt" in amend(tree, folder), "unnamed, it is refused as before"


@pytest.mark.portable
def test_every_train_step_has_its_commands() -> None:
    """581 R17: a train round's steps (`patch` and each `ROUND_STEPS` names) are in `TRAIN_STEPS`,
    and `RUN_STEPS` pins each one's commands, every one a command of `factory.py`; each next
    `patch-verdicts` names is a `PATCH_STEPS` step with a train step of its own; `PATCH_STEPS`
    has `check` and `arbitrate`, and `run_records.LAND_STEPS` has `patch`."""
    rounds = {"patch", *factory.train.ROUND_STEPS.values()}
    assert rounds == {"patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                      "patch-mend", "patch-end"}  # fmt: skip
    assert rounds <= set(factory.train.TRAIN_STEPS), rounds - set(factory.train.TRAIN_STEPS)
    for step in factory.train.TRAIN_STEPS:
        for argv in factory.train.RUN_STEPS.get(step, ()):
            assert argv[0] in factory.COMMANDS, (step, argv)
    assert rounds <= set(factory.train.RUN_STEPS), rounds - set(factory.train.RUN_STEPS)
    assert set(factory.train.ROUND_STEPS) <= set(factory.PATCH_STEPS)
    assert {"check", "arbitrate"} <= set(factory.PATCH_STEPS)
    assert "patch" in factory.run_records.LAND_STEPS


def _paired_round(tree: Path, name: str, other: str, side: str, began: str) -> None:
    """Change `name`'s first train round, begun at `began`, opened beside `other`'s as `side`
    (`ABOVE` for the lower's, `BELOW` for the upper's), its ask vouched as `open_train_round()`
    writes one."""
    folder = _folder(tree)
    text = (f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
            f"OPENED-BY: train {began}\nPAIRED-{side}: {other}\n")  # fmt: skip
    ask = factory.patch_path(folder, 1, "ask")
    ask.parent.mkdir(parents=True, exist_ok=True)
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")


def test_a_pair_compares_a_done_round_by_what_it_made(tmp_path, monkeypatch) -> None:
    """814 R11: a train compares two paired rounds by what each made: the lower round, recorded
    done, whose path was put back by hand in its worktree since, still made that path, so the
    upper round that changed it too is set aside (`patch-aside`, the path `shared`)."""
    root = _repo(tmp_path)
    low = _ready(root, "low", {"low.txt": "low\n"})
    up = _ready(root, "up", {"up.txt": "up\n"})
    began = "2026-12-31T00:00Z"
    _paired_round(low, low.name, up.name, "ABOVE", began)
    _paired_round(up, up.name, low.name, "BELOW", began)
    (low / "shared.txt").write_text("the lower's\n", encoding="utf-8", newline="\n")
    ended = {"round": 1, "next": "done", "review": {"due": False}}
    assert factory.patch_round._record_patch_end(low, _folder(low), ended) is None
    (low / "shared.txt").unlink()  # put back by hand, as the round's opening tree held it
    (up / "shared.txt").write_text("the upper's\n", encoding="utf-8", newline="\n")
    done = {"next": "patch-end", "round": 1}
    monkeypatch.setattr(factory.train, "_round_step", lambda tree, folder, state, cfg: done)
    state = {"began": began, "changes": {low.name: {}, up.name: {}}}
    trees = {low.name: low, up.name: up}
    cfg = factory.load_config(root)[0]
    step = factory.train._pair_step(state, cfg, trees, low.name, up.name, done)
    assert step == {"change": up.name, "step": {"next": "patch-aside", "round": 1,
                                                 "shared": ["shared.txt"]}}, step  # fmt: skip
