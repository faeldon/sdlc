"""139: the train is gated once at its tip, and a red tip bisected, the change at fault ejected
(R5–R8, R17): acceptance checks as stacked, `commands.build` (185), a green build or round gate
reused (427, 484), a red tip bisected by `bisect_check` (564), the gate and the bisect run remotely
(572), and a train of one (217).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
import train_helpers
from factory_helpers import (
    ROOT,
    _folder,
    _recorded,
    git_calls,
    needs_uv,
)
from train_driver import drive_train, fake_claude, verdict
from train_helpers import (
    LIGHT_PATH,
    _answers,
    _begin,
    _closes,
    _commit,
    _config,
    _file_an_idea,
    _first_parent,
    _gate_attempts,
    _git,
    _keeping,
    _loop,
    _move,
    _plain_repo,
    _ready,
    _repo,
    _reviewed,
    _run,
    _step,
    _stubbed_loop,
    _three,
    _to_the_stack,
    _waits,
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


# -------------------------------------------------- the gate, once; a red tip bisected (R5–R8, R17)


@needs_uv
def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
    """R5: a train of three with no red gate, no fix and no move runs the base branch's check
    once, at the tip, in change 3's worktree, before any reviewer reads any change.

    R17: each landed change's commit holds `runs/land-train.md` with its place, what it stacked
    on, and the tip's gate: its verdict, commit and the change folder whose gate file holds it.

    310 R2: the plain readings of the train, driven to `done`, start no more git calls than
    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    `land`, `gate --land` and `land --close` start in process over it stay within
    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    root, trees = _three(tmp_path, check="true")
    _begin(root, capsys)
    calls = git_calls(monkeypatch)
    spans = _counted_readings(monkeypatch, calls)
    counted: list[int] = []

    def wrap(owner, name: str) -> None:
        real = getattr(owner, name)

        def step(*args, **kwargs):
            start = len(calls)
            try:
                return real(*args, **kwargs)
            finally:
                counted.append(len(calls) - start)

        monkeypatch.setattr(owner, name, step)

    wrap(factory.landing, "cmd_land")
    wrap(factory.landing, "cmd_land_close")
    wrap(factory, "cmd_gate")
    readings = drive_train(factory, root, capsys, strict=True)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    read = sum(end - start for start, end in spans)
    assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    steps = [(r["next"], r.get("change")) for r in readings]
    gates = [c for step, c in steps if step == "gate"]
    assert gates == [trees[2].name], "one gate, at the tip, in change 3's worktree"
    assert steps.index(("gate", trees[2].name)) < min(
        i for i, (step, _) in enumerate(steps) if step == "review"
    ), "before any reviewer"
    own = _closes(root)
    attempts = [a for name, sha in own.items() for a in _gate_attempts(root, sha, name)]
    assert len(attempts) == 1 and attempts[0]["verdict"] == "PASS", attempts
    assert attempts[0]["file"] == f".sdlc/work/{trees[2].name}/build/land-1.gate.md"
    # R17: each change's place in the train.
    names = [t.name for t in trees]
    tip_commit = None
    for k, name in enumerate(names, 1):
        text = _git(root, "show", f"{own[name]}:.sdlc/work/{name}/runs/land-train.md")
        lines = text.splitlines()
        assert f"TRAIN: {k} of 3" in lines, text
        assert f"STACKED ON: {names[k - 2] if k > 1 else 'main'}" in lines, text
        tip = next(ln for ln in lines if ln.startswith("TIP GATE: "))
        words = tip.split()
        assert words[2] == "PASS" and words[4] == f"{names[2]}/build/land-1.gate.md", tip
        tip_commit = tip_commit or words[3]
        assert words[3] == tip_commit, "one tip gate, named by every change"
    gated = _gate_attempts(root, own[names[2]], names[2])[0]["build"]
    assert tip_commit.startswith(gated) or gated.startswith(tip_commit), (tip_commit, gated)
    # 484 R11: the two under the tip were covered by its gate; the tip ran `check` itself.
    assert [_gate_field(root, n) for n in names] == ["train", "train", "full"]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_tip_ejects_the_change_at_fault(tmp_path, capsys) -> None:
    """R6, R7: a check that fails while change 2's file exists: the tip is red, the prefixes are
    bisected (at most 1 + ⌈log₂ 3⌉ gates before the re-stack), change 2 is ejected back to its
    pre-train commit with its reason and the gate file that shows why, 1 and 3 land, nothing of
    2 reaches the base branch, and the re-stacked tip is gated again.

    174 R4: `--eject` appends one row to `runs/ejections.jsonl` in the change it puts back, its
    landing round and cause, amended into the change's commit; no row of `costs.jsonl` is
    rewritten. `--stop`'s rows: `test_a_train_stacks_each_change_on_the_one_before` (416)."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    base = _git(root, "rev-parse", "main")
    costs = '{"session": "s-1", "role": "builder", "cost_usd": 0.5, "purpose": "build"}\n'
    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
    (_folder(trees[1]) / "runs" / "costs.jsonl").write_text(costs, encoding="utf-8")  # land commits
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name, trees[2].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    reason = last["ejected"][0]["reason"]
    assert "the gate failed" in reason and f"{trees[1].name}/build/land-1.gate.md" in reason
    steps = [(r["next"], r.get("change")) for r in readings]
    ejected_at = steps.index(("eject", trees[1].name))
    before = [c for step, c in steps[:ejected_at] if step == "gate"]
    assert len(before) <= 3 and before[0] == trees[2].name, before
    assert steps[ejected_at + 1 :].count(("gate", trees[2].name)) == 1, "the new tip, gated again"
    # R7: nothing of 2 on the base branch; its branch back as it was, with its reason.
    touched = _git(root, "log", "--format=", "--name-only", "main").splitlines()
    assert not any(p.startswith(f".sdlc/work/{trees[1].name}/") or p == "bb.txt" for p in touched)
    pre = readings[-1]["changes"][trees[1].name]["pre"]
    tree = trees[1]
    assert tree.exists() and _git(tree, "rev-parse", "HEAD^") == base, "its parent is its old base"
    assert subprocess.run(
        ["git", "-C", str(tree), "diff", "--quiet", pre, "HEAD", "--", ".", ":(exclude).sdlc/work"],
        capture_output=True,
    ).returncode == 0, "its tree outside its folder is its pre-train commit's"  # fmt: skip
    assert _git(tree, "status", "--porcelain") == "", "the record is in its commit"
    rel = f".sdlc/work/{tree.name}"
    step = factory.run_records.read_land_step(
        _git(tree, "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and step["problems"] == [f"ejected from the train: {reason}"]
    assert "GATE: 2 FAIL" in _git(tree, "show", f"HEAD:{rel}/runs/land-train.md")
    did = readings[ejected_at]["did"]
    assert did["state"] == "ejected" and did["undo"].startswith("git reset --keep "), did
    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    own = _closes(root)
    tips = _gate_attempts(root, own[trees[2].name], trees[2].name)
    assert [a["verdict"] for a in tips] == ["FAIL", "PASS"], tips
    # 174 R4: the ejection's row, amended in; `costs.jsonl` never rewritten.
    shown = _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl")
    rows = [json.loads(x) for x in shown.splitlines()]
    assert [(r["land"], r["cause"]) for r in rows] == [(1, "gate")], rows
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", rows[0]["at"]), rows
    assert _git(tree, "show", f"HEAD:{rel}/runs/costs.jsonl") + "\n" == costs, "never rewritten"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_kept_landing_change_ejects_only_its_change(tmp_path, capsys) -> None:
    """R8: a landing review that keeps a change in change 2 ejects change 2 alone; 1 and 3 land."""
    root, trees = _three(tmp_path, check="true")
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)

    review, arbitrate = _keeping(trees[1].name)

    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name, trees[2].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "kept 1 change" in last["ejected"][0]["reason"], last["ejected"]
    assert trees[1].exists() and _git(trees[1], "rev-parse", "HEAD^") == base, "its old base"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh(tmp_path, capsys) -> None:
    """A change ejected by its landing review, fixed and brought up to date with the base by hand,
    then landed again: already in place, its stack moves nothing, and the new landing opens a
    round of its own, never judged by the ejected round's kept change. Two changes, the second
    ejected, are enough (416)."""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)

    review, arbitrate = _keeping(trees[1].name)

    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
    assert [e["change"] for e in first["ejected"]] == [trees[1].name], first
    folder = _folder(trees[1])
    ejected_round = factory.land_round(folder)
    code, out, said = factory._sdlc(["resolve", trees[1].name], trees[1])
    assert code == 0 and out["state"] == "clean", said
    _begin(root, capsys, "person", trees[1].name)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [trees[1].name], last
    assert not last["ejected"], last["ejected"]
    rounds = {r["verdict"]["round"] for r in readings if r.get("next") == "review"}
    assert rounds == {ejected_round + 1}, "reviewed in a round of its own"


@needs_uv
def test_failing_acceptance_checks_as_stacked_eject_only_that_change(tmp_path, capsys) -> None:
    """R8: change 2's acceptance check passes on its own but fails once stacked on change 1
    (whose file it forbids): the check runs again on its stacked commit, and 2 alone is ejected,
    with the check's record named; 1 lands. (A change after the ejected one re-stacks and lands:
    `test_a_kept_landing_change_ejects_only_its_change`, 310.)"""
    root, trees = _three(tmp_path, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## No aa.txt\n\n```sh\ntest ! -f aa.txt\n```\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
    assert "build/land-accept.md" in last["ejected"][0]["reason"]
    steps = [(r["next"], r.get("change")) for r in readings]
    commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
    assert commit["before"] == ["accept"], "passed before the train, on its own base"
    assert ("accept", trees[1].name) in steps, "run again on the stacked commit"
    assert ("eject", trees[1].name) in steps
    record = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/build/land-accept.md")
    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1


def _slow_once_stacked(tmp_path: Path) -> tuple[Path, list[Path], Path]:
    """Two ready changes, aa and bb; bb's check passes alone and, once aa is under it, outlives
    the second it asks for until `warm` exists, as a check does whose first build is slow."""
    root, trees = _three(tmp_path, check="true", n=2)
    warm = tmp_path / "warm"
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## The tables match\n\nTimeout: 1\n\n"
        f"```sh\ntest ! -f aa.txt || test -f '{warm.as_posix()}' || sleep 5\n```\n",
        encoding="utf-8",
    )
    return root, trees, warm


@needs_uv
@pytest.mark.parametrize("then", ["run it again", "leave it out"])
def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch, then) -> None:
    """529 R11, R12: change 2's check passes alone and runs out of time once stacked: the loop
    stops with cause `review`, ejecting nothing, and says it ran out of time, which check, its
    limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    first, then leaving it out. A rerun that passes lands both with no ejection; the landing
    rerun instead leaves change 2 out, as any review stop does."""
    root, trees, warm = _slow_once_stacked(tmp_path)
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and not out["ejected"], out
    stopped = out["stopped"]
    two = trees[1].name
    assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", two), out
    why = stopped["reason"]
    for said in ("ran out of time", "The tables match (1s)", "build/land-accept.md",
                 "run them again", "raise the limit"):  # fmt: skip
        assert said in why, why
    assert "failed" not in why and "ship it by hand" not in why, why
    way = stopped["way_on"]
    assert way.startswith("factory.py accept 002, then rerun /sdlc-factory:land"), way
    assert way.index("factory.py accept 002") < way.index("leave 002 out"), way
    if then == "run it again":
        warm.write_text("", encoding="utf-8")
        code, ran = _run(capsys, factory.cmd_accept, trees[1], "002")
        assert (code, ran["verdict"], ran["timed_out"]) == (0, "PASS", False), ran
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True) and not out["ejected"], out
        assert out["landed"] == [t.name for t in trees], out
        return
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=two)
    assert code == 0 and ejected["cause"] == "review", ejected
    code, out, _ = _loop(root, capsys)
    assert (code, out["landed"]) == (0, [trees[0].name]), out
    assert [(e["change"], e["reason"]) for e in out["ejected"]] == [(two, why)], out


@needs_uv
def test_a_timeout_beside_another_fault_isnt_only_a_rerun(tmp_path, capsys, monkeypatch) -> None:
    """529 R12: with another problem in the round, running the checks again wouldn't land the
    change, so the reading gives no timeout to run again and the way on doesn't offer it."""
    root, trees, _ = _slow_once_stacked(tmp_path)
    _to_the_stack(root, capsys, trees)
    late = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "eject")[-1]
    assert late["timed_out"] == "The tables match (1s)", late
    monkeypatch.setattr(factory, "edit_problems", lambda root, folder: ["an agent edited spec.md"])
    code, both = _run(capsys, factory.train.cmd_train, root)
    assert both["next"] == "eject" and not both.get("timed_out"), both
    assert "ran out of time" in both["reason"] and "edited spec.md" in both["reason"], both
    stopped = factory.train._run_plan(root, both)[1]
    assert "factory.py accept" not in stopped["way_on"], stopped


