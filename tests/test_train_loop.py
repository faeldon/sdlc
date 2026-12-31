"""147: the loop, `train --run`, takes each step a reading names, stops and resumes, and cancels
between steps; acceptance checks run as stacked (185); and the landing runs once on the yes (632).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
import shlex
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
    _recorded,
    needs_uv,
)
from train_driver import drive_train, fake_claude, meet, verdict
from train_helpers import (
    REVIEWED,
    SCRIPT,
    STARTED_WITHIN,
    _answers,
    _begin,
    _closes,
    _config,
    _conflicting,
    _failed,
    _first_parent,
    _git,
    _keeping,
    _loop,
    _move,
    _ready,
    _repo,
    _resolving,
    _run,
    _state_file,
    _step,
    _stubbed_loop,
    _three,
    _to_the_stack,
    _train_entry,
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


# ------------------------------------------------------------- the loop: train --run (147)
KEEPS = "VERDICT: CHANGES\n- CHANGE: bb.txt:1: say more\n\n## Evidence\n$ true\nexit: 0\n"


def _committed_step(root: Path, name: str) -> dict:
    """The `runs/land-step.md` a landed change's own commit holds."""
    own = _closes(root)[name]
    return factory.run_records.read_land_step(
        _git(root, "show", f"{own}:.sdlc/work/{name}/{factory.run_records.LAND_STEP.as_posix()}")
    )


@needs_uv
@pytest.mark.parametrize(
    "record, n", [("gate", 2), ("build", 2), ("gate", 1)], ids=["gate", "build", "gate-of-one"]
)
def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    """199 R5: a green `build/land-1.gate.md` (or `.build.md`) written by hand on the tip's stacked
    commit is never copied into the train's state: `train --run` stops, naming it, and closes
    nothing. 217 R4: a train of one too."""
    build = '\nbuild = "true"\n' if record == "build" else ""
    root = _repo(tmp_path, check="true")
    if build:
        (root / ".sdlc" / "config.toml").write_text(
            _config('[commands]\ncheck = "true"' + build), encoding="utf-8"
        )
        _git(root, "commit", "-qam", "build")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")[:n]]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    want = "build" if build else "gate"
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == want)
    assert readings[-1]["next"] == want and readings[-1]["change"] == trees[-1].name, readings[-1]
    tip = trees[-1]
    stacked = readings[-1]["changes"][tip.name]["stacked"]
    path = _folder(tip) / "build" / f"land-1.{record}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(
        f"{record.upper()}: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
        f"Build: {stacked[:16]}\nExit: 0\n",
        encoding="utf-8",
        newline="\n",
    )
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    said = json.dumps(out)
    assert f"build/land-1.{record}.md isn't a record the script wrote" in said, out
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    kept = state["gates"] if record == "gate" else state.get("builds", [])
    assert not [g for g in kept if g["change"] == tip.name], kept


@needs_uv
@pytest.mark.real_processes
def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    """147 R2: each step the loop takes is recorded by its command in the change's
    `runs/land-step.md`, which each landed commit holds as `close` with its place in the train;
    the loop says each step on stderr, one line a step."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    calls = fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert code == 0, out
    # 349 R9: through real child processes, no agent a step started held either loop's marker.
    assert calls() and [c for c in calls() if c["markers"]] == [], calls()
    lines = err.splitlines()
    for step, tree in (
        ("commit", trees[0]),
        ("commit", trees[1]),
        ("stack", trees[1]),
        ("gate", trees[1]),
        ("review", trees[1]),
        ("close", trees[0]),
        ("close", trees[1]),
    ):
        assert any(ln.startswith(f"train: {step} {tree.name}") for ln in lines), (step, err)
    for k, tree in enumerate(trees, 1):
        step = _committed_step(root, tree.name)
        assert step["step"] == "close" and step["train"] == {"k": k, "n": 2}, step
    review = _git(
        root,
        "show",
        f"{_closes(root)[trees[1].name]}:.sdlc/work/{trees[1].name}/reviews/land-1/behaviour.md",
    )
    assert review.startswith("VERDICT: PASS"), review


@pytest.mark.portable
def test_the_loop_runs_only_its_named_commands() -> None:
    """147 R3: `RUN_STEPS` names exactly the commands the loop may run; never `cases` or
    `--stop`, `--eject` only as the gate's step, and since 185 `accept` only as stacked and
    cleared (`_run_plan()`), the approver's `land-checks`, and `gate --land --build`."""
    commands = {" ".join(argv) for argvs in factory.train.RUN_STEPS.values() for argv in argvs}
    assert commands == {
        "land {change} --by {by}",
        "resolve {change} --onto {onto}",
        "agent {change} --task train-resolve",
        "resolve {change} --continue",
        "gate {change} --land",
        "train --eject {change}",
        "agent {change} --task land-review --role {role}",
        "agent {change} --task land-arbitrate",
        "agent {change} --task land-mend --role {role}",
        "land {change} --close",
        "accept {change}",
        "agent {change} --task land-checks",
        "gate {change} --land --build",
        # A train round behind the landing's yes (581 R17).
        "train --patch {change}",
        "agent {change} --task patch",
        "gate {change} --patch",
        "agent {change} --task patch-review --role {role}",
        "agent {change} --task patch-fix",
        "agent {change} --task patch-arbitrate",
        "agent {change} --task patch-mend --role {role}",
        "patch-verdicts {change} --record",
        "land {change} --patched",
        # A pair's upper round set aside, its code put back (614 R8).
        "train --aside {change}",
        # The marshal's ruling (596 R18), and nothing else for its step.
        "agent {change} --task marshal",
    }, commands
    assert factory.train.RUN_STEPS["marshal"] == (("agent", "{change}", "--task", "marshal"),)
    assert "marshal" in factory.train.TRAIN_STEPS
    # A gate's fault in autopilot's train, and a change the marshal put back (596 R10).
    assert factory.train.RUN_EJECTS == ("gate", "marshal")
    # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
    assert set(factory.train.RUN_STOPS) == {"accept", "stop", "reask"}


@pytest.mark.portable
def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
    and no agent. The stop names the change, each role and that a fresh session is a paid run,
    and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
    verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    assert code == 1 and ran == [], out
    stopped = out["stopped"]
    assert stopped["next"] == "reask" and stopped["change"] == "002-bb", stopped
    assert "002-bb" in stopped["reason"] and "behaviour" in stopped["reason"], stopped
    assert "code" in stopped["reason"] and "paid" in stopped["reason"], stopped
    for role in ("behaviour", "code"):
        assert f"factory.py agent 002 --task land-reask --role {role}" in stopped["way_on"]
    assert "/sdlc-factory:land" in stopped["way_on"] and "leave 002 out" in stopped["way_on"]
    assert not out["ejected"], out
    assert "reask" not in factory.train.RUN_STEPS and "reask" in factory.train.RUN_STOPS


@pytest.mark.portable
def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    """171 R13 (nit 2026-11-18-70): a step whose command exits non-zero stops the loop, naming
    the exit, and runs nothing after it."""
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"), {"code": 2})
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["next"] == "commit" and out["stopped"]["reason"] == "exit 2", out
    assert factory.train.PUT_BACK in out["stopped"]["way_on"], out