@pytest.mark.parametrize(
    ("entry", "given"),
    [
        (None, None),
        ({"on": None, "stacking": None}, None),
        ({"on": "f0f0f0f", "stacking": None}, "f0f0f0f"),
        ({"on": "a1a1a1a", "stacked": "b2b2b2b", "stacking": None}, "a1a1a1a"),
        ({"on": "f0f0f0f", "stacking": "a1a1a1a"}, None),
    ],
    ids=["no-train", "uncommitted", "committed", "stacked", "mid-stack"],
)
def test_accept_base_is_the_trains_on_only_while_settled(
    tmp_path, monkeypatch, entry, given
) -> None:
    """511 R4: `accept` and `precheck` pass `--base <on>` only for a change live in a train whose
    entry has `on` set and no `stacking`: the merge base `train` found once it is committed, the
    commit of the change below once stacked; else none, and `sdlc.py` takes the merge base."""
    folder = tmp_path / ".sdlc" / "work" / "002-bb"
    named = None if entry is None else ({"changes": {folder.name: entry}}, entry)
    monkeypatch.setattr(factory.train, "train_names", lambda root, f: named)
    assert factory.accept_base(tmp_path, folder) == given


def _stacked_check(tmp_path: Path, command: str) -> tuple[Path, list[Path]]:
    """Two ready changes, aa and bb; bb's `checks.md` holds `command`."""
    root, trees = _three(tmp_path, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        f"# Checks\n\n> Acceptance checks.\n\n## Leaves aa.txt alone\n\n```sh\n{command}\n```\n",
        encoding="utf-8",
    )
    return root, trees


@needs_uv
def test_a_check_on_sdlc_base_passes_as_stacked(tmp_path, capsys) -> None:
    """511 R5: change 2's check compares against `"$SDLC_BASE"`, which as stacked is the train's
    `on`, change 1's commit, so change 1's file is no difference of 2's: it passes before the
    stack and again as stacked, and both land."""
    root, trees = _stacked_check(tmp_path, 'git diff --quiet "$SDLC_BASE" HEAD -- aa.txt')
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and not last["ejected"], last
    assert last["landed"] == [trees[0].name, trees[1].name], last
    steps = [(r["next"], r.get("change")) for r in readings]
    assert steps.count(("accept", trees[1].name)) == 1, "run again as stacked"
    # The `Close` commit's first parent is the change's own, which still holds its folder.
    record = _git(root, "show", f"main^:.sdlc/work/{trees[1].name}/build/land-accept.md")
    assert record.startswith("ACCEPT: PASS") and record.count("## Attempt") == 2, record


@needs_uv
def test_a_check_on_merge_base_fails_as_stacked(tmp_path, capsys) -> None:
    """511 R5: the same check written with `git merge-base HEAD main` passes before the stack and
    fails as stacked, where the merge base lies below change 1: change 2 is ejected."""
    check = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt'
    root, trees = _stacked_check(tmp_path, check)
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [trees[0].name], last
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
    commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
    assert commit["before"] == ["accept"], "passed before the train, on its own base"


@needs_uv
def test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change(tmp_path, capsys):
    """R8: change 2's behaviour check gives verdict lines that disagree, none of them first (a
    verdict after a preamble alone is read, as `opening()` says); mended once, it does so again,
    and asked afresh once (264, the person's step), again, which is a stop for the round and so
    2's ejection alone; 1 lands. (A change after the ejected one re-stacks and lands:
    `test_a_kept_landing_change_ejects_only_its_change`, 416.)"""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)
    unreadable = "I ran it first.\n\nVERDICT: CHANGES\n- CHANGE: x\n" + verdict(
        factory, "behaviour"
    )

    def review(folder: Path, n: int, role: str) -> None:
        text = unreadable if folder.name == trees[1].name else verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    def mend(folder: Path, n: int, role: str) -> None:
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(unreadable, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    readings = drive_train(factory, root, capsys, review=review, mend=mend)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert (
        "holds no VERDICT: PASS or VERDICT: CHANGES the script reads"
        in last["ejected"][0]["reason"]
    ), last["ejected"]
    steps = [(r["next"], r.get("change")) for r in readings]
    assert steps.count(("mend", trees[1].name)) == 1, "mended once"
    assert steps.count(("reask", trees[1].name)) == 1, "asked afresh once, then a stop"
    assert steps.index(("reask", trees[1].name)) < steps.index(("eject", trees[1].name))
    assert "/sdlc:ship" in last["ejected"][0]["reason"], last["ejected"]
    assert ("eject", trees[1].name) in steps
    mended = _git(
        trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/{factory.run_records.MENDED.as_posix()}"
    )
    assert mended.split("\n")[0] == "behaviour land-1"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1


@needs_uv
def test_a_landing_reask_with_no_mend_writes_a_vouched_reply(tmp_path, capsys):
    """264: the driver's own reask, with no `mend` or `reask` stand-in. Change 2's behaviour check
    has no evidence record, with its landing mend already spent, so the round asks it afresh; the
    driver's reply is vouched (`_recorded()`) as every other reply it writes, so 2 lands too."""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)

    def review(folder: Path, n: int, role: str) -> None:
        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
        reply.write_text(verdict(factory, role), encoding="utf-8")
        if folder.name == trees[1].name and role == "behaviour":
            with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                f.write(f"{role} land-{n}\n")
        else:
            _recorded(reply)

    readings = drive_train(factory, root, capsys, review=review)
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("reask", trees[1].name) in steps and ("mend", trees[1].name) not in steps, steps
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [t.name for t in trees] and not last["ejected"], last


# ------------------------------------------------------------- commands.build (185 R10–R16)


def _build_repo(
    tmp_path: Path,
    build: str | None = "true",
    when: str | None = None,
    sensitive: list[str] | None = None,
    check: str = "true",
) -> Path:
    """A scratch host whose base branch names `check`, and `build` and `build_when` when given,
    and `[review] sensitive` when given."""
    root = _repo(tmp_path, check=check)
    lines = [f"[commands]\ncheck = {json.dumps(check)}\n"]
    if build is not None:
        lines.append(f"build = {json.dumps(build)}\n")
    if when is not None:
        lines.append(f"build_when = {json.dumps(when)}\n")
    if sensitive is not None:
        lines.append(f"\n[review]\nsensitive = {json.dumps(sensitive)}\n")
    # A `sensitive` list given is the base's own `[review]` table, in the listing's place.
    (root / ".sdlc" / "config.toml").write_text(
        _config("".join(lines), light=sensitive is None), encoding="utf-8"
    )
    _git(root, "commit", "-q", "--allow-empty", "-am", "the base's commands")
    return root


@needs_uv
def test_gate_build_runs_the_bases_build_and_records_it(tmp_path, capsys) -> None:
    """185 R11: `gate --land --build` runs the base branch's `[commands] build`, never the
    checkout's, in a gate slot, and adds the attempt to `build/land-<n>.build.md`, first line
    `BUILD: <verdict>`, in the gate file's shape."""
    root = _build_repo(tmp_path, build="echo base-built")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    config = tree / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8").replace("echo base-built", "touch checkout-ran"),
        encoding="utf-8",
    )
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert out["to"] == f".sdlc/work/{tree.name}/build/land-1.build.md", out
    assert not (tree / "checkout-ran").exists(), "the checkout's build never runs"
    path = factory.land_build_path(_folder(tree), 1)
    text = path.read_text(encoding="utf-8")
    assert text.startswith("BUILD: PASS\n") and "Command: echo base-built" in text, text
    assert "base-built" in text.split("output:", 1)[1], text
    record = factory.read_gate_file(path)
    assert [a["verdict"] for a in record["attempts"]] == ["PASS"], record
    assert not factory.land_gate_path(_folder(tree), 1).exists(), "the gate's record is its own"


@needs_uv
def test_gate_build_records_its_own_landing_step(tmp_path, capsys) -> None:
    """470: `gate --land --build` records the landing step `build`, with its own `SINCE:`, and
    the gate before it leaves its own `gate` row in `runs/land-times.jsonl`; the plain gate still
    records `gate`."""
    root = _build_repo(tmp_path, build="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder = _folder(tree)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
    assert _waits(tree)[0] == "gate"
    step = folder / factory.run_records.LAND_STEP
    old = re.sub(r"(?m)^SINCE: .*$", "SINCE: 2000-01-01T00:00:00Z", step.read_text("utf-8"))
    step.write_text(old, encoding="utf-8", newline="\n")
    assert _run(capsys, factory.cmd_gate, tree, "001", True, build=True)[0] == 0
    rec = factory.run_records.read_land_step(step.read_text(encoding="utf-8"))
    assert rec["step"] == "build" and rec["since"] != "2000-01-01T00:00:00Z", rec
    times = factory.run_records.read_land_times(
        (folder / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
    )
    assert [r["step"] for r in times] == ["gate"], times


@needs_uv
def test_a_trains_lower_changes_show_its_gate_and_build(tmp_path, capsys) -> None:
    """470: while a train of three gates, then builds, at its tip, each live stacked change below
    the tip records the same step with its own place, `TRAIN: k of n`."""
    root = _build_repo(tmp_path, build="true", when=".")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "gate")
    assert readings[-1]["change"] == names[2], readings[-1]
    assert _run(capsys, factory.cmd_gate, trees[2], names[2].split("-")[0], True)[0] == 0
    for k, tree in enumerate(trees, 1):
        rec = factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text("utf-8")
        )
        assert (rec["step"], rec["train"]) == ("gate", {"k": k, "n": 3}), (k, rec)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "build")
    assert readings[-1]["change"] == names[2], readings[-1]
    code, out = _run(capsys, factory.cmd_gate, trees[2], names[2].split("-")[0], True, build=True)
    assert code == 0, out
    for k, tree in enumerate(trees, 1):
        rec = factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text("utf-8")
        )
        assert (rec["step"], rec["train"]) == ("build", {"k": k, "n": 3}), (k, rec)


@needs_uv
def test_a_bisected_gate_marks_only_its_prefix(tmp_path, capsys) -> None:
    """470: a red tip gated again by prefix records `gate` only on the changes in the prefix it
    gates: at prefix 2 of 3, change 1 reads `gate` and change 3 does not."""
    root, trees = _three(tmp_path, check="test ! -f cc.txt")
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(
        factory, root, capsys, until=lambda o: o.get("next") == "gate" and o.get("prefix") == 2
    )
    assert readings[-1]["change"] == names[1], readings[-1]
    # Change 1 was gated alone as prefix 1: set aside, so only prefix 2's gate can mark it.
    factory._record_land(trees[0], _folder(trees[0]), "wait", waits="nothing")
    assert _waits(trees[2])[0] == "wait", "the tip waits while the prefix is gated"
    assert _run(capsys, factory.cmd_gate, trees[1], names[1].split("-")[0], True)[0] == 0
    first = factory.run_records.read_land_step(
        (_folder(trees[0]) / factory.run_records.LAND_STEP).read_text("utf-8")
    )
    assert (first["step"], first["train"]) == ("gate", {"k": 1, "n": 3}), first
    assert _waits(trees[2])[0] == "wait", "outside the prefix: left as it is"


@needs_uv
def test_gate_build_refuses_without_a_build(tmp_path, capsys) -> None:
    """185 R11: with no `[commands] build` on the base branch, `gate --land --build` refuses and
    writes no record; `--build` without `--land` refuses too."""
    root = _build_repo(tmp_path, build=None)
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    assert code == 1 and "[commands] build" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_gate, tree, "001", False, build=True)
    assert code == 1 and "--land" in out["refusals"][0], out
    assert not list((_folder(tree) / "build").glob("land-*")), "no record on a refusal"


@needs_uv
@pytest.mark.parametrize(
    "build, when, sensitive, edited, due",
    [
        (None, None, None, "src/a.py", False),
        ("true", None, None, "docs/a.md", True),
        ("true", "^src/", None, "src/a.py", True),
        ("true", "^src/", None, "docs/a.md", False),
        ("true", "^src/", ["docs/"], "docs/a.md", True),
        ("true", "([", None, "docs/a.md", True),
    ],
    ids=["no-build", "when-unset", "when-matches", "when-misses", "sensitive", "bad-regex"],
)
def test_which_changes_call_for_the_build(tmp_path, build, when, sensitive, edited, due) -> None:
    """185 R12: a change calls for the build when the base branch sets it and `build_when` is
    unset, matches a path in its diff, or isn't a valid regex, or a path in its diff is on the
    base branch's `[review] sensitive`; never when the base sets no build."""
    root = _build_repo(tmp_path, build=build, when=when, sensitive=sensitive)
    tree = _ready(root, "bb", {edited: "bb\n"})
    assert factory.train.build_due(tree, "main") is due


@needs_uv
def test_a_train_of_one_runs_the_build_before_it_lands(tmp_path, capsys, monkeypatch) -> None:
    """185 R13: a train of one that never moved, whose change calls for the build: the train
    names `build` at its tip, the loop runs it, and its commit holds `build/land-1.build.md`."""
    root = _build_repo(tmp_path, build="true", when=".")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert f"train: build {tree.name}" in err, err
    own = _closes(root)[tree.name]
    record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/build/land-1.build.md")
    assert record.startswith("BUILD: PASS"), record


@needs_uv
def test_a_red_build_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    """185 R14: a red build at the tip stops the train, naming the exit and the record's file;
    never bisected, and the loop ejects nothing."""
    root = _build_repo(tmp_path, build="false", when=".")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "stop", out
    reason = out["stopped"]["reason"]
    assert "exit 1" in reason and f"{trees[1].name}/build/land-1.build.md" in reason, reason
    assert out["ejected"] == [] and out["undos"] == [] and "eject" not in err, out
    assert err.count("train: build") == 1, "run once, at the tip, never bisected"
    assert not (_folder(trees[0]) / "build" / "land-1.build.md").exists()


@needs_uv
@pytest.mark.parametrize(
    "build, when", [(None, None), ("true", "^nothing/")], ids=["no-build", "none-calls"]
)
def test_no_build_runs_unless_a_change_calls_for_it(tmp_path, capsys, monkeypatch, build, when):
    """185 R15: with no `commands.build`, or none of the train's changes calling for it, no build
    is planned and no `.build.md` is written. One change a case is enough (416)."""
    root = _build_repo(tmp_path, build=build, when=when)
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert "train: build" not in err, err
    listed = _git(root, "ls-tree", "-r", "--name-only", _closes(root)[tree.name])
    assert ".build.md" not in listed, listed


@needs_uv
def test_a_build_rounds_gate_never_runs_the_build(tmp_path, capsys) -> None:
    """185 R16: a build round's gate runs `[commands] check` alone; a red build changes nothing."""
    root = _build_repo(tmp_path, build="false", when=".")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert out["to"].endswith("build/round-1.gate.md"), out


# ------------------------------------------------- a green build reused past a patch round (427)


@contextlib.contextmanager
def _as_person():
    """The person's own commands, `patch` among them, refused inside an agent's session (456 R10):
    this suite may run in a builder's, so the marker is taken out for the block."""
    said = os.environ.pop(factory.AGENT_SESSION_ENV, None)
    try:
        yield
    finally:
        if said is not None:
            os.environ[factory.AGENT_SESSION_ENV] = said


def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    """The person's patch round on change `tree`, put back by a train, through `done`: `start`
    offers its kept landing line, `patch` opens it, the builder's edit writes `text` to `fixed`
    and its report, the patch gate passes, each reviewer passes when a review is due, and
    `patch-verdicts --record` ends it. The evidence
    judge, which reads a session's own stream, is stood in for."""
    num = tree.name.split("-")[0]
    real = factory.evidence.evidence_problems
    factory.evidence.evidence_problems = lambda *a, **k: []
    try:
        with _as_person():
            code, out = _run(capsys, factory.cmd_start, tree, num, "build")
            assert code == 0 and out["patch"]["kept"], out
            assert _run(capsys, factory.patch_round.cmd_patch, tree, num, None)[0] == 0
        (tree / fixed).parent.mkdir(parents=True, exist_ok=True)
        (tree / fixed).write_text(text, encoding="utf-8", newline="\n")
        report = factory.patch_path(_folder(tree), 1, "report")
        report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
        assert code == 0, out
        code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
        if out["next"] == "review":  # due on a sensitive path: every reviewer passes
            where = factory.patch_path(_folder(tree), 1, "reviews")
            where.mkdir(parents=True, exist_ok=True)
            read = factory.patch_round.review_build(tree, _folder(tree))
            for role in out["missing"]:
                reply = where / f"{role}.md"
                reply.write_text(verdict(factory, role), encoding="utf-8")
                # As `cmd_agent` records a reply, for the build it read (733).
                assert (
                    factory.patch_round.record_review_build(tree, _folder(tree), reply, read)
                    is None
                )
            code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
        assert out["next"] == "done" and out["recorded"], out
    finally:
        factory.evidence.evidence_problems = real


def _kept_then_fixed(
    tmp_path: Path,
    capsys,
    fixed: str,
    sensitive: list[str] | None = None,
    how: str = "same",
    when: str | None = "^src/",
    before=None,
) -> tuple[Path, list[dict]]:
    """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
    for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
    the tip, the review keeps a change and the train puts it back. The person's patch round builds
    the kept line by editing `fixed` (456). `how`: `same` reruns bb alone on the same base,
    `moved` after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on
    bb's worktree before the rerun begins. Returns bb's worktree and the second train's
    readings."""
    root = _build_repo(
        tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]
    )
    aa = _ready(root, "aa", {"aa.txt": "aa\n"})
    bb = _ready(root, "bb", {"src/bb.py": "bb = 1\n"})
    _move(root, 1)
    _begin(root, capsys, "auto", "2")
    review, arbitrate = _keeping(bb.name)
    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    assert ("build", bb.name) in [(r["next"], r.get("change")) for r in first], "built once"
    assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
    _patched(bb, capsys, fixed)
    if how == "moved":
        _move(root, 2)
    if before is not None:
        before(bb)
    names = ["1", "2"] if how == "batch" else ["2"]
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    assert code == 0 and out["order"][-1] == bb.name, out
    del aa
    return bb, drive_train(factory, root, capsys)


@needs_uv
def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """456 R18: a change a train put back keeps its landing commit; the person's done patch round
    on it is amended into that commit when the next train names `commit` for it, before it sets
    `pre`: its paths, and a `Patched (patch-1): …` paragraph just before the trailers, once. An
    untracked path the ask record listed as there before the round is refused, named, until it is
    gone; `build/patch-1.amended`, vouched, keeps a rerun from amending twice; and it lands."""
    root = _build_repo(tmp_path, build=None, sensitive=[LIGHT_PATH])
    bb = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder = _folder(bb)
    _move(root, 1)
    # Autopilot's train ejects on kept lines; a person's or an auto one patches in place (581 R2).
    with pytest.MonkeyPatch.context() as patched:
        patched.setattr(factory, "by_refusal", lambda *a: None)
        patched.setattr(factory, "autopilot_running", lambda root: True)
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
    (bb / "stray.txt").write_text("there before\n", encoding="utf-8")
    _patched(bb, capsys, "bb.txt")
    _begin(root, capsys, "person", "001")
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert (reading["next"], reading["change"]) == ("commit", bb.name), reading
    assert reading["changes"][bb.name]["pre"] is None, "named before pre is set"

    code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    (bb / "stray.txt").unlink()
    # Every path the landing stages is a literal pathspec, never a glob git expands.
    added, real = [], factory._git

    def spy(where, *args):
        if "add" in args[:2]:
            added.append(args)
        return real(where, *args)

    monkeypatch.setattr(factory, "_git", spy)
    code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert added and all(a[:2] == ("--literal-pathspecs", "add") for a in added), added
    monkeypatch.setattr(factory, "_git", real)
    body = _git(bb, "log", "-1", "--format=%B")
    paragraphs = body.split("\n\n")
    line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
    assert paragraphs[-2] == line and paragraphs[-1].startswith("Sdlc-"), paragraphs
    assert _git(bb, "show", "HEAD:bb.txt") == "said more"
    amended = factory.patch_path(folder, 1, "amended")
    assert amended.read_text(encoding="utf-8") == "bb.txt\n"
    assert factory.vouched(bb, folder, amended)
    head = _git(bb, "rev-parse", "HEAD")
    assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
    assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
    assert _git(bb, "status", "--porcelain") == ""

    last = drive_train(factory, root, capsys)[-1]
    assert last["next"] == "done" and last["landed"] == [bb.name], last
    assert _git(root, "show", "main:bb.txt") == "said more"