@pytest.mark.portable
@pytest.mark.parametrize("ends", ["done", "stopped"])
def test_the_loops_end_carries_each_closes_released_problem(
    tmp_path, capsys, monkeypatch, ends
) -> None:
    """764 (2026-12-31-23): each `land --close` that couldn't read the holds it released gives a
    `released_problem`, which the loop's final JSON holds, each named by its change, whether the
    landing finished or stopped; with none, the key isn't there."""
    first = {"released": [{"change": "009-held"}], "released_problem": "couldn't read: gone"}
    later = [{"next": "done"}] if ends == "done" else [_step("close", change="003-cc")] * 2
    readings = iter([_step("close"), _step("close", change="003-cc"), *later])
    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
    answers = iter([first, {"released_problem": "a hold won't read"}, {}])
    monkeypatch.setattr(factory.train, "_run_group", lambda main, members: [
        {"argv": argv, "code": 0, "said": "", "out": next(answers, {})} for argv, _ in members
    ])  # fmt: skip
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert ("stopped" in out) == (ends == "stopped") and code == (ends == "stopped"), out
    assert out["released"] == [{"change": "009-held"}], out
    said = "002-bb: couldn't read: gone; 003-cc: a hold won't read"
    assert out.get("released_problem") == said, out
    readings = iter([_step("close"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
    monkeypatch.setattr(factory.train, "_run_group", lambda main, members: [
        {"argv": argv, "code": 0, "said": "", "out": {"released": []}} for argv, _ in members
    ])  # fmt: skip
    assert factory.train._run_loop(tmp_path) == 0
    assert "released_problem" not in json.loads(capsys.readouterr().out)


# Git's own words when another git process holds the index (268).
LOCKED = (
    "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\n"
    "Another git process seems to be running in this repository"
)


@pytest.mark.portable
def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    """268: a step that fails on git's lock (`index.lock` held by another git process) is run
    again after a wait, and the train goes on when it then succeeds."""
    locked = {"code": 1, "out": {"state": "refused", "refusals": [LOCKED]}}
    ran = _answers(monkeypatch, [locked, {}])
    readings = iter([_step("commit"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and out["done"], out
    assert [m[0][0] for m in ran] == [["land", "002-bb", "--by", "auto"]] * 2, ran


@pytest.mark.portable
def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    tmp_path, capsys, monkeypatch
) -> None:
    """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
    as the cause, and the way on is to rerun the landing, never to eject or put back."""
    locked = {"code": 1, "said": LOCKED}
    ran = _answers(monkeypatch, [locked])
    readings = iter([_step("stack", onto="main"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and len(ran) == factory.train.LOCK_TRIES > 1, (out, ran)
    stopped = out["stopped"]
    assert "another git process" in stopped["reason"] and "index.lock" in stopped["reason"], out
    assert factory.train.RERUN in stopped["way_on"], out
    assert "eject" not in stopped["way_on"] and factory.train.PUT_BACK not in stopped["way_on"]


@pytest.mark.portable
def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
    it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

    def said(argv: list[str], **kw) -> dict:
        return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

    met = factory.train._met_lock
    assert met(said(["land", "002-bb"])), "a landing command's stderr"
    assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    assert met(problem), "a problem the script words is never the host's output"
    assert not met(said(["land", "002-bb"], code=0)), "a step that succeeded met nothing"
    ran = _answers(monkeypatch, [{"code": 1, "said": LOCKED}, {}])
    readings = iter([_step("gate"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert (code, out.get("done")) == (0, True) and len(ran) == 1, (out, ran)


@pytest.mark.portable
def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """268: a refusal that isn't git's lock stops the loop at once, as before: one try."""
    refused = {"code": 1, "out": {"refusals": ["sdlc.py ship refused: a stray file"]}}
    ran = _answers(monkeypatch, [refused, {}])
    readings = iter([_step("commit"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["reason"] == "sdlc.py ship refused: a stray file", out


@pytest.mark.portable
def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: an agent whose JSON holds `problem`, though it exited 0, stops the loop, naming
    the problem."""
    problem = {"out": {"problem": "the arbiter's reply holds no KEPT or DROPPED line"}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("arbitrate"), problem)
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["reason"] == problem["out"]["problem"], out


@pytest.mark.portable
def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: `resolve` named with no conflicted file stops the loop before any agent starts,
    telling the person to run git status in the change's worktree."""
    reading = _step("resolve", files=[])
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, reading)
    assert code == 1 and ran == [], (out, ran)
    assert "with no conflicted file" in out["stopped"]["reason"], out
    assert out["stopped"]["way_on"].startswith("run git status in its worktree"), out


@pytest.mark.portable
def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: a train that reads `stop` (past `land.moves`) stops the loop with the train's own
    reason, and the way on puts every change not landed back."""
    why = "main moved 4 times while landing, past land.moves (3)"
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("stop", reason=why))
    assert code == 1 and ran == [], (out, ran)
    assert out["stopped"]["reason"] == why, out
    assert factory.train.PUT_BACK in out["stopped"]["way_on"], out


@needs_uv
def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None:
    """147 R3: a change with an acceptance check not yet run stops the loop at its commit, whose
    `before` names `accept`; the loop never runs it, so `build/land-accept.md` is never written."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "checked", {"checked.txt": "checked\n"})
    (_folder(tree) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## Its file\n\n```sh\ntest -f checked.txt\n```\n",
        encoding="utf-8",
    )
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys, "person")
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "commit", out
    assert out["stopped"]["change"] == tree.name and "accept" in out["stopped"]["way_on"], out
    assert not (_folder(tree) / "build" / "land-accept.md").exists(), "accept never ran"
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B"), "nothing committed"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    """147 R4, R2: over a base that moved, the landing reviewer of change one keeps a change: the
    loop exits naming `eject`, cause `review`, change one, its reason and the way on, recorded as
    a `stop` in one's `runs/land-step.md`; one is still at its stacked commit, and nothing is
    closed. Then it resumes, re-stacking two past one and landing it (two changes, 310)."""
    root, trees = _three(tmp_path, check="true", n=2)
    _move(root, 1)  # so change one moves, and its landing round is reviewed
    one = trees[0].name
    fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{one}:reviewer-behaviour": {"reply": KEEPS.replace("bb.txt", "aa.txt")},
            f"{one}:arbiter": {"reply": "- KEPT: behaviour: aa.txt:1: say more\n"},
        },
    )
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", one), out
    assert "kept 1 change" in stopped["reason"], stopped
    assert "/sdlc-factory:land" in stopped["way_on"] and "train --stop" in stopped["way_on"]
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert _git(trees[0], "rev-parse", "HEAD") == reading["changes"][one]["stacked"]
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    step = factory.run_records.read_land_step(
        (_folder(trees[0]) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]

    # 147 R5, R16: the person's `train --eject <one>` keeps the cause, then `train --run`
    # re-stacks two past it and lands it, its exit listing one's ejection with that cause.
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=one)
    assert code == 0 and ejected["cause"] == "review", ejected
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[1].name]
    assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(one, "review")]
    assert _first_parent(root)[0] == f"Close {trees[1].name}"


@needs_uv
def test_a_refusal_whose_cause_is_removed_resumes_at_its_step(tmp_path, capsys, monkeypatch):
    """147 R4, 400 R8: a step command that refuses stops the loop with its words; with its cause
    removed by hand, the rerun's reading names the step it refused again (`stack`), not an
    ejection, and the train lands all three with no new question."""
    root, trees = _three(tmp_path, check="true")
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
    tree = Path(out["worktree"])
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "stack", out
    assert out["stopped"]["reason"].startswith("uncommitted outside"), out
    (tree / "stray.txt").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", tree.name), reading
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), (out, err)
    assert out["landed"] == [t.name for t in trees] and not out["ejected"], out


@needs_uv
def test_a_refused_commit_whose_stray_is_removed_commits(tmp_path, capsys) -> None:
    """400 R8 (#394): a `commit` refused on an untracked file outside the change's folder
    (`_ship_args()`) reads `eject` while the file is there; removed, the reading names `commit`
    again, and the landing commits."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _failed(root, tree.name), "the train is told"
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    (tree / "stray.txt").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


@needs_uv
def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
    """400 R8: a rerun after a refusal with nothing in the worktree changed reads `eject`, cause
    `refusal`, its reason the refusal's words and that nothing changed since."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
    failed = _failed(root, tree.name)
    for _ in range(2):
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        said = f"{failed}: nothing in its worktree changed since it refused"
        assert reading["reason"] == said, reading


@needs_uv
def test_a_refusal_records_its_worktree_print(tmp_path, capsys) -> None:
    """400 R7: a refusal stores its worktree's print beside `failed`, whether a rebase was under
    way, and no retry: the same worktree refused twice prints the same, a rewrite of
    `runs/land-step.md` included, and a stray changes it."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    folder = _folder(tree)
    _begin(root, capsys, "person")
    factory.train._train_fail(tree, folder, "the first refusal")
    first = _train_entry(root, tree.name)
    assert first["failed_print"] and first["failed_in_rebase"] is False, first
    assert first["retried"] is None, first
    factory._record_land(tree, folder, "stop", ["another line"])
    factory.train._train_fail(tree, folder, "the second refusal")
    assert _train_entry(root, tree.name)["failed_print"] == first["failed_print"]
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    factory.train._train_fail(tree, folder, "the third refusal")
    assert _train_entry(root, tree.name)["failed_print"] != first["failed_print"]


@needs_uv
def test_a_refusal_fixed_in_the_uncommitted_folder_is_retried(tmp_path, capsys) -> None:
    """538 (#530): a `commit` refused on the change's own `intent.md`, untracked until that step,
    reads `eject` until the file is edited, then names `commit` again, and the landing commits."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    intent = _folder(tree) / "intent.md"
    whole = intent.read_text(encoding="utf-8")
    broken = "".join(ln for ln in whole.splitlines(True) if not ln.startswith("origin:"))
    assert broken != whole
    _begin(root, capsys, "person")
    intent.write_text(broken, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "origin" in " ".join(out["refusals"]), out
    refused = _train_entry(root, tree.name)["failed_print"]
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    intent.write_text(whole, encoding="utf-8", newline="\n")
    assert factory.train._worktree_print(tree, _folder(tree)) != refused
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out


@needs_uv
def test_the_worktree_print_reads_untracked_files_and_never_runs(tmp_path) -> None:
    """538: an edit to any untracked file, a stray's included, changes the print; one under the
    change's `runs/` doesn't, nor does what a link points at, only where it points. A nested
    repo, which git lists as a directory, still leaves a print."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    folder = _folder(tree)
    away = tmp_path / "away.txt"
    away.write_text("outside\n", encoding="utf-8")
    (tree / "link").symlink_to(away)
    (tree / "dangling").symlink_to(tmp_path / "nowhere")
    (tree / "nested").mkdir()
    _git(tree / "nested", "init", "-q")
    (tree / "nested" / "inside.txt").write_text("its own\n", encoding="utf-8")
    assert ("??", "nested/") in factory.landing._status_entries(tree), "listed as a directory"
    factory._record_land(tree, folder, "stop", ["one line"])

    def now() -> str:
        said = factory.train._worktree_print(tree, folder)
        assert said
        return said

    first = now()
    factory._record_land(tree, folder, "stop", ["another line"])
    away.write_text("edited outside\n", encoding="utf-8")
    assert now() == first
    (tree / "lone.txt").write_text("edited\n", encoding="utf-8")
    second = now()
    assert second != first
    (tree / "link").unlink()
    (tree / "link").symlink_to(tmp_path / "nowhere")
    assert now() != second


@needs_uv
def test_the_worktree_print_is_none_when_a_listed_file_is_gone(tmp_path, monkeypatch) -> None:
    """538: an untracked file git listed that can't be read leaves nothing to compare (400 R11)."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    entries = [*factory.landing._status_entries(tree), ("??", "gone.txt")]
    monkeypatch.setattr(factory.landing, "_status_entries", lambda root, olds=False: entries)
    assert factory.train._worktree_print(tree, _folder(tree)) is None


@needs_uv
@pytest.mark.parametrize("how", ["no-print", "unreadable"])
def test_a_refusal_with_no_print_stays_an_eject(tmp_path, capsys, monkeypatch, how) -> None:
    """400 R11: a refusal with no `failed_print` (a state written before it was kept), or a print
    git can't read now, reads `eject` as before, its reason the refusal's words alone."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    factory.train._train_fail(tree, _folder(tree), "an old refusal")
    if how == "no-print":
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"][tree.name].pop("failed_print")
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    else:
        monkeypatch.setattr(factory.train, "_worktree_print", lambda tree, folder: None)
    (tree / "other.txt").write_text("changed since\n", encoding="utf-8")
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    assert reading["reason"] == "an old refusal", reading


@needs_uv
@pytest.mark.parametrize("cause", ["gate", "review"])
@pytest.mark.usefixtures("ejecting")
def test_a_gate_or_review_fault_is_never_retried(tmp_path, capsys, cause) -> None:
    """400 R9: only a refusal is retried: a change at fault in a red tip, or one its landing
    review stops, reads the same `eject` after its worktree is edited."""
    if cause == "gate":
        root, trees = _three(tmp_path, check="test ! -f bb.txt")
        _begin(root, capsys)
        review = arbitrate = None
    else:
        root, trees = _three(tmp_path, check="true")
        _begin(root, capsys)
        review, arbitrate = _keeping(trees[1].name)
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           until=lambda r: r.get("next") == "eject")  # fmt: skip
    first = readings[-1]
    assert (first["next"], first["change"], first["cause"]) == ("eject", trees[1].name, cause)
    (trees[1] / "note.txt").write_text("edited by hand\n", encoding="utf-8")
    code, again = _run(capsys, factory.train.cmd_train, root)
    keys = ("next", "change", "cause", "reason")
    assert {k: again[k] for k in keys} == {k: first[k] for k in keys}, again


@needs_uv
def test_a_retried_resolution_runs_only_resolve_continue(tmp_path, capsys) -> None:
    """400 R10: a fresh stack's conflict goes to the resolver; a refused `resolve --continue`
    whose cause is removed while that rebase is still under way reads `resolve` with `retried`,
    for which the loop runs `resolve --continue` alone, and it goes on."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    fresh = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")[-1]
    assert not fresh.get("retried"), fresh
    groups, _ = factory.train._run_plan(root, fresh)
    assert [g[0][0][0] for g in groups] == ["agent", "resolve"], "a fresh stack resolves afresh"
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    assert _train_entry(root, tree.name)["failed_in_rebase"] is True
    backup.unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"], reading["retried"]) == ("resolve", tree.name, True)
    groups, stop = factory.train._run_plan(root, reading)
    assert stop is None and [[argv for argv, _ in g] for g in groups] == [
        [["resolve", tree.name, "--continue"]]
    ], groups
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert not _train_entry(root, tree.name).get("retried"), "cleared once it finished"


@needs_uv
def test_a_train_names_a_readiness_refusal_as_its_cause(tmp_path, capsys) -> None:
    """212: a change the landing can no longer take when the train reads it (its decision gone,
    so `_land_readiness()` refuses it) is named for ejection with cause `refusal`, which the loop
    leaves to the person, never `review` or `gate`, which it doesn't."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (_folder(tree) / "decision.md").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    assert reading["cause"] == "refusal" and "isn't ready" in reading["reason"], reading
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B"), "nothing committed"


@needs_uv
def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    """147 R4: a close whose push is refused has landed the change, and stops the loop with
    close's own words. The remote refuses the push itself (685 R8: one that can't be read is
    refused before the merge now)."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "config.toml").write_text(
        _config('[git]\npush = ["close"]\n'), encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "push on close")
    bare = tmp_path / "origin.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    hook = bare / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\necho 'no pushes today' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and (stopped["next"], stopped["change"]) == ("close", trees[0].name), out
    assert "/sdlc:publish" in stopped["way_on"], stopped
    assert out["landed"] == [trees[0].name], "the change has landed"
    assert _first_parent(root)[0] == f"Close {trees[0].name}"


HELD = """## [2026-12-01-1] [nit] Held to close

A nit held to close.

Theme: docs
Paths: docs/a.md
Cost: S
Value: low
Raised by: 000-earlier (correctness)
"""


def test_a_rerun_finishes_a_local_close_stopped_past_its_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """Bug 2026-12-31-53 (792 R2, R4), landing on the local base: the first change's close stops at
    its worktree's removal, after its `Close` commit and before its push. The stop says it landed,
    what is left and that a rerun finishes it; the rerun's `finish` runs close again, which removes
    the worktree and branch and pushes the base once; then the next change closes."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "config.toml").write_text(
        _config('[git]\npush = ["close"]\n'), encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "push on close")
    bare = tmp_path / "origin.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    held = {"aa.txt": "aa\n", ".sdlc/work/001-aa/entries.md": f"# Entries\n\n{HELD}"}
    trees = [_ready(root, "aa", held), _ready(root, "bb", {"bb.txt": "bb\n"})]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    pushed: list[str] = []
    push = sdlc.closing._push

    def counting(home, where, ref):
        pushed.append(_git(home, "log", "-1", "--format=%s", "main"))
        return push(home, where, ref)

    monkeypatch.setattr(sdlc.closing, "_push", counting)
    remove, failed = sdlc.closing._step_remove_worktree, []

    def once(c):
        if c.branch == trees[0].name and not failed:
            failed.append(c.branch)
            return "the worktree was busy"
        return remove(c)

    monkeypatch.setattr(sdlc.closing, "_step_remove_worktree", once)
    code, out, _ = _loop(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and (stopped["next"], stopped["change"]) == ("close", trees[0].name), out
    assert "001-aa has landed on main" in stopped["reason"], stopped
    assert "remove worktree, delete branch" in stopped["reason"], stopped
    assert "the worktree was busy" in stopped["reason"], stopped
    assert "rerun /sdlc-factory:land, which finishes it" in stopped["way_on"], stopped
    assert out["landed"] == [trees[0].name] and trees[0].is_dir() and not pushed, out
    code, out, said = _loop(root, capsys)
    assert code == 0 and out.get("done") and out["landed"] == [t.name for t in trees], out
    assert f"train: finish {trees[0].name}" in said, said
    assert not trees[0].exists() and not _git(root, "branch", "--list", trees[0].name)
    assert pushed.count(f"Close {trees[0].name}") == 1, pushed
    assert _git(bare, "log", "--format=%s", "main").count(f"Close {trees[0].name}") == 1
    register = _git(root, "show", "main:.sdlc/work/inbox.md")
    assert "[2026-12-01-1] [nit] Held to close" in register, register


@needs_uv
def test_train_run_stops_when_nothing_moves(tmp_path, capsys, monkeypatch) -> None:
    """147 R4: the same step named for the same change twice in a row, with the train's state
    unchanged, is a stop: here every step is stood in for by one that does nothing."""
    root, trees = _three(tmp_path, check="true")
    _begin(root, capsys)
    ran: list[list[str]] = []

    def idle(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        ran.extend(argv for argv, _ in group)
        return [{"argv": argv, "code": 0, "out": {}, "said": ""} for argv, _ in group]

    monkeypatch.setattr(factory.train, "_run_group", idle)
    code, out, _ = _loop(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and (stopped["next"], stopped["change"]) == ("commit", trees[0].name), out
    assert "twice" in stopped["reason"] and "/sdlc-factory:land" in stopped["way_on"], stopped
    # The marshal's plan first (596), which with no reply falls back: the state moved.
    plan = ["agent", trees[0].name, "--task", "marshal"]
    assert ran == [plan, ["land", trees[0].name, "--by", "auto"]], "one try, then the stop"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    """147 R5: a check that fails whenever change one's file exists: one `train --run` ends
    `done` with two re-stacked past it and landed; one is back at its pre-train commit, its
    committed `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it
    under `ejected` with cause `gate` and the undo `--eject` printed (two changes, 310)."""
    root, trees = _three(tmp_path, check="test ! -f aa.txt", n=2)
    base = _git(root, "rev-parse", "main")
    _move(root, 1)  # so change one moves, and its ejection has an undo
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[1].name]
    [ejected] = out["ejected"]
    assert (ejected["change"], ejected["cause"]) == (trees[0].name, "gate"), ejected
    assert out["undos"] and out["undos"][0]["undo"].startswith("git reset --keep "), out
    assert _first_parent(root)[0] == f"Close {trees[1].name}"
    tree = trees[0]
    assert _git(tree, "rev-parse", "HEAD^") == base and _git(tree, "status", "--porcelain") == ""
    rel = f".sdlc/work/{tree.name}"
    step = factory.run_records.read_land_step(
        _git(tree, "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and f"{tree.name}/build/land-1.gate.md" in step["problems"][0]


@needs_uv
def test_the_loops_run_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
    """385 R4: `train --run` entered under an open memo, as `main()` enters it, runs its body with
    none: each of the loop's own calls (`_run_one()`, `_run_retried()`, `_run_end()`) finds
    `_GIT_MEMO` None, each step opening its own; once it returns, the outer memo is back, emptied.
    The loop writes no train itself, every `write_train` being a step's; autopilot's loop is
    `test_autopilot.py`'s `test_the_autopilot_loop_runs_with_no_memo`."""
    root, _ = _three(tmp_path, check="true", n=1)
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    seen: list[tuple[str, bool]] = []

    def wrap(name: str) -> None:
        real = getattr(factory.train, name)

        def wrapped(*args, **kwargs):
            seen.append((name, factory._GIT_MEMO is None))
            return real(*args, **kwargs)

        monkeypatch.setattr(factory.train, name, wrapped)

    for name in ("_run_one", "_run_retried", "_run_end"):
        wrap(name)
    with factory.git_memo():
        outer = factory._GIT_MEMO
        assert factory._git(root, "rev-parse", "HEAD")
        code, out, _ = _loop(root, capsys)
        assert factory._GIT_MEMO is outer and outer == {}, "the outer memo, back and emptied"
    assert (code, out.get("done")) == (0, True), out
    assert {n for n, _ in seen} == {"_run_one", "_run_retried", "_run_end"}, seen
    assert all(none for _, none in seen), f"the loop ran with a memo open: {seen}"


@needs_uv
@pytest.mark.real_processes
def test_a_read_after_a_child_is_gits(tmp_path) -> None:
    """385 R5: under an open memo, a change's branch tip read through `factory._git()`, then a
    real `landing._run_one()` child that moves that branch (`fresh`, two commits behind `main`),
    then read again: the second read is git's, never the memo's."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "aa", 2, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").iterdir())
    for name in ("one.txt", "two.txt"):
        (root / name).write_text(f"{name}\n", encoding="utf-8", newline="\n")
        _git(root, "add", name)
        _git(root, "commit", "-q", "-m", name)
    ref = f"refs/heads/{tree.name}"
    with factory.git_memo():
        old = factory._git(tree, "rev-parse", ref)
        assert factory._git(tree, "rev-parse", ref) == old and factory._GIT_MEMO, "kept"
        code, out, said = factory.train._run_one(root, ["fresh", "001"], tree)
        assert (code, (out or {}).get("state")) == (0, "fast-forwarded"), said
        new = factory._git(tree, "rev-parse", ref)
    assert new == _git(tree, "rev-parse", ref) == _git(root, "rev-parse", "main") != old


@needs_uv
def test_a_second_train_run_refuses_while_one_runs(tmp_path, capsys, monkeypatch) -> None:
    """147 R6: while the run lock is held, a second `--run`, `--begin`, `--eject` and `--stop`
    refuse and a plain reading says `running: true`, none of them touching the state file; with
    the loop's marker set (`TRAIN_RUN_ENV`), each goes ahead."""
    root, trees = _three(tmp_path)
    _begin(root, capsys)
    state = _state_file(root)
    before = state.read_bytes()
    monkeypatch.delenv(factory.train.TRAIN_RUN_ENV, raising=False)
    with factory.train.run_lock(root) as held:
        assert held
        for kwargs in (
            {"run": True},
            {"begin": ["1"], "by": "auto"},
            {"eject": "2"},
            {"stop": True},
        ):
            code, out = _run(capsys, factory.train.cmd_train, root, **kwargs)
            assert code == 1 and "train --run is under way" in out["refusals"][0], (kwargs, out)
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert code == 0 and out == {"under_way": True, "running": True}, out
        assert state.read_bytes() == before, "nothing written"
        monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "held")
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert code == 0 and out["next"] == "marshal" and "running" not in out, out  # 596's plan
        code, out = _run(capsys, factory.train.cmd_train, root, eject="2")
        assert "no fault" in out["refusals"][0], "past the lock, to its own check"
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["1"], by="auto")
        assert "a train is under way" in out["refusals"][0], "past the lock, to its own check"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
    with factory.train.run_lock(root) as held:
        assert held, "let go when its holder ended"


@needs_uv
@pytest.mark.real_processes
def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
    """147 R7: `--cancel` with no loop running refuses; a cancel asked while change two's review
    runs lets that step finish, then the loop exits `cancel`, removes the file and leaves the
    train under way; a rerun lands the batch. Two changes are enough for a step in flight and a
    rerun (339)."""
    root, trees = _three(tmp_path, check="true", n=2)
    code, out = _run(capsys, factory.train.cmd_train, root, cancel=True)
    assert code == 1 and "no train --run is under way" in out["refusals"][0], out
    cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{trees[1].name}:reviewer-behaviour": {"run": cancel},
        },
    )
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "cancel", out
    ran = [c["change"] for c in calls() if c["agent"] != "marshal"]  # its plan (596)
    assert ran == [trees[1].name], "the step in flight finished"
    assert not (_state_file(root).parent / factory.train.TRAIN_CANCEL).exists()
    assert factory.read_train(root) is not None, "the train is still under way"
    assert not [s for s in _first_parent(root) if s.startswith("Close ")]
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], out


@needs_uv
@pytest.mark.real_processes
def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
    """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
    loop starts their sessions together, so each starts before any ends. Its pool fits them all
    (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
    root = _repo(tmp_path, "true", light=False)
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "machine.slots = 24")
    trees = [_ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"}),
             _ready(root, "second", {"README.md": "second's one\ntwo\nthree\n"})]  # fmt: skip
    second = trees[1].name
    resolved = {"README.md": "first's one, and second's\ntwo\nthree\n"}
    plan = {f"{second}:resolver": {"write": resolved}}
    for role in REVIEWED:
        plan[f"{second}:reviewer-{role}"] = {"meet": meet(tmp_path / "met", len(REVIEWED))}
    calls = fake_claude(tmp_path, monkeypatch, plan)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    reviews = [c for c in calls() if c["change"] == second and c["agent"].startswith("reviewer-")]
    assert len(reviews) == len(REVIEWED), reviews
    assert all(c["met"] for c in reviews), ("together", reviews)
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
    resumes from: every change closed once, and no branch carries another change's commit.
    147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three
    `Close` commits on the base branch's first-parent line, in order, gated once."""
    root, trees = _three(tmp_path, check="true")
    flag = tmp_path / "blocked"
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
        },
    )
    _begin(root, capsys)
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        start_new_session=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    started = Path(str(flag) + ".started")
    deadline = time.monotonic() + STARTED_WITHIN
    while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
        time.sleep(0.05)
    assert started.exists(), "the reviewer never started"
    os.killpg(loop.pid, signal.SIGKILL)
    loop.wait(30)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    names = [t.name for t in trees]
    assert out["landed"] == names and out["ejected"] == [] and out["gates"] == 1, out
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], closes
    agents = {c["agent"] for c in calls()} - {"marshal"}  # its plan (596)
    assert agents == {"reviewer-behaviour"}, "the stacked ones reviewed"
    assert not _state_file(root).exists()
    for name, own in _closes(root).items():
        touched = _git(root, "show", "--format=", "--name-only", own).splitlines()
        assert all(
            not p.startswith(".sdlc/work/") or p.startswith(f".sdlc/work/{name}/") for p in touched
        ), (name, touched)


# A host's `[commands] check` that blocks for good on its first call, writing `<flag>.started`,
# and passes once `<flag>` exists: a loop killed at its gate, with no shebang file to start.
BLOCKING_CHECK = """\
import pathlib, sys, time
flag = pathlib.Path(sys.argv[1])
if not flag.exists():
    pathlib.Path(sys.argv[1] + ".started").touch()
    while not flag.exists():
        time.sleep(0.1)
"""


def _killed_at_its_gate(tmp_path: Path, capsys, popen: dict, kill) -> None:
    """A `train --run` started with `popen`, killed by `kill(proc)` while the host's check blocks
    at the tip's gate, then run again: the second run gates afresh and ends `done`, each change
    closed once, and no `Close` commit carries another change's folder. The behaviour checks the
    stacked changes owe are written as the agent would reply, so no agent starts."""
    script, flag = tmp_path / "gate.py", tmp_path / "blocked"
    script.write_text(BLOCKING_CHECK, encoding="utf-8", newline="\n")
    py = Path(sys.executable).as_posix()
    # Two changes are enough for "no `Close` carries another's folder" (310).
    root = _repo(tmp_path, check=f'"{py}" "{script.as_posix()}" "{flag.as_posix()}"')
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _begin(root, capsys)
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        **popen,
    )
    started = Path(str(flag) + ".started")
    try:
        deadline = time.monotonic() + STARTED_WITHIN
        while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
            time.sleep(0.05)
        assert started.exists(), f"the gate never started (exit {loop.poll()})"
    finally:  # 239: the loop and its blocking check never outlive the test, pass or fail
        with contextlib.suppress(OSError):
            kill(loop)
        loop.wait(30)
        flag.touch()
    for tree in trees:
        for land in (_folder(tree) / "reviews").glob("land-*"):
            (land / "behaviour.md").write_text(
                verdict(factory, "behaviour"), encoding="utf-8", newline="\n"
            )
            _recorded(land / "behaviour.md")
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    names = [t.name for t in trees]
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], closes
    for name, own in _closes(root).items():
        touched = _git(root, "show", "--format=", "--name-only", own).splitlines()
        assert all(
            not p.startswith(".sdlc/work/") or p.startswith(f".sdlc/work/{name}/") for p in touched
        ), (name, touched)


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    """171 R17's body on POSIX, so the Windows test's path through the gate is shown here too: a
    loop killed with its process group while the host's check blocks resumes."""
    _killed_at_its_gate(
        tmp_path,
        capsys,
        {"start_new_session": True},
        lambda proc: os.killpg(proc.pid, signal.SIGKILL),
    )


@needs_uv
@pytest.mark.portable
@pytest.mark.skipif(os.name != "nt", reason="kills a process tree with taskkill, on Windows")
@pytest.mark.real_processes
def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    """171 R17 (idea 2026-11-18-67): `train --run` in a process group of its own, killed with its
    whole tree by `taskkill /T /F` while the host's check blocks at the gate, leaves state a
    second run resumes from. It blocks at the gate, not at an agent: the fake `claude` is a
    shebang file Windows can't start."""

    def kill(proc: subprocess.Popen) -> None:
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )

    _killed_at_its_gate(
        tmp_path, capsys, {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}, kill
    )


# ------------------------------------------------- acceptance checks as stacked (185 R1–R10)


READ_ONLY_PASSES = [
    "grep -q keep README.md",
    "test -f README.md && test ! -f gone.txt",
    "[ -f README.md ]",
    "cat README.md | wc -l",
    "head -n 2 README.md; tail -n 1 README.md",
    "true || false",
    "grep -rn 'a > b $x `y` (z)' src",
    "grep -rn -e keep src",
    'grep -c "keep" README.md',
    "git log --oneline -3",
    "git show HEAD:README.md",
    "git diff --stat HEAD~1 -- src",
    "git log --format=%H -1",
    "grep -r --directories=skip keep src",
    "grep -r --de keep src",
    "grep -r -d recurse keep src",
    "grep -r --directories=recurse keep src",
    "grep -r --no-dereference keep src",
    "grep --no-config -q keep README.md",
    "test -f README.md\ngrep -q one README.md",
    # 320: ugrep named as itself reads `-O` as its extension filter, not BSD's follow.
    "ugrep -r -O md keep src",
    "ugrep -rnOmd keep src",
    "ugrep -r --file-extension=md keep src",
    "ugrep -q keep README.md",
    # 764: a `-f` among joined options with a path inside the checkout, or none, still passes.
    "grep -rn word src",
    "grep -rf README.md src",
    "grep -rfsrc/pats src",
    # 562: a comment is read as the shell reads it, and a `#` inside a word or quotes is text.
    "grep -q keep README.md # the keep line",
    "true # first\ngrep -q keep README.md # second",
    "grep -q a#b README.md",
    "grep -q '# keep' README.md",
]

READ_ONLY_REFUSALS = [
    ("cat README.md > out.txt", ">"),
    ("grep x < README.md", "<"),
    ("cat `ls`", "`"),
    ("cat $HOME/x", "$"),
    ('grep "$(id)" README.md', "$"),
    ("cat README\\.md", "\\"),
    ("true & false", "&"),
    ("(cat README.md)", "("),
    ("{ cat README.md; }", "{"),
    ("cat *.md", "*"),
    ("cat README.m?", "?"),
    ("cat [R]EADME.md", "["),
    ("rm -rf x", "rm"),
    ("sed -n 1p README.md", "sed"),
    # 560 R9: `ls`, as `sed -n` above, is slot-free under `command-run` alone, never run here.
    ("ls src", "`ls`"),
    ("awk '{print}' README.md", "awk"),
    ("/bin/cat README.md", "/bin/cat"),
    ("FOO=1 cat README.md", "FOO=1"),
    ("git status", "git status"),
    ("git -C . log", "git -C"),
    ("git push", "git push"),
    ("git diff --output=x.txt", "--output"),
    ("git diff --ext-diff", "--ext-diff"),
    ("git log -p --textconv", "--textconv"),
    ("cat /etc/passwd", "/etc/passwd"),
    ("cat ~/.ssh/id_rsa", "~/.ssh/id_rsa"),
    ("cat src/../../x", ".."),
    ("grep --file=/etc/passwd x", "/etc/passwd"),
    ("grep -f/etc/passwd x", "/etc/passwd"),
    # 764: a path glued to `-f` is checked wherever the `f` sits among joined options.
    ("grep -rf/etc/passwd x", "/etc/passwd"),
    ("grep -rnf/etc/passwd x", "/etc/passwd"),
    ("grep -rf=/etc/passwd x", "/etc/passwd"),
    ("grep -rf../x x", ".."),
    ("ugrep -rf/etc/passwd x", "/etc/passwd"),
    ("ugrep -rnf~/x x", "~/x"),
    ("cat out-link/secret", "out-link/secret"),
    ("grep -R keep .", "-R"),
    ("grep -rnS keep .", "-rnS"),
    ("grep -O -r keep .", "-O"),
    ("grep --dereference-recursive keep .", "--dereference-recursive"),
    ("grep --der keep .", "--der"),
    ("grep -n --dereference keep .", "--dereference"),
    ("grep --dereference-recursive=x keep .", "--dereference-recursive=x"),
    # 212: ugrep's own ways to follow a link, and GNU's prefixes of them.
    ("grep -r --dereference-files keep .", "--dereference-files"),
    ("grep -r --dereference-fil keep .", "--dereference-fil"),
    ("grep -r --dereference-files=x keep .", "--dereference-files=x"),
    ("grep --directories=dereference-recurse keep .", "--directories=dereference-recurse"),
    ("grep -ddereference-recurse keep .", "-ddereference-recurse"),
    ("grep -d dereference-recurse keep .", "dereference-recurse"),
    ("grep -rd dereference-recurse keep .", "dereference-recurse"),
    # 235 R19: the word as grep's pattern, not `-d`'s value, is refused too: the trade-off D2
    # accepts, since telling the two apart means parsing grep's options.
    ("grep -n dereference-recurse README.md", "dereference-recurse"),
    # 212: ugrep's options that run a program, write a file or read options from one.
    ("grep --filter='txt:touch ran' -q keep README.md", "--filter"),
    ("grep --pager=less keep README.md", "--pager"),
    ("grep --view=vi keep README.md", "--view"),
    ("grep --save-config keep README.md", "--save-config"),
    ("grep --config keep README.md", "--config"),
    ("grep --config=.ugrep keep README.md", "--config=.ugrep"),
    ("grep ---my.cfg keep README.md", "---my.cfg"),
    # 320: `-O` stays refused for any grep not named as ugrep, one that looks like it included;
    # ugrep keeps every other refusal, and `ug`, which loads a `.ugrep` config, stays off the list.
    ("grep -r -O md keep src", "-O"),
    ("grep --no-config -rOmd keep src", "-rOmd"),
    ("grep -r --file-extension=md -O md keep src", "-O"),
    ("ugrep -R keep .", "-R"),
    ("ugrep -rS keep .", "-rS"),
    ("ugrep -rOmdS keep .", "-rOmdS"),
    ("ugrep -r --dereference-files keep .", "--dereference-files"),
    ("ugrep -d dereference-recurse keep .", "dereference-recurse"),
    ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
    ("ugrep ---my.cfg keep README.md", "---my.cfg"),
    ("ugrep -r -O md keep /etc", "/etc"),
    ("ug -r -O md keep src", "`ug`"),
    # 320 round 1: ugrep's `--from` reads the names of the files to search from a file or stdin.
    ("ugrep --from=names.txt keep", "--from=names.txt"),
    ("cat names.txt | ugrep --from=- keep", "--from=-"),
    ("ugrep --from names.txt keep", "--from"),
    ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
    ("cat 'unclosed", "quote"),
    ("cat README.md &&", "empty"),
    # 562: a quote inside a comment opens nothing, so the command on the next line is judged.
    ("true # it's\nrm -rf x\n# '", "`rm`"),
    ("true # it's\nrm -rf x # '", "`rm`"),
    ("true # it's\nrm -rf x\ntrue # '\n", "`rm`"),
    ('true # say "\nrm -rf x\n# "', "`rm`"),
    ("true\t#it's\nrm -rf x\n#'", "`rm`"),
    ("true;# it's\nrm -rf x\n# '", "empty"),
    ("true # it's\r\nrm -rf x\r\n# '", "`rm`"),
    ("true && # it's\nrm -rf x\n# '", "empty"),
    ("# it's\nrm -rf x\n# '", "empty"),
    # 562: what was refused for its comment's text before comments were read stays refused.
    ("true # it's", "quote"),
    ("cat README.md # see (this)", "("),
    ("cat README.md # one; two", "`two`"),
    ("cat README.md # not /etc/passwd", "/etc/passwd"),
    # 652 R7: a check naming `"$SDLC_BASE"` stays the person's to run.
    ('git diff --quiet "$SDLC_BASE" -- README.md', "$"),
    # 652 R10: the shapes builders wrote before the template prescribed on-list ones stay refused.
    ("tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'", "<"),
    ("! grep -q x README.md", "`!`"),
    ('cat "$(git rev-parse --show-toplevel)/README.md"', "$"),
]


@pytest.mark.portable
@pytest.mark.parametrize("command", READ_ONLY_PASSES)
def test_read_only_command_passes(tmp_path, command) -> None:
    """185 R5: each command only reads inside the checkout, with the listed programs alone."""
    (tmp_path / "README.md").write_text("one\n", encoding="utf-8")
    (tmp_path / "src").mkdir()
    assert factory.landing.read_only_command(command, tmp_path) is None, command


@pytest.mark.portable
@pytest.mark.parametrize("command, named", READ_ONLY_REFUSALS)
def test_read_only_command(tmp_path, command, named) -> None:
    """185 R5: each rule refuses its case, saying why, the offending text named."""
    (tmp_path / "checkout").mkdir()
    checkout = tmp_path / "checkout"
    (checkout / "README.md").write_text("one\n", encoding="utf-8")
    (checkout / "src").mkdir()
    (tmp_path / "outside").mkdir()
    (tmp_path / "outside" / "secret").write_text("s\n", encoding="utf-8")
    if command.startswith("cat out-link"):
        if not hasattr(os, "symlink"):
            pytest.skip("no symlinks here")
        try:
            (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
        except OSError:
            pytest.skip("this account can't make a symlink")
    why = factory.landing.read_only_command(command, checkout)
    assert why is not None and named in why, (command, why)
    if named == "--config":  # 298 R13 (2026-11-21-26): said of grep, as ugrep, never "makes ugrep"
        assert why == (
            "`--config` makes grep (ugrep) run a program, write a file, or read options or file "
            "names from one"
        ), why


@pytest.mark.portable
@pytest.mark.parametrize(
    "command, parts",
    [
        ("true # it's; rm\ncat x", ["true ", "cat x"]),
        ("true #", ["true "]),
        ("true|#a\ncat x", ["true", "", "cat x"]),
        ("grep a#b x; true", ["grep a#b x", " true"]),
        ("grep ''# x; true", ["grep ''# x", " true"]),
        ("grep ' # ' x; true", ["grep ' # ' x", " true"]),
        ('grep " # " x; true', ['grep " # " x', " true"]),
        # The shell's blanks are a space and a tab alone: after any other, `#` is in a word.
        ("grep \v# x; true", ["grep \v# x", " true"]),
    ],
)
def test_simple_commands_reads_a_comment_as_the_shell_does(command, parts) -> None:
    """562: an unquoted `#` that starts a word runs to the end of its line, which still splits;
    one inside a word or quotes is a character."""
    assert factory.landing._simple_commands(command) == (parts, None), command


CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"


def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    """Write the change's `checks.md`, one `## ` check per (name, command)."""
    body = "".join(f"\n## {name}\n\n```sh\n{command}\n```\n" for name, command in checks)
    path = _folder(tree) / "checks.md"
    path.write_text(CHECKS_HEAD + body, encoding="utf-8", newline="\n")
    return path


def _sha(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


@needs_uv
def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    root = _repo(tmp_path, check="true")
    checked = _ready(root, "checked", {"checked.txt": "checked\n"})
    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    path = _checks(
        checked, ("Its file", "test -f checked.txt"), ("Says it", "grep -q c checked.txt")
    )
    _begin(root, capsys, "person")
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    mine, other = state["changes"][checked.name], state["changes"][plain.name]
    assert mine["checks_sha"] == _sha(path), mine
    assert mine["checks"] == [
        {"name": "Its file", "command": "test -f checked.txt"},
        {"name": "Says it", "command": "grep -q c checked.txt"},
    ]
    assert other["checks_sha"] is None and other["checks"] == [], other


@needs_uv
def test_train_begin_records_the_findings_its_yes_saw(tmp_path, capsys) -> None:
    """479 R7: `--begin` records on each change's entry `findings`, the ids of the finding lines
    open in its `decisions.md` as it begins, never a ticked one nor any other kind; `[]` with
    none."""
    root = _repo(tmp_path, check="true")
    found = _ready(root, "found", {"found.txt": "found\n"})
    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    (found / ".sdlc" / "work" / found.name / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n"
        "- [x] D2 (code round 1, finding): R4 names no table → decided: seen\n"
        "- [x] D3 (code round 1, blocking): keep drafts? → decided: 30 days\n"
        "- [ ] D4 (security round 2, finding): the token reaches the log\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert state["changes"][found.name]["findings"] == ["D1", "D4"], state["changes"]
    assert state["changes"][plain.name]["findings"] == [], state["changes"]


@needs_uv
def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """185 R2: a change with checks, stacked over a base that moved: each reading names `accept`
    cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
    `build/land-accept.md` holds a second attempt, on its stacked commit. One change is stacked,
    and so accepted again, as each of a batch is (339)."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"})]
    for tree in trees:
        _checks(tree, ("Its file", f"test -f {tree.name.split('-', 1)[1]}.txt"))
    _move(root, 1)
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    readings: list[dict] = []
    real = factory.train._run_plan

    def plan(main: Path, reading: dict):
        readings.append(reading)
        return real(main, reading)

    monkeypatch.setattr(factory.train, "_run_plan", plan)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], out
    accepts = [r for r in readings if r["next"] == "accept"]
    assert [r["change"] for r in accepts] == [t.name for t in trees], readings
    assert all(r["checks"] == {"clear": True, "why": "as approved"} for r in accepts), accepts
    for tree in trees:
        own = _closes(root)[tree.name]
        record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/build/land-accept.md")
        builds = re.findall(r"^Build: (\w+)$", record, re.M)
        assert record.startswith("ACCEPT: PASS") and len(builds) == 2, record
        assert builds[0] != builds[1], "run again on the stacked commit"


@needs_uv
def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    """185 R3: a check that passes alone and fails once stacked: the loop runs it, reads the train
    again, and stops at the reading's ejection with cause `review`, which pauses; never a failed
    command's stop, and the loop ejects nothing itself."""
    root, trees = _three(tmp_path, check="true")
    _checks(trees[1], ("No aa.txt", "test ! -f aa.txt"))
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"], stopped["cause"]) == (
        "eject",
        trees[1].name,
        "review",
    ), stopped
    assert "acceptance checks failed" in stopped["reason"], stopped
    assert not stopped["way_on"].startswith("fix what it says"), stopped
    assert out["ejected"] == [] and out["undos"] == [], "the loop ejected nothing"
    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record


@needs_uv
def test_a_changed_check_off_the_list_stops_before_the_approver(tmp_path, capsys, monkeypatch):
    """185 R4: a check edited after the yes to run what the read-only list refuses stops the loop
    at `accept`, saying `checks.md` changed and naming the command and why; no approver runs,
    and no check runs."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _checks(trees[1], ("Its file", "test -f bb.txt"))
    calls = fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    _checks(trees[1], ("Its file", "test -f bb.txt"), ("Tidy", "rm -f bb.txt"))
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "accept", out
    reason = out["stopped"]["reason"]
    assert "checks.md changed since the yes" in reason and "rm -f bb.txt" in reason, reason
    assert "`rm` isn't a read-only program" in reason, reason
    assert "approver" not in {c["agent"] for c in calls()}, calls()
    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert record.count("## Attempt") == 1, "only the run before the commit"


APPROVED = [{"name": "Its file", "command": "test -f bb.txt"}]


def _judging(tmp_path: Path, monkeypatch, current: list[dict]) -> tuple[Path, Path, dict]:
    """A change in a landing round whose `checks.md` changed since the yes to hold `current`,
    which `sdlc.py preflight` is stood in for to give; its train entry approved `APPROVED`."""
    tree = tmp_path / "002-bb"
    folder = tree / ".sdlc" / "work" / "002-bb"
    (folder / "reviews" / "land-1").mkdir(parents=True)
    _git(tree, "init", "-q")  # the records ledger lives in its git common dir
    (tree / "bb.txt").write_text("bb\n", encoding="utf-8", newline="\n")
    _checks(tree, *((c["name"], c["command"]) for c in current))
    monkeypatch.setattr(
        factory.landing, "_preflight", lambda folder, tree: ({"checks": {"checks": current}}, "")
    )
    return tree, folder, {"checks_sha": "0" * 64, "checks": APPROVED}


def _judged(folder: Path, reply: str, sha: str | None = None, vouch: bool = True) -> None:
    """The approver's judgement of the file, as `agent --task land-checks` files it: vouched
    first, unless `vouch` is off, as a hand would write it."""
    sha = sha or factory.landing.checks_sha(folder)
    path = factory.land_checks_path(folder, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = f"Judged: {sha[:16]}\n\n{reply}"
    if vouch:
        factory._vouch(folder.parents[2], folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


@pytest.mark.portable
def test_a_harmless_reply_the_script_didnt_write_clears_nothing(tmp_path, monkeypatch) -> None:
    """764 (2026-12-31-20): a current `CHECKS: HARMLESS` reply no ledger line vouches for, an
    agent's own, reads as missing: the approver is asked (`checks`), never cleared; vouched, the
    same reply clears."""
    current = [*APPROVED, {"name": "Says it", "command": "grep -q bb bb.txt"}]
    tree, folder, mine = _judging(tmp_path, monkeypatch, current)
    _judged(folder, "CHECKS: HARMLESS\n\nIt only greps.\n", vouch=False)
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert (found["clear"], found["step"]) == (False, "checks"), found
    assert "the approver judges what changed" in found["why"], found
    _judged(folder, "CHECKS: HARMLESS\n\nIt only greps.\n")
    assert factory.landing.checks_clearance(tree, folder, mine)["clear"]


@pytest.mark.portable
@pytest.mark.parametrize(
    "reply, clear, step, said",
    [
        ("CHECKS: HARMLESS\n\nIt only greps.\n", True, "accept", "judged harmless"),
        ("CHECKS: ESCALATE\n\nIt reads .env, a secret.\n", False, "accept", "reads .env"),
        ("It looks fine to me.\n", False, "accept", "holds no CHECKS: HARMLESS"),
        ("CHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS: HARMLESS"),
        ("Hm.\nCHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS"),
        (None, False, "checks", "the approver judges what changed"),
        ("stale", False, "checks", "the approver judges what changed"),
    ],
    ids=["harmless", "escalate", "unreadable", "disagreeing", "preamble", "missing", "stale"],
)
def test_the_approvers_answer_decides_a_changed_check(
    tmp_path, monkeypatch, reply, clear, step, said
) -> None:
    """185 R6, R7: a changed check the read-only list passes goes to the approver (`checks`)
    while no record judges the file as it stands, missing or stale; a current record clears it
    only when it opens `CHECKS: HARMLESS` with no `CHECKS:` line that disagrees; anything else
    stops at `accept`, saying why."""
    current = [*APPROVED, {"name": "Says it", "command": "grep -q bb bb.txt"}]
    tree, folder, mine = _judging(tmp_path, monkeypatch, current)
    if reply == "stale":
        _judged(folder, "CHECKS: HARMLESS\n", sha="f" * 64)
    elif reply is not None:
        _judged(folder, reply)
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert (found["clear"], found["step"]) == (clear, step), found
    assert said in found["why"] and "checks.md changed since the yes" in found["why"], found
    assert found["changed"] == [current[1]] and found["off_list"] == [], found


@pytest.mark.portable
@pytest.mark.parametrize(
    ("before", "after", "told"),
    [
        (None, 600, 'Its file: "test -f bb.txt" (limit 600s)'),
        (600, 900, 'Its file: "test -f bb.txt" (limit 900s)'),
        (600, None, 'Its file: "test -f bb.txt"'),
        (None, None, None),
        (600, 600, None),
    ],
    ids=["added", "changed", "removed", "never-had-one", "kept"],
)
def test_a_changed_limit_is_a_changed_check(tmp_path, monkeypatch, before, after, told) -> None:
    """529 R15: a check whose own `Timeout:` line was added, changed or removed since the yes is
    an edited check: the approver judges it, told the limit, before it runs unattended. An entry
    from before 529 holds no limits, and reads as a check that set none; a check whose limit is
    the repo's is never edited by the repo's moving."""
    own = {} if after is None else {"timeout": after}
    current = [{**APPROVED[0], "timeout": 1200, "timeout_set": False, **own}]
    if own:
        current[0]["timeout_set"] = True
    other = {"name": "Says it", "command": "grep -q bb bb.txt", "timeout": 1200,
             "timeout_set": False}  # fmt: skip
    tree, folder, mine = _judging(tmp_path, monkeypatch, [*current, other])
    kept = {"name": other["name"], "command": other["command"]}
    mine["checks"] = [{**APPROVED[0], **({} if before is None else {"timeout": before})}, kept]
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert found["changed"] == ([{**APPROVED[0], **own}] if told else []), found
    assert (found["clear"], found["step"]) == (False, "checks"), found
    if told is None:
        return
    monkeypatch.setattr(factory.train, "train_names", lambda root, folder: ({}, mine))
    prompt = factory._land_task(tree, folder, "land-checks", "approver")[0]
    assert f"Added or edited: {told}. Removed" in prompt, prompt
    assert prompt.count(f"(limit {before}s)") == (0 if before is None else 2), prompt
    _judged(folder, "CHECKS: HARMLESS\n\nIt only reads.\n")
    assert factory.landing.checks_clearance(tree, folder, mine)["clear"], "read-only, and judged"


@pytest.mark.portable
def test_harmless_never_clears_a_command_off_the_list(tmp_path, monkeypatch) -> None:
    """185 R8: a current `CHECKS: HARMLESS` record, written by hand, for a file holding a command
    the read-only list refuses: not clear, named, and the loop plans no `accept` for it."""
    current = [*APPROVED, {"name": "Tidy", "command": "rm -rf x"}]
    tree, folder, mine = _judging(tmp_path, monkeypatch, current)
    _judged(folder, "CHECKS: HARMLESS\n\nFine.\n")
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert (found["clear"], found["step"]) == (False, "accept"), found
    assert "rm -rf x" in found["why"] and "isn't read-only" in found["why"], found
    state = {"order": ["002-bb"], "changes": {"002-bb": mine}}
    monkeypatch.setattr(factory, "read_train", lambda root: state)
    reading = _step("accept", worktree=str(tree), checks={"clear": True, "why": "as approved"})
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert groups is None and "rm -rf x" in stopped["reason"], stopped


@needs_uv
def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
    """185 R9: a reading names `accept` cleared as approved; `checks.md` is edited before the loop
    plans the step: `_run_plan()` reads it again and stops, planning no `accept`. Unedited, it
    plans `accept`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(tree, ("Its file", "test -f bb.txt"))
    _move(root, 1)
    readings = drive_train(
        factory, root, capsys, [tree], "person", until=lambda o: o.get("next") == "accept"
    )
    reading = readings[-1]
    assert reading["checks"] == {"clear": True, "why": "as approved"}, reading
    groups, stopped = factory.train._run_plan(root, reading)
    assert stopped is None and groups == [[(["accept", tree.name], tree)]], groups
    _checks(tree, ("Its file", "test -f bb.txt"), ("Tidy", "rm -f bb.txt"))
    groups, stopped = factory.train._run_plan(root, reading)
    assert groups is None and stopped["next"] == "accept", stopped
    assert "checks.md changed since the yes" in stopped["reason"], stopped
    assert "rm -f bb.txt" in stopped["reason"], stopped
    # Nit 2026-11-19-73: an edit the read-only list passes still loses the yes's clearance, and
    # with no approver's judgement of the file as it stands the loop plans no `accept` either.
    _checks(tree, ("Its file", "test -f bb.txt"), ("Says it", "grep -q bb bb.txt"))
    groups, stopped = factory.train._run_plan(root, reading)
    assert groups is None and stopped["next"] == "accept", stopped
    assert "checks.md changed since the yes" in stopped["reason"], stopped
    assert "the approver judges what changed" in stopped["reason"], stopped


@needs_uv
def test_changed_read_only_checks_go_to_the_approver(tmp_path, capsys, monkeypatch) -> None:
    """185 R6: a check added after the yes that the read-only list passes: the loop runs the
    approver (`agent --task land-checks`), told the approved, current and changed checks; its
    reply is filed in `build/land-1.checks.md` under `Judged: <sha16>`; HARMLESS, the loop runs
    the checks itself and lands it."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _checks(trees[1], ("Its file", "test -f bb.txt"))
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            "approver": {"reply": "CHECKS: HARMLESS\n\nThe new check only greps bb.txt.\n"},
        },
    )
    _to_the_stack(root, capsys, trees)
    path = _checks(trees[1], ("Its file", "test -f bb.txt"), ("Says it", "grep -q bb bb.txt"))
    judged = _sha(path)[:16]
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    [asked_] = [c for c in calls() if c["agent"] == "approver"]
    assert asked_["change"] == trees[1].name, asked_
    assert 'Says it: "grep -q bb bb.txt"' in asked_["prompt"], asked_["prompt"]
    assert 'Its file: "test -f bb.txt"' in asked_["prompt"], asked_["prompt"]
    own = _closes(root)[trees[1].name]
    rel = f".sdlc/work/{trees[1].name}/build"
    record = _git(root, "show", f"{own}:{rel}/land-1.checks.md")
    assert record.startswith(f"Judged: {judged}\n\nCHECKS: HARMLESS"), record
    accept = _git(root, "show", f"{own}:{rel}/land-accept.md")
    assert accept.startswith("ACCEPT: PASS") and accept.count("## Attempt") == 2, accept
    assert "Says it: exit 0, passed" in accept, accept


@needs_uv
def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
    """185 R6: `agent --task land-checks` refuses a change no live train names, and one whose
    `checks.md` still hashes to what the yes covered; no session starts."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(tree, ("Its file", "test -f bb.txt"))
    calls = fake_claude(tmp_path, monkeypatch)
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "no train under way names" in out["refusals"][0], out
    (_folder(tree) / "reviews" / "land-1").rmdir()
    _move(root, 1)
    drive_train(factory, root, capsys, [tree], "person", until=lambda o: o.get("next") == "accept")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "as approved" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", "code", None)
    assert code == 1 and "runs the approver" in out["refusals"][0], out
    (_folder(tree) / "checks.md").unlink()  # removed after the yes: nothing left to judge
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "checks.md is gone" in out["refusals"][0], out
    assert calls() == [], "no session started"
    assert not factory.land_checks_path(_folder(tree), 1).exists()


# ------------------------------------------------- the landing runs once on the yes (632)


FAILED_NOTE = "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-1"


def _behind_one(root: Path) -> None:
    """The base branch's `[land] behind` at 1, so a change one commit behind is far behind."""
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 1\n", "utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.behind = 1")


def _cases_for(monkeypatch, *slugs: str) -> None:
    """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
    named by its slug reaches a skill's case: a scratch repo has none."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
            data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


def _asked(root: Path, capsys) -> dict:
    """The land skill's Step 2 `land-check --asking` over every ready change, as the person's
    session runs it."""
    with pytest.MonkeyPatch.context() as patched:
        patched.delenv(factory.AGENT_SESSION_ENV, raising=False)
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    assert code == 0 and not out.get("refusals"), out
    return out


def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
    return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")


def _shown_record(root: Path) -> Path:
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(common) / factory.landing.LAND_SHOWN


@needs_uv
@pytest.mark.parametrize("when", ["after", "before", "passing", "skipped", "unrecorded"])
def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
    tmp_path, capsys, monkeypatch, when
) -> None:
    """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
    were skipped by `cases --skip`, or failed with no record of the question at all) is left out
    by `--begin` before anything moves, its HEAD where it was, with the result and its way on,
    `/sdlc-factory:land <NNN>`, recorded as a refusal; one whose failure the question showed, or
    whose run passed, stays live and is brought up to date."""
    root = _repo(tmp_path)
    _behind_one(root)
    cased = _ready(root, "aa", {"aa.txt": "aa\n"})
    plain = _ready(root, "bb", {"bb.txt": "bb\n"})
    _cases_for(monkeypatch, "-aa")
    folder = _folder(cased)
    if when == "before":
        factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
    if when != "unrecorded":
        _asked(root, capsys)
    _move(root, 1)
    if when in ("after", "unrecorded"):
        factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
    elif when == "passing":
        factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
    elif when == "skipped":
        code, out = _run(capsys, factory.cmd_cases, cased, "001", "declined at landing")
        assert code == 0, out
    assert not _shown_record(root).exists() or when != "unrecorded"
    head = _git(cased, "rev-parse", "HEAD")
    code, out = _begun(root, capsys, cased, plain)
    assert code == 0 and out["state"] == "begun", out
    if when in ("before", "passing"):
        assert sorted(out["brought_up"]) == sorted([cased.name, plain.name]), out
        assert out["left_out"] == [], out
        return
    assert [o["change"] for o in out["left_out"]] == [cased.name], out
    reason = out["left_out"][0]["reason"]
    result = "skipped: declined at landing" if when == "skipped" else "failed: reopen-drafts"
    assert result in reason and "/sdlc-factory:land 001" in reason, reason
    assert list(out["brought_up"]) == [plain.name], "the rest is brought up and lands"
    assert _git(cased, "rev-parse", "HEAD") == head, "never moved, though behind"
    state = factory.read_train(root)
    assert state["changes"][cased.name].get("moved") is None, state["changes"][cased.name]
    assert state["changes"][cased.name]["ejected"] == reason
    stop = factory.run_records.read_land_stop(folder)
    said = stop["problems"][0]
    assert said.startswith("left out of the train: its skills' cases"), said
    assert said.endswith("/sdlc-factory:land 001 shows the result and asks"), said
    assert "/sdlc:ship" not in said, "the bring-up's way on is not this one's"
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    assert [json.loads(r)["cause"] for r in rows] == ["refusal"]


@needs_uv
@pytest.mark.parametrize("when", ["added", "removed", "unhashed", "unasked", "unchanged"])
def test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown(
    tmp_path, capsys, when
) -> None:
    """764 (2026-12-31-22): by a person, a change whose `checks.md` differs from what
    `land-check --asking` showed (a check added since, the file removed since, a record entry
    with no `checks_sha`, or no record at all) is left out by `--begin` before anything moves,
    with why and `/sdlc-factory:land <NNN>` as its way on; the rest begins. One unchanged stays
    live, and a change with no checks needs no record."""
    root = _repo(tmp_path, check="true")
    checked = _ready(root, "aa", {"aa.txt": "aa\n"})
    plain = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(checked, ("Its file", "test -f aa.txt"))
    if when != "unasked":
        _asked(root, capsys)
        record = json.loads(_shown_record(root).read_text(encoding="utf-8"))
        assert record["changes"][checked.name]["checks_sha"] == _sha(_folder(checked) / "checks.md")
        assert record["changes"][plain.name]["checks_sha"] is None, record
    if when == "added":
        _checks(checked, ("Its file", "test -f aa.txt"), ("Says it", "grep -q aa aa.txt"))
    elif when == "removed":
        (_folder(checked) / "checks.md").unlink()
    elif when == "unhashed":
        for entry in record["changes"].values():
            del entry["checks_sha"]
        _shown_record(root).write_text(json.dumps(record), encoding="utf-8")
        assert factory.landing.read_shown(root)[0] is not None, "an older entry still reads"
    head = _git(checked, "rev-parse", "HEAD")
    code, out = _begun(root, capsys, checked, plain)
    assert code == 0 and out["state"] == "begun", out
    if when == "unchanged":
        assert not out.get("left_out"), out
        return
    assert [o["change"] for o in out.get("left_out") or []] == [checked.name], out
    reason = out["left_out"][0]["reason"]
    assert "acceptance checks" in reason and "/sdlc-factory:land 001" in reason, reason
    assert factory.train.train_live(factory.read_train(root)) == [plain.name]
    assert _git(checked, "rev-parse", "HEAD") == head, "never moved"


@needs_uv
def test_begin_compares_what_was_shown_with_the_hash_it_recorded(
    tmp_path, capsys, monkeypatch
) -> None:
    """753 (2026-12-31-35): a `checks.md` edited after the question and put back between the
    entry's hash and the comparison is left out: the comparison is of the hash the train keeps
    and later runs as approved, never of a second reading."""
    root = _repo(tmp_path, check="true")
    checked = _ready(root, "aa", {"aa.txt": "aa\n"})
    _checks(checked, ("Its file", "test -f aa.txt"))
    _asked(root, capsys)
    shown = _folder(checked) / "checks.md"
    as_shown = shown.read_text(encoding="utf-8")
    _checks(checked, ("Its file", "test -f aa.txt"), ("Says it", "grep -q aa aa.txt"))
    real = factory.train._member_entry

    def put_back(r, *args):
        entry = real(r, *args)
        shown.write_text(as_shown, encoding="utf-8", newline="\n")
        return entry

    monkeypatch.setattr(factory.train, "_member_entry", put_back)
    code, out = _begun(root, capsys, checked)
    assert code == 1 and "acceptance checks" in " ".join(out["refusals"]), out


@needs_uv
@pytest.mark.parametrize("passed", [False, True], ids=["unpassed", "passed"])
def test_a_batch_that_approves_itself_leaves_out_checks_not_passed(
    tmp_path, capsys, monkeypatch, passed
) -> None:
    """764 (2026-12-31-22): begun `--by auto`, a change whose acceptance checks haven't passed
    as they now stand (`accept_due()`) is left out the same way; one whose checks passed lands."""
    root = _repo(tmp_path, check="true")
    checked = _ready(root, "aa", {"aa.txt": "aa\n"})
    plain = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(checked, ("Its file", "test -f aa.txt"))
    if passed:
        monkeypatch.setattr(factory.landing, "_accept_state", lambda *a, **k: "PASS")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[checked.name, plain.name],
                     by="auto")  # fmt: skip
    assert code == 0 and out["state"] == "begun", out
    if passed:
        assert not out.get("left_out"), out
        return
    assert [o["change"] for o in out.get("left_out") or []] == [checked.name], out
    reason = out["left_out"][0]["reason"]
    assert "haven't passed" in reason and "/sdlc-factory:land 001" in reason, reason


@needs_uv
def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R6: when every change is left out over its cases, no train begins, nothing moves, and
    the refusal names each change with its way on."""
    root = _repo(tmp_path)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _cases_for(monkeypatch, "-aa", "-bb")
    _asked(root, capsys)
    for tree in trees:
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, out = _begun(root, capsys, *trees)
    assert code == 1 and factory.read_train(root) is None, out
    for tree, said in zip(trees, out["refusals"], strict=True):
        num = tree.name.split("-")[0]
        assert said.startswith(f"{tree.name}: its skills' cases failed: reopen-drafts"), said
        assert said.endswith(f"/sdlc-factory:land {num} shows the result and asks"), said


@needs_uv
def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
    tmp_path, capsys
) -> None:
    """632 R6: only a result under the change's cases counts: a note left from a run before its
    diff stopped reaching a case, which no question shows, never leaves it out."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["state"] == "begun" and not out.get("left_out"), out


@needs_uv
def test_a_cases_failure_after_begin_is_ejected_never_committed(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R7: cases the skill ran only after `--begin`, failing, are a refusal at the commit
    step: the reading ejects the change with the result and `/sdlc-factory:land <NNN>`, never
    naming `commit`, and `land` itself refuses it."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _cases_for(monkeypatch, "-aa")
    _asked(root, capsys)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["state"] == "begun", out
    factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "commit", reading
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    assert "failed: reopen-drafts" in reading["reason"], reading
    assert "/sdlc-factory:land 001" in reading["reason"], reading
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    assert "stage: test" in (_folder(tree) / "intent.md").read_text(encoding="utf-8")


def _checked_behind(root: Path) -> Path:
    """A ready change editing README.md's first line, with a check reading it, whose checks
    passed (`factory.py accept`), then the base edits README.md's last line: one commit behind
    at `[land] behind = 1`, so `--begin` brings it up and the build its `PASS` named is gone."""
    _behind_one(root)
    tree = _ready(root, "aa", {"README.md": "mine\ntwo\nthree\n"})
    _checks(tree, ("It reads", "grep -q mine README.md"))
    return tree


def _passed(capsys, tree: Path) -> None:
    code, out = _run(capsys, factory.cmd_accept, tree, tree.name.split("-")[0])
    assert code == 0 and out.get("verdict", "PASS") == "PASS", out
    assert factory.landing._accept_state(tree, _folder(tree)) == "PASS"


def _main_edits_readme(root: Path, line: str = "three, said main") -> None:
    (root / "README.md").write_text(f"one\ntwo\n{line}\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits README")


@needs_uv
def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
    """632 R3: `--begin`'s `accept` lists each live change with checks, no landing commit, and no
    `PASS` on its tree once brought up: a far-behind one whose checks passed before is listed;
    one not behind whose checks passed is not; one with no passing attempt is."""
    root = _repo(tmp_path)
    moved = _checked_behind(root)
    _passed(capsys, moved)
    _main_edits_readme(root)
    still = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(still, ("Its file", "test -f bb.txt"))
    _passed(capsys, still)
    never = _ready(root, "cc", {"cc.txt": "cc\n"})
    _checks(never, ("Its file", "test -f cc.txt"))
    plain = _ready(root, "dd", {"dd.txt": "dd\n"})
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, moved, still, never, plain)
    assert code == 0 and list(out["brought_up"]) == [moved.name], out
    assert out["accept"] == [moved.name, never.name], out


@needs_uv
def test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R3: a far-behind change git can't bring up keeps its earlier `PASS`, never moved, and
    isn't listed; a change left out isn't either, whatever its checks."""
    root = _repo(tmp_path)
    kept = _checked_behind(root)
    _passed(capsys, kept)
    _main_edits_readme(root)
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits the line aa edits")
    left = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(left, ("Its file", "test -f bb.txt"))
    _cases_for(monkeypatch, "-bb")
    _asked(root, capsys)
    factory._note_line(_folder(left), factory.CASES_RE, FAILED_NOTE)
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        code, out = _begun(root, capsys, kept, left)
    assert code == 0 and [o["change"] for o in out["to_resolve"]] == [kept.name], out
    assert [o["change"] for o in out["left_out"]] == [left.name], out
    assert out["accept"] == [], out


@needs_uv
def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
    tmp_path, capsys
) -> None:
    """632 R4 (bug 2026-12-27-21): the checks of a far-behind change, passed before the landing,
    run once after `--begin` brings it up, for each change its `accept` names; the reading then
    names `commit` with nothing `before` it, never `accept` again."""
    root = _repo(tmp_path)
    tree = _checked_behind(root)
    _passed(capsys, tree)
    _main_edits_readme(root)
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    assert out["accept"] == [tree.name], out
    _passed(capsys, tree)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    assert reading["before"] == [], reading


def _timed_out_on(tree: Path) -> None:
    """An accept attempt on the change's build as it stands that ran out of time, as `precheck`
    or `accept` records one."""
    folder = _folder(tree)
    build = factory.accept_build(tree, folder)
    path = factory.accept_path(folder)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: {build}\nBy: autopilot\n"
        "Timed out: Its file (300s)\n\n- Its file: timed out after 300s\n",
        encoding="utf-8",
        newline="\n",
    )


EJECT_ON_CHECKS = {
    "failed": "its acceptance checks failed on its tree as it stands",
    "timed_out": "its acceptance checks timed out on its tree as it stands",
    "none": "its acceptance checks haven't passed on its tree as it stands",
}


@needs_uv
@pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
def test_eject_takes_checks_still_due_as_the_fault(tmp_path, capsys, attempt) -> None:
    """635 R5, R6: with no other fault named, a live change whose checks are still due before its
    commit (`accept_due()`) is ejected, cause `refusal`, the reason worded from its newest attempt,
    its branch never moved, recorded as begin records a change it leaves out: an `eject` after
    `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
    still refused."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["accept"] == [tree.name], out
    folder = _folder(tree)
    if attempt in ("failed", "passed"):
        _run(capsys, factory.cmd_accept, tree, "001")
        verdict = factory.landing._accept_state(tree, folder)
        assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
    elif attempt == "timed_out":
        _timed_out_on(tree)
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing moves"
    if attempt == "passed":
        assert code == 1 and "the train names no fault in" in out["refusals"][0], out
        return
    assert code == 0 and out["state"] == "ejected", out
    assert (out["reason"], out["cause"]) == (EJECT_ON_CHECKS[attempt], "refusal"), out
    stop = factory.run_records.read_land_stop(folder)
    assert stop["after"] == factory.run_records.BEGIN_AFTER, stop
    said = stop["problems"][0]
    assert EJECT_ON_CHECKS[attempt] in said, said
    assert said.endswith(
        "fix what they say, then /sdlc-factory:land 001, which runs them again after its yes"
    ), said
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    assert [json.loads(r)["cause"] for r in rows] == ["refusal"], rows


@needs_uv
def test_a_bring_up_that_pulled_begins_on_the_pulled_tip(tmp_path, capsys) -> None:
    """681 R17: a far-behind change's `base` pulls the remote's tip in, and the train begins on
    that tip, `moves` 0, the pull listed in begin's JSON."""
    root = _repo(tmp_path)
    _behind_one(root)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _move(root, 1)
    bare, mate = tmp_path / "origin.git", tmp_path / "mate"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    _move(mate, 2)
    _git(mate, "push", "-q", "origin", "main")
    tip = _git(mate, "rev-parse", "HEAD")
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    assert _git(root, "rev-parse", "main") == tip == out["tip"]
    state = factory.read_train(root)
    assert (state["base_tip"], state["expected"], state["moves"]) == (tip, tip, 0), state
    assert [p["state"] for p in out["pull"]] == ["pulled"], out


@needs_uv
def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:
    """635 R7: a far-behind change `--begin` brought up, ejected on its checks still due, which
    the eject can't undo, offers the bring-up's recorded undo as `moved_undo`, by `--stop`'s
    rule."""
    root = _repo(tmp_path)
    tree = _checked_behind(root)
    _passed(capsys, tree)
    _main_edits_readme(root)
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    moved = factory.read_train(root)["changes"][tree.name]["moved"]
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 0 and out["reason"] == EJECT_ON_CHECKS["none"], out
    assert moved["undo"] and out.get("moved_undo") == moved["undo"], out


@needs_uv
def test_a_train_whose_every_change_left_on_its_checks_ends_done(tmp_path, capsys) -> None:
    """635 R8: once every change has left on its checks, the train's reading says `done` with
    nothing landed, and no train state is left."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _checks(tree, ("Its file", "test -f aa.txt"))
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, tree)
    assert code == 0, out
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 0, out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "done", reading
    assert factory.read_train(root) is None


@needs_uv
def test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up(
    tmp_path, capsys, monkeypatch
) -> None:
    """635 R11 (nit 2026-12-27-24): when `fresh` refuses every far-behind change, no train begins
    and each refusal names its change, the reason, and the bring-up's way on, the one text
    `_record_left_out()` writes too."""
    root = _repo(tmp_path)
    _behind_one(root)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _move(root, 1)
    monkeypatch.setattr(
        factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty", None)
    )
    code, out = _begun(root, capsys, *trees)
    assert code == 1 and factory.read_train(root) is None, out
    for tree, said in zip(trees, out["refusals"], strict=True):
        way = factory.train.BRING_UP_WAY.format(num=tree.name.split("-")[0])
        assert said.startswith(f"{tree.name}: couldn't be brought up to date"), said
        assert said.endswith(f": {way}"), said


@needs_uv
@pytest.mark.parametrize("due", [True, False])
def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:
    """632 R5: `landing.accept_due()` is the one rule: `--begin`'s `accept` and the commit step's
    `before` both follow it, a change with no checks listed when it says so, and one whose checks
    never ran not listed when it says not."""
    root = _repo(tmp_path)
    plain = _ready(root, "aa", {"aa.txt": "aa\n"})
    checked = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(checked, ("Its file", "test -f bb.txt"))
    monkeypatch.setattr(factory.landing, "accept_due", lambda *a, **k: due)
    _asked(root, capsys)  # the land skill's question, before a person's begin (764)
    code, out = _begun(root, capsys, plain, checked)
    assert out["accept"] == ([plain.name, checked.name] if due else []), out
    for tree in (plain, checked):
        before = factory.landing._land_readiness(tree, _folder(tree), "person")["before"]
        assert ("accept" in before) is due, before


def test_a_printed_reset_quotes_a_tree_holding_a_space(tmp_path, monkeypatch) -> None:
    """647: each printed command that names a change's worktree, the way-on's `reset --keep` for
    `--stop` and `--eject` and a brought-up change's recorded undo, quotes the path, so a person
    pasting one into a shell runs it on that tree when the path holds a space."""
    L, tree, back = factory.train, tmp_path / "my trees" / "001-aa", "a" * 40
    reset = shlex.join(["git", "-C", str(tree), "reset", "--keep", back[:12]])
    for said in (L._left_way_on("stop", tree, "001", back),
                 L._rounds_way_on("stop", tree, "001", back, "b" * 40),
                 L._rounds_way_on("eject", tree, "001", back, "b" * 40)):  # fmt: skip
        assert reset in said, said
    monkeypatch.setattr(factory.landing, "_behind_count", lambda worktree, base: 99)
    monkeypatch.setattr(factory, "_git", lambda *args: back)
    monkeypatch.setattr(L, "write_train", lambda main, state: None)

    def killed(*args):
        raise KeyboardInterrupt("killed before the move")

    monkeypatch.setattr(factory, "fresh_branch", killed)
    state = {"changes": {tree.name: {}}}
    picked = [{"change": tree.name, "worktree": str(tree)}]
    with pytest.raises(KeyboardInterrupt):
        L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")
    undo = state["changes"][tree.name]["moved"]["undo"]
    assert shlex.split(undo) == ["git", "-C", str(tree), "reset", "--keep", back], undo