@needs_uv
def test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R3: change bb (002), at `stage: test` with a patch round that ended `done` before any
    landing commit, is landed by one `train --run` that ends `done`: its one `land` takes the round
    in, so the next reading sets its `pre` and stacks it on aa past the base's move, never naming
    `commit` for it twice in a row; the round's edit reaches the base branch."""
    root = _repo(tmp_path, check="true")
    _ready(root, "aa", {"aa.txt": "aa\n"})
    bb = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder, num = _folder(bb), bb.name.split("-")[0]
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, patch): say more\n", encoding="utf-8"
    )
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    with _as_person():
        code, out = _run(capsys, factory.patch_round.cmd_patch, bb, num, "R1")
        assert code == 0, out
    (bb / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    report = factory.patch_path(folder, 1, "report")
    report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
    assert _run(capsys, factory.cmd_gate, bb, num, False, False, True)[0] == 0
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, bb, num, True)
    assert out["next"] == "done" and out["recorded"], out
    _move(root, 1)
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys, "person")
    code, out, said = _loop(root, capsys)
    assert "twice in a row" not in json.dumps(out), out
    assert (code, out.get("done")) == (0, True), out
    assert bb.name in out["landed"], out
    steps = re.findall(r"^train: (\w+) (\S+)$", said, re.M)
    assert steps.count(("commit", bb.name)) == 1, steps
    assert ("stack", bb.name) in steps, steps
    assert _git(root, "show", "main:patched.txt") == "said more"
    message = _git(root, "log", "-1", "--format=%B", _closes(root)[bb.name])
    assert "\n\nPatched (patch-1): R1: say more\n\nSdlc-Landed: by=person" in message, message


def _newest_build_record(tree: Path) -> tuple[str, str]:
    """The newest `build/land-<n>.build.md` in change `tree`'s landed commit: its path from the
    change's folder, and its text."""
    root = tree.parents[2]
    own, rel = _closes(root)[tree.name], f".sdlc/work/{tree.name}"
    listed = _git(root, "ls-tree", "--name-only", f"{own}:{rel}/build").splitlines()
    newest = max((n for n in listed if re.fullmatch(r"land-\d+\.build\.md", n)),
                 key=lambda n: int(n[5:].split(".")[0]))  # fmt: skip
    return f"build/{newest}", _git(root, "show", f"{own}:{rel}/build/{newest}")


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    """427: a landing fix touching no `build_when` or sensitive path, on the same base, the same
    changes in the same order: the train names no `build`, appends a reused PASS to the tip's
    build record naming the attempt it came from, vouched, and its reading says so."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md")
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [bb.name], last
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) not in steps, steps
    [said] = [r["reused"] for r in readings if r.get("reused")][:1]
    assert said["change"] == bb.name and said["from"] == "land-1", said
    record, text = _newest_build_record(bb)
    assert record != "build/land-1.build.md", "the fix's round has a record of its own"
    root = bb.parents[2]
    assert factory.vouched_text(root, _folder(bb), record, text + "\n"), "vouched like any record"
    assert text.startswith("BUILD: PASS\n") and "Reused: land-1 attempt 1, build " in text, text
    assert "build: reused from land-1" in text and "Seconds:" not in text, text


@needs_uv
@pytest.mark.parametrize(
    "fixed, sensitive, how",
    [
        ("src/more.py", None, "same"),
        ("docs/bb.md", ["docs/"], "same"),
        ("docs/bb.md", None, "moved"),
        ("docs/bb.md", None, "batch"),
    ],
    ids=["build-when", "sensitive", "moved-base", "changed-batch"],
)
@pytest.mark.usefixtures("ejecting")
def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    tmp_path, capsys, fixed, sensitive, how
) -> None:
    """427: the build runs in full when the fix touches a `build_when` or sensitive path, the
    base moved, or the batch changed; nothing is reused."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
    assert readings[-1]["next"] == "done", readings[-1]
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) in steps, steps
    assert not [r for r in readings if r.get("reused")], "nothing reused"
    record, text = _newest_build_record(bb)
    assert record != "build/land-1.build.md" and "Reused:" not in text, text


def _ran_in_full(bb: Path, readings: list[dict]) -> None:
    """The second train named `build` for bb and reused nothing."""
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) in steps, steps
    assert not [r for r in readings if r.get("reused")], "nothing reused"


@needs_uv
@pytest.mark.parametrize("when", [None, "("], ids=["when-unset", "bad-regex"])
@pytest.mark.usefixtures("ejecting")
def test_no_reuse_without_a_valid_build_when(tmp_path, capsys, when) -> None:
    """427: with `build_when` unset or no valid regex, every change calls for the build
    (`build_due()`), and a docs-only fix still runs it in full: nothing says what it misses."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", when=when)
    _ran_in_full(bb, readings)


def _rewrite_build(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    """bb's `build/land-1.build.md` with `old` (once) as `new`, vouched unless told not to."""
    folder = _folder(tree)
    path = factory.land_build_path(folder, 1)
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, text
    text = text.replace(old, new)
    if vouch:
        factory._vouch(tree, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


def _build_failed(tree: Path) -> None:
    _rewrite_build(tree, "BUILD: PASS", "BUILD: FAIL", vouch=False)
    _rewrite_build(tree, "Verdict: PASS", "Verdict: FAIL")


@needs_uv
@pytest.mark.parametrize(
    "before",
    [
        lambda t: _rewrite_build(t, "Exit: 0", "Exit: 0 ", vouch=False),
        _build_failed,
        lambda t: _rewrite_build(t, "Command: true", "Command: make slow"),
        lambda t: _rewrite_build(t, "Exit: 0\n", "Exit: 0\nReused: land-0 attempt 1, build 0\n"),
    ],
    ids=["unvouched", "failed", "other-command", "itself-reused"],
)
@pytest.mark.usefixtures("ejecting")
def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(tmp_path, capsys, before) -> None:
    """427: the earlier green build is reused only from a record the script wrote (vouched), an
    attempt that passed, by the base branch's `[commands] build` as it stands, and that itself
    ran rather than reused another's; any other, and a docs-only fix runs the build in full."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", before=before)
    _ran_in_full(bb, readings)


def test_a_stack_matches_only_the_same_changes_in_the_same_order(tmp_path) -> None:
    """427: `_stack_matches()` holds for a commit exactly as many commits above the base as the
    train's changes, each bringing in the change at its place; the same count in another order,
    another change in one's place, or another base, never."""
    root = _plain_repo(tmp_path)
    base = _git(root, "rev-parse", "HEAD")
    for name in ("001-aa", "002-bb"):
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: x\n---\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", name)
    tip = _git(root, "rev-parse", "HEAD")
    matches = factory.train._stack_matches
    assert matches(root, tip, base, ["001-aa", "002-bb"])
    assert not matches(root, tip, base, ["002-bb", "001-aa"]), "reordered"
    assert not matches(root, tip, base, ["003-cc", "002-bb"]), "another change below the tip"
    assert not matches(root, tip, base, ["002-bb"]), "a change left out"
    assert not matches(root, tip, _git(root, "rev-parse", "HEAD^"), ["001-aa", "002-bb"])


@pytest.mark.portable
def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
    """427: a reading that reused a green build has the loop say so on its output, naming the
    landing round it came from and the change."""
    _answers(monkeypatch, [{}])
    reused = {"change": "002-bb", "from": "land-1", "attempt": 1, "build": "0" * 16}
    readings = iter([_step("close", reused=reused), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    err = capsys.readouterr().err
    assert code == 0 and "train: build reused from land-1 on 002-bb" in err, err


# ------------------------------------------- a green round gate reused at the landing (484)


def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    """A ready change whose build round's gate passed on its worktree, as a factory run leaves
    one: its record vouched, its attempt naming the tree it ran on. Its file is on the base first,
    so the round edits a tracked file, unless `tracked` is false: then it is new, and untracked
    as the gate runs."""
    if tracked:
        _commit(root, {f"{slug}.txt": "before\n"}, f"{slug}.txt on the base")
    tree = _ready(root, slug, {f"{slug}.txt": f"{slug}\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, tree.name.split("-")[0])
    assert code == 0 and out["verdict"] == "PASS", out
    return tree


def _rewrite_round(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    """The change's `build/round-1.gate.md` with `old` (once) as `new`, vouched unless told not."""
    folder = _folder(tree)
    path = factory.gate_path(folder, 1)
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, text
    text = text.replace(old, new)
    if vouch:
        factory._vouch(tree, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


def _round_tree(tree: Path) -> str:
    [line] = [x for x in factory.gate_path(_folder(tree), 1).read_text("utf-8").splitlines()
              if x.startswith("Worktree: ")]  # fmt: skip
    return line[len("Worktree: ") :]


def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
    """The train driven up to the first step past committing and stacking: the readings, and the
    train's state there."""
    readings = drive_train(
        factory, root, capsys, until=lambda r: r.get("next") not in ("commit", "stack", "marshal")
    )
    return readings, factory.read_train(root)


@needs_uv
@pytest.mark.parametrize(
    "case",
    ["code-move", "build-due", "unvouched", "newest-fails", "other-command", "pruned",
     "no-worktree", "untracked"],
)  # fmt: skip
def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
    """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
    due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
    command isn't the base's `check` now, its tree object is gone, it has no `Worktree:`, or a
    path was untracked as it ran (`Untracked:`), which a check reading git's index never saw
    (217 R2)."""
    root = _repo(tmp_path, check="true")
    if case == "build-due":
        slow = '[commands]\ncheck = "true"\nbuild = "true"\n'
        _commit(root, {".sdlc/config.toml": _config(slow)}, "a slow gate")
    tree = _gated(root, capsys, tracked=case != "untracked")
    if case == "code-move":
        _move(root, 1)
    else:
        _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    # Each record rewritten once `land` has committed it, as it would refuse an unvouched one.
    drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
    if case == "unvouched":
        _rewrite_round(tree, "Exit: 0", "Exit: 0 ", vouch=False)
    elif case == "newest-fails":
        _rewrite_round(tree, "Verdict: PASS", "Verdict: FAIL")
    elif case == "other-command":
        _rewrite_round(tree, "Command: true", "Command: make check")
    elif case == "pruned":
        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}", "Worktree: " + "ab" * 20)
    elif case == "no-worktree":
        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}\n", "")
    readings, state = _gate_named(root, capsys)
    assert readings[-1]["next"] == "gate" and readings[-1]["change"] == tree.name, readings[-1]
    assert factory.train.reusable_gate(state, tree.name) is None
    assert "rest" not in readings[-1] and not [r for r in readings if r.get("gate_reused")]


@needs_uv
def test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict(
    tmp_path, capsys, monkeypatch
) -> None:
    """484 R2: a train of one whose base moved only by an `inbox-commit` stands on its round gate;
    a conflict resolved while stacking (`conflict` or `replayed` in its entry, or
    `runs/land-resolved` in its folder) never does."""
    root = _repo(tmp_path, check="true")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    monkeypatch.setattr(factory.train, "_reuse_gate", lambda *a: "held for the test")
    readings, state = _gate_named(root, capsys)
    assert readings[-1]["next"] == "stop", "the reuse was tried, and stood in for here"
    found = factory.train.reusable_gate(state, tree.name)
    assert found and (found["from"], found["attempt"], found["scope"]) == ("round-1", 1, "full")
    assert found["tree"] == _round_tree(tree) and found["command"] == "true", found
    for key in ("conflict", "replayed"):
        changed = json.loads(json.dumps(state))
        changed["changes"][tree.name][key] = {"x": 1} if key == "conflict" else True
        assert factory.train.reusable_gate(changed, tree.name) is None, key
    marker = _folder(tree) / "runs" / "land-resolved"
    marker.write_text("land-1\n", encoding="utf-8")
    assert factory.train.reusable_gate(state, tree.name) is None, "runs/land-resolved"


@needs_uv
def test_a_train_of_one_reuses_its_round_gate(tmp_path, capsys) -> None:
    """484 R3, R6: a train of one whose base moved by an `inbox-commit` alone, its round gate
    green on its tree, runs no `gate`: its landing record holds a vouched reused PASS naming the
    round attempt, the reading says `gate_reused` once, `runs/land-train.md` a `REUSED GATE:` line
    after its `TIP GATE:`, and it closes."""
    root = _repo(tmp_path, check="true")
    tree = _gated(root, capsys)
    ran_on = _round_tree(tree)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [tree.name], last
    assert "gate" not in [r["next"] for r in readings], [r["next"] for r in readings]
    said = [r["gate_reused"] for r in readings if r.get("gate_reused")]
    assert said == [{"change": tree.name, "from": "round-1", "attempt": 1,
                     "tree": ran_on[:16], "ran": None}], said  # fmt: skip
    own = _closes(root)[tree.name]
    rel = f".sdlc/work/{tree.name}"
    text = _git(root, "show", f"{own}:{rel}/build/land-1.gate.md") + "\n"
    assert factory.vouched_text(root, _folder(tree), "build/land-1.gate.md", text), text
    assert text.startswith("GATE: PASS\n") and "Exit: reused\n" in text, text
    assert f"Reused: round-1 attempt 1, tree {ran_on[:16]}\n" in text, text
    assert "Seconds:" not in text and "Scope:" not in text, text
    lines = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
    at = next(i for i, x in enumerate(lines) if x.startswith("TIP GATE: PASS"))
    assert lines[at + 1] == f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]}", lines
    reused = [x for x in lines if x.startswith("REUSED GATE:")]
    assert not [x for x in reused if sdlc.run_records.TRAIN_GATE_RE.match(x)], "no GATE: line"
    assert _gate_field(root, tree.name) == "reused", "R11: its commit says so"


@needs_uv
def test_a_train_of_one_reuses_a_round_gate_taken_from_a_check(tmp_path, capfd) -> None:
    """559 R15: a lone change whose round gate was taken from a `check` lands on it as on any
    green round attempt: its landing record a reused PASS, the host's command run once in all."""
    ran = tmp_path / "ran"
    root = _repo(tmp_path, check=f'echo ran >> "{ran.as_posix()}"')
    _commit(root, {"aa.txt": "before\n"}, "aa.txt on the base")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    folder, num = _folder(tree), tree.name.split("-")[0]
    # The round as it was before its reviews: a check counts only for an unreviewed one.
    reviews = folder / "reviews"
    reviews.rename(tmp_path / "reviews")
    assert factory.cmd_check(tree, num) == 0
    capfd.readouterr()
    code, out = _run(capfd, factory.cmd_snapshot, tree, num, 1)
    assert code == 0 and out["gate"]["taken"] is True, out
    (tmp_path / "reviews").rename(reviews)
    _file_an_idea(root, capfd, 1)
    _begin(root, capfd)
    readings = drive_train(factory, root, capfd)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [tree.name], last
    assert "gate" not in [r["next"] for r in readings], [r["next"] for r in readings]
    text = _git(root, "show", f"{_closes(root)[tree.name]}:.sdlc/work/{tree.name}/"
                              "build/land-1.gate.md")  # fmt: skip
    assert "Exit: reused\n" in text and "Reused: round-1 attempt 1, tree " in text, text
    assert ran.read_text(encoding="utf-8").splitlines() == ["ran"]


@needs_uv
def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    """484 R5: in a train of two, the tip's stack holds the first change's code and folder, so
    its own round gate, green on its own tree, never stands for the landing gate."""
    root = _repo(tmp_path, check="true")
    _gated(root, capsys, "aa")
    bb = _gated(root, capsys, "bb")
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings, state = _gate_named(root, capsys)
    assert (readings[-1]["next"], readings[-1]["change"]) == ("gate", bb.name), readings[-1]
    assert factory.train.reusable_gate(state, bb.name) is None


def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    """A host whose base branch names `check`, `round_check` and, with `rest`, `land_rest`."""
    root = _repo(tmp_path)
    extra = "" if rest is None else f"land_rest = {json.dumps(rest)}\n"
    config = f'[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n{extra}'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    return root


def _gate_field(root: Path, name: str) -> str | None:
    """The `gate=` field on landed change `name`'s `Sdlc-Landed:` line (484 R11)."""
    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    return sdlc.metrics.parse_trailers(body)["landed"].get("gate")


def _landed_gate_text(root: Path, name: str) -> str:
    own = _closes(root)[name]
    return _git(root, "show", f"{own}:.sdlc/work/{name}/build/land-1.gate.md")


@needs_uv
def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    """484 R4, R6: a train of one past an `inbox-commit`, its round gate a round check whose
    changed paths' digest the landing's own list matches, with `land_rest` set: the train names
    `gate` with `rest`, `gate --land` runs `land_rest` in `check`'s place, told the same paths,
    its attempt `Scope: land_rest` with a `Reused:` line, the reading says `gate_reused` with what
    ran, and `runs/land-train.md` says `then <command>`."""
    rest = 'echo rest-ran "$SDLC_CHANGED"'
    root = _round_scoped(tmp_path, rest)
    tree = _gated(root, capsys)
    ran_on = _round_tree(tree)
    assert "Scope: round" in factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate["rest"] == rest, gate
    text = _landed_gate_text(root, tree.name)
    assert f"Command: {rest}\nScope: land_rest\n" in text, text
    assert f"Reused: round-1 attempt 1, tree {ran_on[:16]}\n" in text and "    aa.txt" in text
    said = [r["gate_reused"] for r in readings if r.get("gate_reused")]
    assert said == [{"change": tree.name, "from": "round-1", "attempt": 1, "tree": ran_on[:16],
                     "ran": rest}], said  # fmt: skip
    own = _closes(root)[tree.name]
    record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/runs/land-train.md")
    assert f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]} then {rest}" in record, record
    assert _gate_field(root, tree.name) == "rest", "R11"


@needs_uv
def test_a_remote_round_pass_is_reusable(tmp_path, capsys) -> None:
    """567 R11: a round attempt that passed on the base branch's `round_remote` stands for the
    landing gate as one on its `round_check` does: with `land_rest` set, the train names `gate`
    with `rest`, and `gate --land` runs `land_rest` in `check`'s place."""
    rest = 'echo rest-ran "$SDLC_CHANGED"'
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n'
        f'round_remote = "echo remote-ran"\nland_rest = {json.dumps(rest)}\n'
    )
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    tree = _gated(root, capsys)
    text = factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert "Command: echo remote-ran\nScope: round\n" in text, text
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate.get("rest") == rest, gate
    assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)


@needs_uv
def test_a_remote_round_gate_taken_before_the_report_runs_land_rest(tmp_path, capfd) -> None:
    """587: a builder's `check` runs `round_remote` before the round's report exists, and the
    snapshot takes it as the round's gate; the report and the reviews are written after it. With
    `land_rest` set, the landing's own changed paths are the ones the round check was told, so
    their digests match and `land_rest` runs in `check`'s place: the change folder, which the
    round wrote into after its gate, is in neither list (`_changed_with_fork()`)."""
    round_told, land_told = tmp_path / "round-told", tmp_path / "land-told"
    remote = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(round_told))}'
    rest = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(land_told))}'
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n'
        f"round_remote = {json.dumps(remote)}\nland_rest = {json.dumps(rest)}\n"
    )
    _commit(root, {".sdlc/config.toml": _config(config), "aa.txt": "before\n"}, "the gates")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"}, reported=False)
    folder, ident = _folder(tree), tree.name.split("-")[0]
    assert not (folder / "build" / "round-1.md").exists()
    assert factory.cmd_check(tree, ident) == 0
    (folder / "build").mkdir(exist_ok=True)
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    capfd.readouterr()
    assert factory.cmd_snapshot(tree, ident, 1) == 0
    assert json.loads(capfd.readouterr().out)["gate"]["taken"] is True
    _reviewed(folder)
    text = factory.gate_path(folder, 1).read_text(encoding="utf-8")
    assert f"Command: {remote}\nScope: round\n" in text and "From: check" in text, text
    [changed] = [x[len("Changed: ") :] for x in text.splitlines() if x.startswith("Changed: ")]
    _file_an_idea(root, capfd, 1)
    _begin(root, capfd)
    readings = drive_train(factory, root, capfd)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate.get("rest") == rest, gate
    assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)
    told = land_told.read_text(encoding="utf-8")
    assert told == round_told.read_text(encoding="utf-8"), told
    assert "aa.txt" in told.split("\n") and ".sdlc/work/" not in told, told
    assert factory.changed_digest(told) == changed


@needs_uv
@pytest.mark.parametrize("case", ["unset", "other-digest"])
def test_a_round_scope_gate_runs_check_without_its_remainder(tmp_path, capsys, case) -> None:
    """484 R4: with `land_rest` unset, or the round's `Changed:` digest not the landing's own
    list's, the landing gate runs `check` as before, and nothing says a gate was reused."""
    root = _round_scoped(tmp_path, None if case == "unset" else "echo rest-ran")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    if case == "other-digest":
        drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
        [line] = [x for x in factory.gate_path(_folder(tree), 1).read_text("utf-8").splitlines()
                  if x.startswith("Changed: ")]  # fmt: skip
        _rewrite_round(tree, line, "Changed: " + "0" * 64)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert "rest" not in gate and not [r for r in readings if r.get("gate_reused")], gate
    text = _landed_gate_text(root, tree.name)
    assert "Command: echo full-ran\n" in text and "Scope:" not in text and "Reused:" not in text
    assert _gate_field(root, tree.name) == "full", "R11"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:
    """484 R4: a red `land_rest` is a red gate, read as one: the change at fault, here the train's
    only one, is ejected and never closes."""
    root = _round_scoped(tmp_path, "echo rest-failed; false")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [r["change"] for r in readings if r["next"] == "eject"] == [tree.name], readings
    assert readings[-1]["landed"] == [] and tree.name not in _closes(root), readings[-1]
    assert not [r for r in readings if r.get("gate_reused")], "a red remainder reuses nothing"


# A line the repo's leak scan refuses, split so this file holds none.
LEAK = "Seen at /Users/" + "someone/x first.\n"


def _leaked(tree: Path) -> None:
    """A refused line written in change `tree`'s folder after its round gate, as the person's
    `tell` or a hand edit writes one."""
    with (_folder(tree) / "notes.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write(LEAK)


@needs_uv
@pytest.mark.parametrize("ran", ["reused", "land_rest", "check"])
@pytest.mark.usefixtures("ejecting")
def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
    """484 D6: a line the leak scan refuses, written in the change's folder after its round gate,
    makes its landing gate red whatever it would have run (a reused PASS, `land_rest`, or
    `check`), with nothing run: the record says `Exit: leak` and names the file and line, never
    the text, and the change is ejected, never closed."""
    if ran == "land_rest":
        root = _round_scoped(tmp_path, "echo rest-ran")
    else:
        root = _repo(tmp_path, check="echo full-ran")
    tree = _gated(root, capsys)
    if ran == "check":
        _move(root, 1)
    else:
        _file_an_idea(root, capsys, 1)
    _leaked(tree)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == tree.name and "(exit leak)" in eject["reason"], eject
    assert readings[-1]["landed"] == [] and tree.name not in _closes(root), readings[-1]
    assert not [r for r in readings if r.get("gate_reused")], "a leak reuses nothing"
    text = factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    assert f"{tree.name}/notes.md:1" in text and "    full-ran" not in text, text
    assert "Command: echo full-ran\n" in text and "Scope:" not in text and "Reused:" not in text
    assert "someone" not in text and "someone" not in json.dumps(readings)


@needs_uv
def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    """484 D6: the scan reads every change of the gated prefix, each folder in its own worktree,
    so a leak in the first change's folder reddens the tip's gate, the bisection finds the first
    change, and the second lands."""
    root = _repo(tmp_path, check="true")
    aa = _gated(root, capsys, "aa")
    bb = _gated(root, capsys, "bb")
    _leaked(aa)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [r["change"] for r in readings if r["next"] == "eject"] == [aa.name], readings
    assert readings[-1]["landed"] == [bb.name], readings[-1]
    assert aa.name not in _closes(root)


# A term only the main checkout's scratch terms file names, as a host's private one would.
TERM = "quokka" + "-harbour"


@needs_uv
@pytest.mark.parametrize("held", ["term", "clean"])
def test_a_term_in_a_pushed_file_is_a_red_landing_gate(tmp_path, capsys, held) -> None:
    """594: a term of the main checkout's `.sdlc/terms.local` in a doc the change edits, outside
    its folder, makes its landing gate red with nothing run, though the remote gate stand-in
    would pass where the terms aren't: the record names `<path>:<line>`, never the text, says the
    line is in the change's code or docs and offers no `defuse` for it, and the train patches the
    change in place (581): once its builder takes the term out, it lands. Without the term, it
    lands through the remote."""
    root = _repo(tmp_path)
    config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
    ignore = ".claude/worktrees/\n.sdlc/terms.local\n"
    _commit(root, {".sdlc/config.toml": _config(config), ".gitignore": ignore}, "the gates")
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    line = f"Seen at {TERM} first.\n" if held == "term" else "Seen first.\n"
    tree = _ready(root, "aa", {"docs/guide.md": f"# Guide\n{line}"})
    _begin(root, capsys)
    patched = lambda r: r.get("next") == "patch"  # noqa: E731
    readings = drive_train(factory, root, capsys, until=patched)
    if held == "clean":
        assert readings[-1]["landed"] == [tree.name], readings[-1]
        assert "Remote: land_remote" in _landed_gate_text(root, tree.name)
        return
    assert patched(readings[-1]) and readings[-1]["change"] == tree.name, readings[-1]
    assert not [r for r in readings if r["next"] == "eject"], readings
    text = factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    assert "  docs/guide.md:2\n" in text and "remote-said" not in text, text
    assert "the change's code or docs" in text and "defuse" not in text, text
    assert TERM not in text and TERM not in json.dumps(readings)

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> None:
        (tree / "docs" / "guide.md").write_text("# Guide\nSeen first.\n", "utf-8", newline="\n")

    readings = drive_train(factory, root, capsys, builder=builder)
    assert readings[-1]["landed"] == [tree.name], readings[-1]
    assert not [r for r in readings if r["next"] == "eject"], readings


def test_a_pushed_file_list_git_cannot_give_is_a_hit(tmp_path, monkeypatch) -> None:
    """594: with terms to look for, a landing whose pushed files git can't list is refused, never
    read as clean: `pushed_leaks()` gives `UNLISTED`, which reddens the gate."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    assert factory.train.pushed_leaks(root) == []
    monkeypatch.setattr(factory, "_git_z", lambda root, *args: None)
    assert factory.train.pushed_leaks(root) == [factory.train.UNLISTED]


@pytest.mark.parametrize("case", ["symlink", "dirty", "uncommitted"])
def test_the_leak_scan_reads_what_the_landing_pushes(tmp_path, case) -> None:
    """610: `pushed_leaks()` reads each pushed file's committed content, what git pushes, so a
    symlink is read by the target text git stores, never by what it points at, and a clean
    working tree over a committed hit hides nothing. A term in a tracked file's uncommitted text
    is still refused, as before: reading the commit only adds hits."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    (root / ".git" / "info" / "exclude").write_text(".sdlc/terms.local\n", "utf-8", newline="\n")
    _git(root, "checkout", "-q", "-b", "change")
    (root / "docs").mkdir()
    if case == "symlink":
        (root / "docs" / f"{TERM}.md").write_text("Seen first.\n", "utf-8", newline="\n")
        os.symlink(f"{TERM}.md", root / "docs" / "link.md")
        _git(root, "add", "docs")
        _git(root, "commit", "-q", "-m", "a link")
        assert (root / "docs" / "link.md").read_text(encoding="utf-8") == "Seen first.\n"
        assert factory.train.pushed_leaks(root) == ["docs/link.md:1"]
        return
    committed = f"# Guide\nSeen at {TERM} first.\n" if case == "dirty" else "# Guide\nSeen.\n"
    _commit(root, {"docs/guide.md": committed}, "a guide")
    dirty = "# Guide\nSeen first.\n" if case == "dirty" else f"# Guide\nSeen.\n{TERM}\n"
    (root / "docs" / "guide.md").write_text(dirty, encoding="utf-8", newline="\n")
    want = ["docs/guide.md:2"] if case == "dirty" else ["docs/guide.md:3"]
    assert factory.train.pushed_leaks(root) == want


# ------------------------------------------------ a red tip bisected by `bisect_check` (564)


# What a bisected prefix's stand-in `bisect_check` writes, in the git common dir so no worktree
# changes, before it runs the train's own check: where it ran and what it was told.
SEEN = "bisect-seen"
NARROW = (
    'printf "%s|%s|%s\\n" "$PWD" "${SDLC_RED_GATE-unset}" "${SDLC_RED_ATTEMPT-unset}" '
    f'>> "$(git rev-parse --git-common-dir)/{SEEN}"; test ! -f bb.txt'
)


def _seen(root: Path) -> list[list[str]]:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / SEEN
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [line.split("|") for line in lines]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_tip_is_bisected_by_bisect_check(tmp_path, capsys) -> None:
    """564 R3, R8, R4: three changes, `check` red while change 2's file exists, the base branch
    naming `bisect_check`: the red tip is gated by `check`, each bisected prefix runs
    `bisect_check` in its place, told the tip's red record by absolute path and its attempt, its
    attempt `Scope: bisect` with a `Bisects:` line from the change folders; a bisect red next to a
    bisect green ejects change 2 with a reason naming `bisect_check`, before any full gate there;
    the new tip is gated by `check` again, and the two land."""
    root = _repo(tmp_path)
    config = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, cc.name], last
    gates = [(r["change"], r.get("bisect")) for r in readings if r["next"] == "gate"]
    assert gates == [(cc.name, None), (aa.name, NARROW), (bb.name, NARROW), (cc.name, None)]
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "by bisect_check" in eject["reason"], eject
    red = cc / ".sdlc" / "work" / cc.name / "build" / "land-1.gate.md"
    seen = _seen(root)
    assert [Path(where).resolve() for where, _, _ in seen] == [aa.resolve(), bb.resolve()], seen
    for _, told, attempt in seen:
        assert Path(told).is_absolute() and Path(told).resolve() == red.resolve(), told
        assert attempt == "1"
    text = _landed_gate_text(root, aa.name)
    bisects = f"Scope: bisect\nBisects: {cc.name}/build/land-1.gate.md attempt 1\n"
    assert f"Command: {NARROW}\n{bisects}" in text, text
    assert str(tmp_path) not in text and str(tmp_path.resolve()) not in text, "no machine path"
    assert [_gate_field(root, n) for n in (aa.name, cc.name)] == ["train", "full"]
    own = _closes(root)
    record = f"{own[aa.name]}:.sdlc/work/{aa.name}/runs/land-train.md"
    [line] = [x for x in _git(root, "show", record).splitlines() if x.startswith("TIP GATE: ")]
    where = line.split()[-1]
    assert where.startswith(f"{cc.name}/build/land-"), "the tip's check, never a bisect's"
    tip = _git(root, "show", f"{own[cc.name]}:.sdlc/work/{where}")
    assert tip.startswith("GATE: PASS") and "Scope:" not in tip, "the new tip gated by check"


@needs_uv
def test_bisect_check_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    """564 R2, R4: a `bisect_check` set only in a change's own checkout is never run: every
    prefix runs the base branch's `check`, and no attempt says `Scope: bisect`."""
    root = _repo(tmp_path, check="test ! -f bb.txt")
    own = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": _config(own)})
    bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["landed"] == [aa.name, cc.name], readings[-1]
    assert not [r for r in readings if r.get("bisect")], "no step names a bisect"
    assert _seen(root) == [], "the change's own bisect_check never ran"
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "bisect_check" not in eject["reason"], eject
    for name in (aa.name, cc.name):
        assert "Scope:" not in _landed_gate_text(root, name)


# ------------------------------------------------ a landing gate and a bisect run remotely (572)


# What a bisected prefix's stand-in `bisect_remote` writes, as `NARROW` does, to its own file.
REMOTE_SEEN = "bisect-remote-seen"
NARROW_REMOTE = NARROW.replace(SEEN, REMOTE_SEEN)


def _remote_seen(root: Path) -> list[list[str]]:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / REMOTE_SEEN
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [line.split("|") for line in lines]


@needs_uv
def test_a_remote_tip_gate_covers_the_train_and_lands_gate_full(tmp_path, capsys) -> None:
    """572 R8: two changes, the base branch naming `land_remote`: the tip is gated once, by the
    remote, its attempt `Remote: land_remote`; its PASS covers the train, so the tip lands
    `gate=full` and the change under it `gate=train`."""
    root = _repo(tmp_path)
    config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, bb.name], last
    assert [r["change"] for r in readings if r["next"] == "gate"] == [bb.name], readings
    text = _landed_gate_text(root, bb.name)
    assert "Command: echo remote-said\nRemote: land_remote\nBuild: " in text, text
    assert [_gate_field(root, n) for n in (aa.name, bb.name)] == ["train", "full"]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_remote_tip_is_bisected_remotely(tmp_path, capsys) -> None:
    """572 R8: three changes, `land_remote` red while change 2's file exists: that red is the
    tip's; each bisected prefix runs `bisect_remote` in `bisect_check`'s place (which would be
    red everywhere), told the tip's red record, its attempt `Scope: bisect`, `Bisects:` and
    `Remote: bisect_remote`; change 2 is ejected naming `bisect_check`, and the new tip, gated
    by `land_remote` again, lands the two."""
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "true"\nland_remote = "test ! -f bb.txt"\n'
        f'bisect_check = "exit 1"\nbisect_remote = {json.dumps(NARROW_REMOTE)}\n'
    )
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, cc.name], last
    gated = [r["change"] for r in readings if r["next"] == "gate"]
    assert gated == [cc.name, aa.name, bb.name, cc.name], gated
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "by bisect_check" in eject["reason"], eject
    red = cc / ".sdlc" / "work" / cc.name / "build" / "land-1.gate.md"
    seen = _remote_seen(root)
    assert [Path(where).resolve() for where, _, _ in seen] == [aa.resolve(), bb.resolve()], seen
    assert {(Path(told).resolve(), n) for _, told, n in seen} == {(red.resolve(), "1")}, seen
    bisects = f"Scope: bisect\nBisects: {cc.name}/build/land-1.gate.md attempt 1\n"
    text = _landed_gate_text(root, aa.name)
    assert f"Command: {NARROW_REMOTE}\n{bisects}Remote: bisect_remote\nBuild: " in text, text
    first = _landed_gate_text(root, cc.name)
    assert "Verdict: FAIL\nCommand: test ! -f bb.txt\nRemote: land_remote\n" in first, first
    own = _closes(root)
    record = f"{own[aa.name]}:.sdlc/work/{aa.name}/runs/land-train.md"
    [line] = [x for x in _git(root, "show", record).splitlines() if x.startswith("TIP GATE: ")]
    tip = _git(root, "show", f"{own[cc.name]}:.sdlc/work/{line.split()[-1]}")
    assert tip.startswith("GATE: PASS") and "Remote: land_remote" in tip, "the new tip, remote"
    assert [_gate_field(root, n) for n in (aa.name, cc.name)] == ["train", "full"]


@needs_uv
def test_bisect_remote_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    """572 R1: a `bisect_remote` set only in a change's own checkout never runs: each bisected
    prefix runs the base branch's `bisect_check` here, and no attempt says `Remote:`."""
    root = _repo(tmp_path)
    config = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    own = config + f"bisect_remote = {json.dumps(NARROW_REMOTE)}\n"
    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": _config(own)})
    bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["landed"] == [aa.name, cc.name], readings[-1]
    assert _remote_seen(root) == [], "the change's own bisect_remote never ran"
    assert len(_seen(root)) == 2, "the base branch's bisect_check ran at each prefix"
    for name in (aa.name, cc.name):
        assert "Remote:" not in _landed_gate_text(root, name)


def _remote_record(verdict: str, build: str, said: str, remote: str) -> str:
    """A landing gate record of one attempt a remote decided, with `said` its scope lines."""
    exit_ = "0" if verdict == "PASS" else "1"
    return (f"GATE: {verdict}\n\n## Attempt 1\n\nVerdict: {verdict}\nCommand: ./check.sh --remote\n"
            f"{said}Remote: {remote}\nBuild: {build}\nExit: {exit_}\nSeconds: 1.0\n"
            "Tree: unchanged\n\nLast 80 lines of its output:\n\n    said\n")  # fmt: skip


@pytest.mark.portable
def test_a_remote_bisect_red_ejects_as_a_local_one(tmp_path, monkeypatch) -> None:
    """572 R8: read from the changes' own records by the train's reader, a remote tip's red is
    the tip's red (`_tip_red()`), and a remote bisect's red next to a remote bisect's green
    ejects the change at fault, its reason naming `bisect_check`, as a local one does."""
    monkeypatch.setattr(factory, "_base_check", lambda root, base: "true")
    monkeypatch.setattr(factory, "vouched", lambda root, folder, path: True)
    bisects = "Scope: bisect\nBisects: c/build/land-1.gate.md attempt 1\n"
    records = {"a": ("PASS", bisects, "bisect_remote"), "b": ("FAIL", bisects, "bisect_remote"),
               "c": ("FAIL", "", "land_remote")}  # fmt: skip
    trees = {}
    for name, (said_verdict, said, remote) in records.items():
        trees[name] = tmp_path / name
        build = trees[name] / ".sdlc" / "work" / name / "build"
        build.mkdir(parents=True)
        text = _remote_record(said_verdict, f"{name * 4}", said, remote)
        (build / "land-1.gate.md").write_text(text, encoding="utf-8", newline="\n")
    state = _bisect_state(["a", "b", "c"], [])
    for name in trees:
        state["changes"][name]["stacked"] = f"{name * 4}1234"
    step = factory.train._named_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["change"]) == ("eject", "b"), (step, state["gates"])
    assert "the gate failed on the stack up to b by bisect_check (exit 1)" in step["reason"], step
    assert factory.train._tip_red(state)["change"] == "c"


def _gate_entry(change: str, verdict: str, attempt: int = 1, **more) -> dict:
    """A train state's gate entry on change `change`'s stacked commit, `s-<change>` unless `more`
    names its `commit`."""
    entry = {"change": change, "commit": f"s-{change}", "attempt": attempt, "verdict": verdict,
             "exit": "0" if verdict == "PASS" else "1", "prefix": 0,
             "file": f"{change}/build/land-1.gate.md", "scope": "full", "command": "true",
             "reused": None, "bisects": None}  # fmt: skip
    return entry | more


def _bisected(red: str, attempt: int = 1) -> dict:
    """What a bisect entry told of `red`'s attempt carries."""
    return {"scope": "bisect", "bisects": f"{red}/build/land-1.gate.md attempt {attempt}"}


def _bisect_state(names: list[str], gates: list[dict], **changes: dict) -> dict:
    """A train over `names`, each stacked at `s-<name>` with no worktree but what `changes` gives
    it, holding `gates`."""
    return {
        "base": "main", "base_tip": "t", "order": names, "gates": gates, "ejections": [],
        "changes": {n: {"stacked": f"s-{n}", "on": "x"} | changes.get(n, {}) for n in names},
    }  # fmt: skip


@pytest.fixture
def _commands(monkeypatch):
    """The base branch's commands as a dict the test fills, the train's records read as none: a
    train state alone decides the step."""
    commands = {"check": "true"}
    monkeypatch.setattr(factory, "_base_command", lambda root, base, key: commands.get(key))
    monkeypatch.setattr(factory.train, "_read_gates", lambda main, state, trees: [])
    return commands


@pytest.mark.portable
def test_a_bisect_pass_at_the_new_tip_never_settles_it(tmp_path, _commands) -> None:
    """564 R7 (a): the last change was at fault and is ejected; the new tip's stacked commit holds
    the bisect PASS that found it: the next step is `gate` at the tip, run by `check`."""
    _commands["bisect_check"] = "narrow"
    gates = [_gate_entry("c", "FAIL"), _gate_entry("b", "PASS", **_bisected("c"))]
    state = _bisect_state(["a", "b", "c"], gates, c={"ejected": True})
    trees = dict.fromkeys("abc", tmp_path)
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert step == {"next": "gate", "change": "b", "prefix": 2, "of": 2}, step
    assert factory.train.bisect_for(tmp_path, state, "b") is None, "a tip runs check"


def _tip_record(tmp_path: Path, name: str = "c") -> Path:
    """The tip's worktree, holding its red gate record."""
    tree = tmp_path / "tip"
    record = tree / ".sdlc" / "work" / name / "build" / "land-1.gate.md"
    record.parent.mkdir(parents=True)
    record.write_text("GATE: FAIL\n", encoding="utf-8", newline="\n")
    return tree


@pytest.mark.portable
def test_a_bisect_pass_bound_to_an_old_red_is_bisected_again(tmp_path, _commands) -> None:
    """564 R7 (b): change b was ejected by a bisect; the tip, restacked, is red again by `check`.
    The bisect PASS at prefix 1, told of the tip's first red, is no verdict now: prefix 1 is
    gated again, by `bisect_check` told the new red, never read green to eject the tip."""
    _commands["bisect_check"] = "narrow"
    tip = _tip_record(tmp_path)
    gates = [
        _gate_entry("c", "FAIL"),
        _gate_entry("a", "PASS", **_bisected("c")),
        _gate_entry("b", "FAIL", **_bisected("c")),
        _gate_entry("c", "FAIL", 2, commit="s-c2"),
    ]
    state = _bisect_state(["a", "b", "c"], gates, b={"ejected": True},
                          c={"stacked": "s-c2", "worktree": str(tip)})  # fmt: skip
    trees = {"a": tmp_path, "b": tmp_path, "c": tip}
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["change"], step["prefix"]) == ("gate", "a", 1), step
    assert step["bisect"] == "narrow"
    command, env, said = factory.train.bisect_for(tmp_path, state, "a")
    assert said == "c/build/land-1.gate.md attempt 2", "told the red as it is now"
    assert env["SDLC_RED_ATTEMPT"] == "2"


@pytest.mark.portable
def test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault(tmp_path, _commands) -> None:
    """564 R8: a bisect red at prefix 2 above a bisect green at prefix 1 ejects change b, with
    no full gate at prefix 2 first, its reason naming `bisect_check`; a `check` red says no such
    thing."""
    _commands["bisect_check"] = "narrow"
    gates = [
        _gate_entry("c", "FAIL"),
        _gate_entry("a", "PASS", **_bisected("c")),
        _gate_entry("b", "FAIL", **_bisected("c")),
    ]
    state = _bisect_state(["a", "b", "c"], gates)
    step = factory.train._named_gate(tmp_path, {}, state, {})
    assert (step["next"], step["change"]) == ("eject", "b"), step
    assert "the gate failed on the stack up to b by bisect_check (exit 1)" in step["reason"], step
    gates[2] = _gate_entry("b", "FAIL")
    step = factory.train._named_gate(tmp_path, {}, state, {})
    assert step["next"] == "eject" and "bisect_check" not in step["reason"], step


@pytest.mark.portable
def test_bisect_for_names_the_tip_red_only_when_every_condition_holds(tmp_path, _commands) -> None:
    """564 R3, R4: `bisect_for()` gives the base branch's `bisect_check`, the absolute path of the
    tip's red record and its attempt, and the `Bisects:` line, only at a live prefix below a red
    tip whose record is there; unset, at the tip, with a green tip, a bisect the newest at the
    tip, or the record gone, None, and the prefix runs `check`."""
    tip = _tip_record(tmp_path)
    gates = [_gate_entry("c", "FAIL", 3)]
    state = _bisect_state(["a", "b", "c"], gates, c={"worktree": str(tip)})
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "the key unset"
    _commands["bisect_check"] = "narrow"
    command, env, said = factory.train.bisect_for(tmp_path, state, "b")
    record = tip / ".sdlc" / "work" / "c" / "build" / "land-1.gate.md"
    assert command == "narrow" and said == "c/build/land-1.gate.md attempt 3"
    assert env == {"SDLC_RED_GATE": str(record.absolute()), "SDLC_RED_ATTEMPT": "3"}
    assert Path(env["SDLC_RED_GATE"]).is_absolute()
    assert factory.train.bisect_for(tmp_path, state, "c") is None, "never at the tip"
    gates.append(_gate_entry("c", "PASS", 4, **_bisected("c", 3)))
    assert factory.train.bisect_for(tmp_path, state, "a") is not None, "a bisect isn't the red"
    gates.append(_gate_entry("c", "PASS", 5))
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "a green tip"
    gates.pop()
    record.unlink()
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "its record gone"


@pytest.mark.portable
def test_bisect_remote_alone_bisects_nothing(tmp_path, _commands) -> None:
    """572 R6: `bisect_remote` stands in for `bisect_check` only: with `bisect_check` unset, a
    prefix below a red tip is no bisect (`bisect_for()` None), so its gate runs `check`."""
    tip = _tip_record(tmp_path)
    state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
    _commands["bisect_remote"] = "remote"
    assert factory.train.bisect_for(tmp_path, state, "a") is None
    _commands["bisect_check"] = "narrow"
    assert factory.train.bisect_for(tmp_path, state, "a")[0] == "narrow", "the local command"


@pytest.mark.portable
def test_without_bisect_check_every_prefix_runs_check(tmp_path, _commands) -> None:
    """564 R4: with the base branch naming no `bisect_check`, a bisected prefix's step names no
    `bisect`, and a bisect entry left in the state is no verdict at the tip."""
    tip = _tip_record(tmp_path)
    state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
    trees = {"a": tmp_path, "b": tmp_path, "c": tip}
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert step == {"next": "gate", "change": "a", "prefix": 1, "of": 3, "green": 0, "red": 3}
    state["gates"] = [_gate_entry("c", "PASS", **_bisected("c"))]
    step = factory.train._named_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["prefix"]) == ("gate", 3), "a bisect pass never settles a tip"


@pytest.mark.portable
def test_a_bisect_pass_is_no_tip_gate_line() -> None:
    """564 R9: `runs/land-train.md` names no `TIP GATE:` from a bisect's pass; it lists the gate
    among those the change took part in, and a `check` pass is still the tip's line."""
    state = _bisect_state(["a", "b"], [])
    bisect = _gate_entry("a", "PASS", **_bisected("b"))
    text = factory.train.train_record(state, "a", [bisect])
    assert "TIP GATE:" not in text and "GATE: 0 PASS s-a" in text, text
    full = _gate_entry("b", "PASS", commit="s-b")
    text = factory.train.train_record(state, "a", [bisect, full])
    assert "TIP GATE: PASS s-b b/build/land-1.gate.md" in text, text
    assert factory.train.covers(full) and not factory.train.covers(bisect)


@pytest.mark.portable
def test_train_run_says_a_gate_was_reused(tmp_path, capsys, monkeypatch) -> None:
    """484 R6: a reading that reused a round gate has the loop say so on its output, naming the
    round it came from and the change, and its exit JSON lists it in `gates_reused`."""
    _answers(monkeypatch, [{}])
    reused = {"change": "002-bb", "from": "round-2", "attempt": 1, "tree": "0" * 16, "ran": None}
    readings = iter([_step("close", gate_reused=reused), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    said = capsys.readouterr()
    assert code == 0 and "train: gate reused from round-2 on 002-bb" in said.err, said.err
    assert json.loads(said.out)["gates_reused"] == [reused]
    readings = iter([_step("close"), {"next": "done"}])
    capsys.readouterr()
    factory.train._run_loop(tmp_path)
    said = capsys.readouterr()
    assert "gate reused" not in said.err and json.loads(said.out)["gates_reused"] == []


# ---------------------------------------------------------------- a train of one is gated (217)


def _fresh_before_begin(root: Path, tree: Path) -> None:
    """The base moves and the change's branch is brought onto it before the train begins, as
    `factory.py fresh` leaves it: nothing of the change committed yet, so a fast-forward."""
    _move(root, 1)
    _git(tree, "merge", "-q", "--ff-only", "main")


@needs_uv
@pytest.mark.parametrize("moved", [False, True], ids=["still", "rebased"])
def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
    """217 R1: a one-change train whose stacked commit is its pre-train commit reads `gate`
    (prefix 1 of 1) before it ever reads `close`: never touched since its build, or brought onto
    a base that moved before `--begin`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    if moved:
        _fresh_before_begin(root, tree)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o["next"] in ("gate", "close"))
    last = readings[-1]
    assert (last["next"], last["change"]) == ("gate", tree.name), [r["next"] for r in readings]
    assert (last["prefix"], last["of"]) == (1, 1), last
    stacked = last["changes"][tree.name]
    assert stacked["stacked"] == stacked["pre"], "it never moved in the train"


FORBIDDEN = "! git ls-files | grep -qx forbidden.txt"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    tmp_path, capsys, monkeypatch
) -> None:
    """217 R2: a check that reads `git ls-files` passes on the build's uncommitted tree, where the
    change's new file is untracked, and fails once `land` commits it. `train --run` ejects the
    change with cause `gate`, the base branch's tip unmoved and nothing closed; the change's
    branch stays at its landing commit, the red gate file and its ejection row amended in."""
    root = _repo(tmp_path, check=FORBIDDEN)
    tree = _ready(root, "aa", {"forbidden.txt": "the change\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), "the build's gate never sees an untracked file"
    base = _git(root, "rev-parse", "main")
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, []), out
    [ejected] = out["ejected"]
    assert (ejected["change"], ejected["cause"]) == (tree.name, "gate"), ejected
    assert f"{tree.name}/build/land-1.gate.md" in ejected["reason"], ejected
    assert "exit 1" in ejected["reason"], ejected
    assert _git(root, "rev-parse", "main") == base, "the base branch never moved"
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    assert out["undos"] == [{"change": tree.name, "undo": None}], out["undos"]
    assert _git(tree, "status", "--porcelain") == "", "its records are in its commit"
    assert _git(tree, "rev-parse", "HEAD^") == base, "still its landing commit, on its old base"
    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    rel = f".sdlc/work/{tree.name}"
    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    rows = [
        json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    ]
    assert [r["cause"] for r in rows] == ["gate"], rows


@needs_uv
def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
    """217 R3: a one-change `train --run` on a base whose check passes ends `done` with one gate,
    `ungated` null, and the change's own commit holds `build/land-1.gate.md` (PASS) and a
    `TIP GATE: PASS` line in `runs/land-train.md`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
    assert (out["gates"], out["ungated"]) == (1, None), out
    assert f"train: gate {tree.name}" in err, err
    own = _closes(root)[tree.name]
    rel = f".sdlc/work/{tree.name}"
    assert _git(root, "show", f"{own}:{rel}/build/land-1.gate.md").startswith("GATE: PASS")
    record = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
    assert any(ln.startswith("TIP GATE: PASS ") for ln in record), record


@needs_uv
def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
    """217 R6: on a base branch with no `[commands] check`, a one-change landing ends `done` with
    no gate, and `ungated` says so and why; a reading says the same while it runs."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    why = "main's .sdlc/config.toml names no [commands] check"
    assert reading["ungated"] == why, reading
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
    assert (out["gates"], out["ungated"]) == (0, why), out
    assert _gate_field(root, tree.name) == "none", "484 R11"


@pytest.mark.portable
def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:
    """303 R8: the loop's exit JSON carries `released`, every hold the closes it ran released, as
    each `land --close` gave it; none when it closed nothing."""
    released = [{"change": "003-held", "approves": "build", "starts": True, "why": []},
                {"change": "004-plain", "approves": None}]  # fmt: skip
    result = {"out": {"done": ["merge"], "released": released}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"], out
    assert ran[0][0][0] == ["land", "002-bb", "--close"], ran
    assert out["released"] == released, out
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
    assert code == 0 and out["released"] == [], out

    # Two closes, each releasing its own: the exit carries both.
    first = {"change": "005-first", "approves": None}
    ran = _answers(monkeypatch, [{"out": {"done": ["merge"], "released": [first]}},
                                 {"out": {"done": ["merge"], "released": released}}])  # fmt: skip
    readings = iter([_step("close"), _step("close", change="003-cc"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and len(ran) == 2, (out, ran)
    assert sorted(r["change"] for r in out["released"]) == [
        "003-held", "004-plain", "005-first"], out["released"]  # fmt: skip


@pytest.mark.portable
def test_the_loop_names_each_bug_its_closes_couldn_t_read(tmp_path, capsys, monkeypatch) -> None:
    """780 (2026-12-31-38): the loop's exit JSON carries `fixes_unknown`, each change whose close
    recorded a fixed bug as `unknown`, with the bug's ids and why, as `land --close` gave it,
    named once though a proposal and its finish both gave it; none when no close did."""
    unknown = {"ids": ["2026-12-31-9"], "why": "GitHub holds no entry for it"}
    result = {"out": {"done": ["merge"], "fixes_unknown": unknown}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"], out
    assert out.get("fixes_unknown") == [{"change": "002-bb", **unknown}], out
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
    assert code == 0 and out.get("fixes_unknown") == [], out

    ran = _answers(monkeypatch, [{"out": {"state": s, "fixes_unknown": unknown}}
                                 for s in ("proposed", "merged")])  # fmt: skip
    readings = iter([_step("close"), _step("wait"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and len(ran) == 2, (out, ran)
    assert out.get("fixes_unknown") == [{"change": "002-bb", **unknown}], out


@pytest.mark.portable
def test_the_land_skill_reports_each_bug_close_couldn_t_read() -> None:
    """780: the land skill's Step 4 says each of the loop's `fixes_unknown`, with its change, the
    bug's ids and why."""
    skill = (ROOT / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
    for name in ("`fixes_unknown`", "`ids`", "`why`", "`unknown`"):
        assert name in step4, name


# The git calls the plain readings of a driven train of three start, at most: under half the 743
# the same readings started before the memo (310 R2, notes.md's `## Gate time`). 329 on the base
# branch before 407, 242 with its cuts (407's notes.md, `## Reading profile (after)`), the bound
# that plus 5%.
READING_GIT_BOUND = 255


def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:
    """Each plain reading's stretch of `calls` (`git_calls()`), as `(start, end)`: `cmd_train`
    wrapped where the driver reaches it, its steps (`--eject`, `--stop`) left out."""
    spans: list[tuple[int, int]] = []
    real = factory.train.cmd_train

    def reading(root, **kwargs):
        if kwargs:
            return real(root, **kwargs)
        start = len(calls)
        try:
            return real(root)
        finally:
            spans.append((start, len(calls)))

    monkeypatch.setattr(factory.train, "cmd_train", reading)
    return spans


# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
# start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
# 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
# change that adds a git call to a landing step has room.
STEP_GIT_BOUND = 171
