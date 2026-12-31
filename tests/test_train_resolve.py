"""139, 289: a conflict met while stacking is resolved once, by one landing agent: its stages kept,
its resolution reviewed, recorded and replayed on the next stack, and a resolution outside its
files, or a rebase left half done, refused.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
import train_helpers
from factory_helpers import (
    ROOT,
    _folder,
    needs_uv,
    said_calls,
)
from train_driver import drive_train
from train_helpers import (
    INBOX,
    REVIEWED,
    _begin,
    _conflicting,
    _failed,
    _git,
    _keeping,
    _no_resolver,
    _ready,
    _red_while,
    _repo,
    _resolving,
    _run,
    _state_file,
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


# ---------------------------------------------------------- a stack conflict resolved once (289)


@needs_uv
def test_a_train_resolution_is_reviewed_before_it_closes(tmp_path, capsys) -> None:
    """R4: a stack conflict resolved in change 2 is reviewed by every reviewer at its depth after
    the tip's gate passes; `land --close` refuses it while that review is missing."""
    root, trees = _conflicting(tmp_path, light=False)
    _begin(root, capsys)
    readings = drive_train(
        factory, root, capsys, resolve=_resolving, until=lambda o: o.get("next") == "review"
    )
    last = readings[-1]
    assert last["change"] == trees[1].name and set(last["verdict"]["missing"]) == set(REVIEWED), (
        last
    )
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("resolve", trees[1].name) in steps and ("gate", trees[1].name) in steps
    assert steps.index(("gate", trees[1].name)) < steps.index(("review", trees[1].name))
    code, out = _run(capsys, factory.landing.cmd_land_close, trees[1], "002")
    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    assert _git(root, "log", "-1", "--format=%s", "main") == "init", "nothing closed"
    readings = drive_train(factory, root, capsys, resolve=_resolving)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


def _stages(tree: Path) -> dict[str, list[str]]:
    """Each conflicted path's stage-2 and stage-3 blob ids, then their modes, as `git ls-files -u`
    reads them (298 R11)."""
    found: dict[str, list[str]] = {}
    for row in _git(tree, "ls-files", "-u", "-z").split("\0"):
        if row:
            meta, path = row.split("\t", 1)
            mode, sha, stage = meta.split()
            if stage in ("2", "3"):
                entry = found.setdefault(path, ["-", "-", "-", "-"])
                entry[int(stage) - 2], entry[int(stage)] = sha, mode
    return found


RESOLUTION = ".sdlc/work/{name}/runs/land-resolution"


@needs_uv
def test_a_stack_conflict_keeps_its_stages_and_records_its_resolution(tmp_path, capsys) -> None:
    """289 R3, R4: `resolve --onto` keeps each conflicted path's stage ids in the train's state as
    it stops, before any agent; a resolver that stages its file first changes nothing kept; and
    `--continue` writes `runs/land-resolution` (the round, then each path's two stage ids and its
    resolved blob), vouched, into the stacked commit."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    second = trees[1]
    stages = _stages(second)
    assert set(stages) == {"README.md"}, stages
    kept = factory.read_train(root)["changes"][second.name]["conflict"]
    assert kept == stages, kept
    _resolving(second, ["README.md"])
    _git(second, "add", "README.md")  # the resolver stages it: the stages are gone from the index
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    rel = RESOLUTION.format(name=second.name)
    record = _git(second, "show", f"HEAD:{rel}").splitlines()
    blob = _git(second, "hash-object", "README.md")
    ours, theirs = stages["README.md"][:2]
    assert record == ["land-1", f"{ours} {theirs} {blob} README.md"], record
    assert factory.vouched(second, _folder(second), second / rel), "the ledger vouches for it"
    assert not any(rel in ln for ln in _git(second, "status", "--porcelain").splitlines())
    assert not factory.read_train(root)["changes"][second.name].get("conflict"), "cleared"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_review_ejection_drops_its_resolution(tmp_path, capsys) -> None:
    """289 R5: a change its landing review ejects has `runs/land-resolution` removed from its
    pre-train commit. A gate's ejection keeps it:
    `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` (416)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    review, arbitrate = _keeping(trees[1].name)
    last = drive_train(
        factory, root, capsys, resolve=_resolving, review=review, arbitrate=arbitrate
    )[-1]
    assert [(e["change"], e["cause"]) for e in last["ejected"]] == [(trees[1].name, "review")]
    rel = RESOLUTION.format(name=trees[1].name)
    listed = _git(trees[1], "ls-tree", "-r", "--name-only", "HEAD", f".sdlc/work/{trees[1].name}")
    assert rel not in listed.splitlines(), "a resolution a review stopped on is never replayed"
    assert _git(trees[1], "status", "--porcelain") == ""


@needs_uv
def test_a_stopped_train_keeps_its_resolution(tmp_path, capsys) -> None:
    """289 R5: `train --stop` keeps the resolution in the change's pre-train commit."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving, until=lambda o: o.get("next") == "gate")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    rel = RESOLUTION.format(name=trees[1].name)
    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1")


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_gate_ejected_resolution_is_replayed_on_the_next_stack(tmp_path, capsys) -> None:
    """289 R6, R7: a change the gate ejected lands again over the same conflict: its kept
    resolution is replayed with no resolver, the reading says `replayed`, and the round is still a
    resolved conflict, a signal until every reviewer at its depth passes it, never a stop for a
    missing resolver's report.

    289 R5: the change the gate ejects keeps `runs/land-resolution` in its pre-train commit, its
    status clean (folded in by 416)."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag), light=False)
    _begin(root, capsys)
    last = drive_train(factory, root, capsys, resolve=_resolving)[-1]
    assert [(e["change"], e["cause"]) for e in last["ejected"]] == [(trees[1].name, "gate")], last
    rel = RESOLUTION.format(name=trees[1].name)
    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1"), "kept on a gate's ejection"
    assert _git(trees[1], "status", "--porcelain") == ""
    flag.unlink()
    second = trees[1]
    _begin(root, capsys, "person", second.name)
    readings = drive_train(
        factory, root, capsys, resolve=_no_resolver, until=lambda o: o.get("next") == "review"
    )
    resolving = [r for r in readings if r["next"] == "resolve"]
    assert len(resolving) == 1 and resolving[0]["replayed"] is True, resolving
    folder = _folder(second)
    n = factory.land_round(folder)
    assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
    prompt, _, _ = factory._land_task(second, folder, "land-review", "code")
    assert "runs/land-resolution" in prompt and f"build/land-{n}.md" not in prompt, prompt
    cfg, _ = factory.load_config(second)
    found = factory.landing.land_verdict(second, folder, cfg, n)
    assert found["next"] == "review" and set(found["missing"]) == set(REVIEWED), found
    assert factory.landing.LANDING_RESOLVED in factory.landing.resolution_signals(
        second, folder, cfg
    )
    assert _git(second, "show", "HEAD:README.md") == "first's one, and second's\ntwo\nthree"
    last = drive_train(factory, root, capsys, resolve=_no_resolver)[-1]
    assert last["next"] == "done" and last["landed"] == [second.name], last
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


@needs_uv
def test_a_resolution_whose_side_changed_is_not_replayed(tmp_path, capsys) -> None:
    """289 R6: once the base's side of the conflicted file is another blob, nothing is replayed:
    the reading names today's `resolve`, for the resolver."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    (root / "README.md").write_text("first's one, again\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits its side again")
    second = trees[1]
    _begin(root, capsys, "person", second.name)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["replayed"] is False, readings[-1]
    assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"


@needs_uv
def test_conflict_stages_keep_each_sides_mode(tmp_path, capsys) -> None:
    """298 R11 (2026-12-07-17): the train keeps each conflicted path's two stage ids and each
    side's mode, as `git ls-files -u` gives them."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    kept = factory.read_train(root)["changes"][trees[1].name]["conflict"]
    assert kept == _stages(trees[1]), kept
    assert kept["README.md"][2:] == ["100644", "100644"], kept


@needs_uv
@pytest.mark.parametrize("how", ["symlink", "mode", "no-modes"])
def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
    """298 R11: a kept resolution is never replayed over a path that is a symlink in the
    worktree, or whose side's mode is a symlink's (`120000`), or whose kept entry has no modes
    (a train state from before 298): the file the symlink points to is never written."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    _git(root, "config", "rerere.enabled", "false")  # a global rerere would resolve it itself
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    second = trees[1]
    outside = tmp_path / "outside.txt"
    outside.write_text("not the change's\n", encoding="utf-8")
    real = factory.train._conflict_stages

    def stages(tree: Path) -> dict[str, list[str]]:
        kept = real(tree)
        if how == "symlink":
            (tree / "README.md").unlink()
            (tree / "README.md").symlink_to(outside)
        elif how == "mode":
            kept = {p: [*ids[:2], "120000", ids[3]] for p, ids in kept.items()}
        else:
            kept = {p: ids[:2] for p, ids in kept.items()}
        return kept

    monkeypatch.setattr(factory.train, "_conflict_stages", stages)
    _begin(root, capsys, "person", second.name)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["replayed"] is False, readings[-1]
    assert outside.read_text(encoding="utf-8") == "not the change's\n", "never written through"
    if how != "symlink":
        assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"


@pytest.mark.portable
def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    """289 R6: on a replayed resolution the loop runs `resolve --continue` alone, no agent."""
    reading = {
        "next": "resolve",
        "change": "002-b",
        "worktree": str(tmp_path),
        "files": ["README.md"],
        "replayed": True,
    }
    groups, stop = factory.train._run_plan(tmp_path, reading)
    assert stop is None and [[argv for argv, _ in g] for g in groups] == [
        [["resolve", "002-b", "--continue"]]
    ]
    groups, _ = factory.train._run_plan(tmp_path, {**reading, "replayed": False})
    assert [g[0][0][0] for g in groups] == ["agent", "resolve"]


@needs_uv
def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
    """R3 (147), 149 R1-R3, R9, R10: the conflict goes to the resolver as `train-resolve`, a fresh
    session whose prompt names every change in the train, its spec (`spec.md`, or `intent.md` at
    Tier 1) and its diff; its session id and cost land under `resolver`, the builder's records
    untouched; its step is recorded mid-rebase and goes into the rebased commit (133); a file the
    commit staged cleanly passes the fence, as the rebase left it; the counter still settles
    itself."""
    root, trees = _conflicting(tmp_path, tier2=True, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    last = readings[-1]
    assert last["change"] == trees[1].name and last["files"] == ["README.md"], last
    folder = _folder(trees[1])
    pre = {n: c["pre"] for n, c in last["changes"].items()}
    prompt, target, append = factory._land_task(trees[1], folder, "train-resolve", "resolver")
    assert target == folder / "build" / "land-1.md" and append is False
    for tree in trees:
        intent = _git(tree, "show", f"{pre[tree.name]}:.sdlc/work/{tree.name}/intent.md")
        title = next(ln[2:] for ln in intent.splitlines() if ln.startswith("# "))
        assert title in prompt, (title, prompt)
        spec = "spec.md" if tree is trees[1] else "intent.md"
        assert f"git show {pre[tree.name]}:.sdlc/work/{tree.name}/{spec}" in prompt, prompt
        assert f"git show {pre[tree.name]}`" in prompt, prompt
    assert "README.md" in prompt and "## Evidence" in prompt
    ident = trees[1].name.split("-", 1)[0]
    assert f"factory.py check {ident}`: it waits for a gate slot." in prompt, "155 R6"
    calls: list[list[str]] = []

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        _resolving(trees[1], ["README.md"])
        figures = {"usd": 0.25, "duration_ms": 900, "turns": 2}
        reply = "Kept both lines.\n\n## Evidence\n\n$ true\nexit: 0\n"
        return 0, reply, None, figures, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", fake)
    runs = folder / "runs"
    builder = runs / "builder.sessions"
    before = builder.read_bytes() if builder.is_file() else None
    costs = runs / "costs.jsonl"
    rows_before = costs.read_text(encoding="utf-8").splitlines() if costs.is_file() else []
    untouched = (trees[1] / "notes.txt").read_bytes()
    code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", None, None)
    assert code == 0 and out["role"] == "resolver" and out["model"] == "sonnet", out
    argv = calls[0]
    assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
    assert argv[argv.index("--agent") + 1] == "sdlc-factory:resolver", argv
    assert argv[argv.index("--model") + 1] == "sonnet", argv
    assert argv[argv.index("--effort") + 1] == "medium", "454 R4: the resolver's own effort"
    session = out["session"]
    assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]
    assert (builder.read_bytes() if builder.is_file() else None) == before, "builder's untouched"
    rows = costs.read_text(encoding="utf-8").splitlines()
    assert rows[: len(rows_before)] == rows_before
    added = [json.loads(r) for r in rows[len(rows_before) :]]
    assert [(r["role"], r["model"], r["session"]) for r in added] == [
        ("resolver", "sonnet", session)
    ], added
    step = folder / factory.run_records.LAND_STEP
    read_step = factory.run_records.read_land_step
    assert read_step(step.read_text(encoding="utf-8"))["step"] == "resolve", "133: mid-rebase"
    code, out = _run(capsys, factory.train.cmd_resolve, trees[1], "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    rel = f".sdlc/work/{trees[1].name}/{factory.run_records.LAND_STEP.as_posix()}"
    assert read_step(_git(trees[1], "show", f"HEAD:{rel}"))["step"] == "resolve", (
        "133: staged with the resolution"
    )
    assert (trees[1] / "notes.txt").read_bytes() == untouched, "R10: left as the rebase left it"
    assert (trees[1] / ".sdlc" / "last-id").read_text(encoding="utf-8").strip() == "002"
    dirty = _git(trees[1], "status", "--porcelain").splitlines()
    assert not any("resolver.sessions" in d for d in dirty), "the session id went into the commit"
    committed = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/runs/resolver.sessions")
    assert committed.split() == [session]
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


@needs_uv
def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
    """149 R14 (bug 2026-11-18-73): stacking conflicts in a file whose name holds non-ASCII
    characters; the conflict names it as it is, never git's quoted form, and `--continue` stages it
    by that name and continues."""
    name = "docs/café.md"
    root = _repo(tmp_path, "true")
    (root / "docs").mkdir()
    (root / name).write_text("one\ntwo\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a non-ASCII file")
    _ready(root, "first", {name: "first's one\ntwo\n"})
    second = _ready(root, "second", {name: "second's one\ntwo\n"})
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["files"] == [name], readings[-1]
    assert factory._conflicted(second) == [name]
    (second / name).write_text("first's one, and second's\ntwo\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert (code, out["state"], out["resolved"]) == (0, "resolved", [name]), out
    assert _git(second, "show", f"HEAD:{name}").startswith("first's one, and second's")


@needs_uv
def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    """149 R4: `train-resolve --role builder` is refused before any session starts or any
    `.sessions` file is written; `--role resolver` is the one it takes."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    calls: list[list[str]] = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    )
    runs = _folder(trees[1]) / "runs"
    before = sorted(p.name for p in runs.glob("*.sessions"))
    for role in ("builder", "code", "arbiter"):
        code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", role, None)
        assert code == 1 and "resolver" in out["refusals"][0], out
    assert not calls and sorted(p.name for p in runs.glob("*.sessions")) == before


@needs_uv
def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
    """171 R11 (nit 2026-11-18-84): a stack that conflicts on both README.md and `.sdlc/last-id`
    (each change numbered locally, the base holding no counter) goes to the resolver with
    README.md alone; it writes only that, and `--continue` goes through, the counter holding the
    higher number: `_settle_counter()` staged it before `_stray()` reads the status, so the fence
    never counts it."""
    root, trees = _conflicting(tmp_path)
    counter = ".sdlc/last-id"
    assert _git(root, "ls-tree", "--name-only", "main", counter) == "", "the base has none"
    assert [(t / counter).read_text(encoding="utf-8").strip() for t in trees] == ["001", "002"]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    assert readings[-1]["files"] == ["README.md"], readings[-1]
    sides = [_git(tree, "show", f"{rev}:{counter}") for rev in ("HEAD", "REBASE_HEAD")]
    assert sides == ["001", "002"], "both sides added the counter: it conflicted"
    status = {line[3:]: line[:2] for line in _git(tree, "status", "--porcelain").splitlines()}
    assert status[counter][1] == " ", ("settled and staged, never left to the resolver", status)
    _resolving(tree, ["README.md"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", f"HEAD:{counter}") == "002"
    assert (tree / counter).read_text(encoding="utf-8").strip() == "002"


@needs_uv
def test_a_resolution_outside_its_files_is_refused(tmp_path, capsys) -> None:
    """149 R8, R9: a resolution that also edits a tracked file the conflict didn't name, or
    leaves an untracked one, is refused by `--continue`, naming it, with nothing staged, no
    marker, and the rebase left under way; undone, the same resolution goes through, the file
    the replayed commit staged cleanly passing as the commit's own."""
    root, trees = _conflicting(tmp_path, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    marker = folder / "runs" / "land-resolved"

    def refused(label: str, stray: str) -> None:
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (label, out)
        why = out["refusals"][0]
        assert stray in why and "outside its conflicted files" in why, (label, why)
        assert not marker.exists(), f"{label}: no marker"
        assert factory._rebasing(tree), f"{label}: the rebase is left under way"
        assert factory._conflicted(tree) == ["README.md"], f"{label}: nothing staged"
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert any("resolve 002 --continue" in p for p in step["problems"]), (label, step)

    (tree / "LICENSE.txt").write_text("not the conflict's\n", encoding="utf-8")
    refused("untracked", "LICENSE.txt")
    (tree / "LICENSE.txt").unlink()
    with (tree / ".gitignore").open("a", encoding="utf-8") as f:
        f.write("# touched\n")
    refused("tracked", ".gitignore")
    _git(tree, "checkout", "--", ".gitignore")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", "HEAD:notes.txt") == "second's notes"


def _outside_folder(tree: Path) -> list[str]:
    """`git status --porcelain` in a change's worktree, less its own folder's lines: what a
    refused `--continue`'s own records (`runs/land-step.md`) leave aside, the index and tree a
    resolution is judged on."""
    rel = f".sdlc/work/{tree.name}/"
    return [ln for ln in _git(tree, "status", "--porcelain").splitlines() if rel not in ln]


@needs_uv
def test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on(tmp_path, capsys):
    """279 (bugs 2026-12-04-59, -60): a resolution that leaves an in-place sed's backup of a
    conflicted file is refused naming it as one, with deleting it as the way on; the train then
    reads `eject`. Deleted, `resolve --continue` finishes, the change's refusal is cleared, and
    the train's next reading goes on rather than ejecting a change whose resolution was right.
    BSD's `-E` and GNU's `.bak` run in turn in one repo, each deleted back to the status the
    resolution had before it, which the last `--continue` then finishes (416)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    resolved = _outside_folder(tree)
    for suffix in ("-E", ".bak"):
        backup = tree / f"README.md{suffix}"
        backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (suffix, out)
        why = out["refusals"][0]
        assert f"README.md{suffix}" in why and "sed backup" in why, why
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert any(f"rm -- README.md{suffix}" in p for p in step["problems"]), step
        assert _failed(root, tree.name), f"{suffix}: the refusal is the train's"
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
        backup.unlink()
        assert _outside_folder(tree) == resolved, f"{suffix}: deleted, as the resolution was"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _failed(root, tree.name) is None
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


@needs_uv
def test_a_sed_backup_refusal_quotes_each_path(tmp_path, capsys, monkeypatch) -> None:
    """298 R10 (2026-12-05-3): the `rm -- …` a sed backup's refusal suggests quotes each path
    (`shlex.join()`), so a backup named with a space is one word."""
    monkeypatch.setattr(factory.train, "SED_BACKUPS", (*factory.train.SED_BACKUPS, " old.bak"))
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    (tree / "README.md old.bak").write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "sed backup" in out["refusals"][0], out
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert any("rm -- 'README.md old.bak')" in p for p in step["problems"]), step


@needs_uv
def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    """298 R12 (2026-11-20-44): `resolve --continue` reads `git status` once, before anything is
    staged, on a refusal that reaches the sed backup check and on a resolution that goes on. The
    print a refusal leaves the train, after `--continue`'s own checks (400 R7), reads its own and
    is stood in for here."""
    calls: list[Path] = []
    real = factory.landing._status_entries

    def counted(root: Path, olds: bool = False):
        calls.append(root)
        return real(root, olds)

    monkeypatch.setattr(factory.landing, "_status_entries", counted)
    monkeypatch.setattr(factory.train, "_worktree_print", lambda tree, folder: "a print")
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    calls.clear()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "sed backup" in out["refusals"][0], out
    assert len(calls) == 1, calls
    backup.unlink()
    calls.clear()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert len(calls) == 1, calls


@needs_uv
def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    """298 R12: a `git status` that can't be read refuses `resolve --continue`, never reads as an
    empty listing: nothing is staged and the rebase is still under way."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    monkeypatch.setattr(factory.landing, "_status_entries", lambda root, olds=False: None)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["refusals"][0] == "git status failed in the change's worktree", out
    assert factory._rebasing(tree), "the rebase was never continued"
    assert "README.md" in _git(tree, "ls-files", "-u"), "nothing staged"


def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
    """A train whose second change's resolution was refused on a sed backup, the train's next
    reading `eject`: (root, its worktree, the backup)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    return root, tree, backup


@needs_uv
def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    """279 (nit 2026-12-05-4): the person's `train --eject` puts the change back, its rebase
    with it, so a `resolve --continue` after it has nothing to finish and the change stays out."""
    root, tree, backup = _refused_resolution(tmp_path, capsys)
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=tree.name)
    assert code == 0 and ejected["state"] == "ejected", ejected
    before = _train_entry(root, tree.name)
    backup.unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    assert _train_entry(root, tree.name) == before and before["ejected"], before
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert tree.name in [e["change"] for e in reading["ejected"]], reading


@needs_uv
def test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry(tmp_path, capsys) -> None:
    """279: a change the train records as ejected while its rebase is still under way, the
    refusal kept, is left as it is by a `resolve --continue` that then finishes: the refusal is
    cleared only while the change is live (`_train_cleared()`), so nothing brings it back."""
    root, tree, backup = _refused_resolution(tmp_path, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][tree.name]["ejected"] = "the person's choice"
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    before = _train_entry(root, tree.name)
    assert before["failed"], "the refusal is kept"
    backup.unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _train_entry(root, tree.name) == before
    live = factory.train.train_live(json.loads(path.read_text(encoding="utf-8")))
    assert tree.name not in live, live


def _refusing_commits(root: Path, refuse: bool) -> None:
    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that refuses every
    commit; False removes it."""
    hook = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    hook = hook / "hooks" / "commit-msg"
    if not refuse:
        hook.unlink()
        return
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text("#!/bin/sh\necho 'hook says no' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)


@needs_uv
def test_a_rerun_commit_that_lands_clears_the_trains_refusal(tmp_path, capsys) -> None:
    """279: a train change whose landing commit is refused reads `eject`; once the cause is gone,
    `land` run again makes the commit, which clears the refusal, and the train goes on."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    _refusing_commits(root, True)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    _refusing_commits(root, False)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _failed(root, tree.name) is None
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


def _moving(tmp_path: Path, deletes_second: bool) -> tuple[Path, list[Path]]:
    """Two ready changes over `old.txt`: one moves it to `new.txt` (deletes it, adds the copy),
    the other edits its first line. With `deletes_second`, the second moves it (git's `UD` when it
    stacks); else the first does (`DU`)."""
    root = _repo(tmp_path, "true")
    (root / "old.txt").write_text("one\ntwo\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "old.txt")
    edit = {"old.txt": "edited one\ntwo\n"}
    move = {"new.txt": "one\nthree\nfour\nfive\n"}  # a split, never a rename git detects
    first = _ready(
        root, "first", edit if deletes_second else move, gone=() if deletes_second else ("old.txt",)
    )
    second = _ready(
        root,
        "second",
        move if deletes_second else edit,
        gone=("old.txt",) if deletes_second else (),
    )
    return root, [first, second]


def _carrying(tree: Path, files: list[str]) -> None:
    """The resolver's answer to a modify/delete: the deletion stands and the edit goes where the
    content went."""
    assert files == ["old.txt"], files
    (tree / "old.txt").unlink()
    (tree / "new.txt").write_text("edited one\nthree\nfour\nfive\n", encoding="utf-8")


@needs_uv
@pytest.mark.parametrize("deletes_second", [True, False], ids=["UD", "DU"])
def test_a_modify_delete_conflict_reaches_the_resolver_and_lands(
    tmp_path, capsys, deletes_second
) -> None:
    """196 (bug 2026-11-20-14): a stack where one change deletes a file the other edited goes to
    the resolver, told which side deleted it, where the surviving text is, what the other side
    changed and where the content went; it keeps the deletion and carries the edit into the moved
    file, `--continue` stages both and continues, the marker names both for the review, and the
    train lands."""
    root, trees = _moving(tmp_path, deletes_second)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["files"] == ["old.txt"], readings[-1]
    tree, folder = trees[1], _folder(trees[1])
    prompt, _, _ = factory._land_task(tree, folder, "train-resolve", "resolver")
    side = "this change" if deletes_second else "the change it is stacked on"
    stage = ":2:" if deletes_second else ":3:"
    assert f"old.txt is deleted by {side}" in prompt, prompt
    assert f"git show {stage}old.txt" in prompt and "new.txt" in prompt, prompt
    assert "git diff " in prompt and " -- old.txt" in prompt, prompt
    _carrying(tree, ["old.txt"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "ls-tree", "--name-only", "HEAD", "old.txt") == "", "the deletion stands"
    assert _git(tree, "show", "HEAD:new.txt") == "edited one\nthree\nfour\nfive"
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker[1] == "old.txt, new.txt", marker
    assert _git(tree, "status", "--porcelain") == ""
    readings = drive_train(factory, root, capsys, resolve=_carrying)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]
    assert not (root / "old.txt").exists()
    assert (root / "new.txt").read_text(encoding="utf-8") == "edited one\nthree\nfour\nfive\n"


@needs_uv
@pytest.mark.parametrize("deletes_second", [True, False], ids=["UD", "DU"])
@pytest.mark.parametrize("stage_carried", [False, True], ids=["edited", "staged"])
def test_a_staged_modify_delete_resolution_lands(
    tmp_path, capsys, deletes_second, stage_carried
) -> None:
    """197 (bug 2026-11-20-23): in the order a landing runs it, the resolver carries the edit into
    the moved file, then the deletion is staged (`git rm`, as 194's resolver did), then
    `--continue`: no unmerged entry is left, and still the moved file passes the fence, the marker
    names both, and the train lands. Staged by the resolver too, the carried file is still named
    for the review. Every case leaves a clean status; one (`UD`, `staged`) is driven to `done`,
    as `test_a_modify_delete_conflict_reaches_the_resolver_and_lands` drives the edited ones
    (416)."""
    root, trees = _moving(tmp_path, deletes_second)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _carrying(tree, ["old.txt"])
    _git(tree, "rm", "-q", "--cached", "old.txt")
    if stage_carried:
        _git(tree, "add", "new.txt")
    assert factory._conflicted(tree) == [], "the staging left no unmerged entry"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert out["carried"] == ["new.txt"], out
    assert _git(tree, "ls-tree", "--name-only", "HEAD", "old.txt") == "", "the deletion stands"
    assert _git(tree, "show", "HEAD:new.txt") == "edited one\nthree\nfour\nfive"
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker[1] == "old.txt, new.txt", marker
    assert _git(tree, "status", "--porcelain") == ""
    if deletes_second and stage_carried:
        readings = drive_train(factory, root, capsys, resolve=_carrying)
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


SPLIT_OLD = "keep one\nkeep two\n{\nmoved alpha\nmoved beta\nmoved gamma\n}\n"
SPLIT_NEW = "{\nmoved alpha\nmoved beta\nmoved gamma\n}\n"


def _splitting(tmp_path: Path, splits_second: bool) -> tuple[Path, list[Path]]:
    """Two ready changes over `old.txt`: one splits it, moving its block into `new.txt` and, in
    the same commit, adding `braces.txt` (lone brackets alone) and changing `README.md`; the other
    edits a line of the block where `old.txt` still holds it. With `splits_second` the second
    splits it, else the first; either way only `old.txt` conflicts."""
    root = _repo(tmp_path, "true")
    (root / "old.txt").write_text(SPLIT_OLD, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "old.txt")
    split = {"old.txt": "keep one\nkeep two\n", "new.txt": SPLIT_NEW, "braces.txt": "{\n}\n",
             "README.md": "split\n"}  # fmt: skip
    edit = {"old.txt": SPLIT_OLD.replace("moved beta", "moved beta, edited")}
    first = _ready(root, "first", edit if splits_second else split)
    second = _ready(root, "second", split if splits_second else edit)
    return root, [first, second]


def _carrying_split(tree: Path, files: list[str]) -> None:
    """The resolver's answer to a split: the split stands and the edit goes to the moved lines."""
    assert files == ["old.txt"], files
    (tree / "old.txt").write_text("keep one\nkeep two\n", encoding="utf-8", newline="\n")
    edited = SPLIT_NEW.replace("moved beta", "moved beta, edited")
    (tree / "new.txt").write_text(edited, encoding="utf-8", newline="\n")


@needs_uv
@pytest.mark.parametrize("splits_second", [True, False], ids=["this-splits", "below-splits"])
def test_a_split_files_conflict_carries_the_edit_to_where_its_lines_went(
    tmp_path, capsys, splits_second
) -> None:
    """761 (2026-12-31-17): a stack where one change moved lines out of a file the other edited,
    whichever made the split, conflicts in the old file alone; the resolver is told where the
    lines went, carries the edit there, and `--continue` stages it, names it as carried and goes
    on. A file the splitting commit changed but moved no lines to, and one it added holding lone
    brackets alone, are no evidence: an edit to either is still refused."""
    root, trees = _splitting(tmp_path, splits_second)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["files"] == ["old.txt"], readings[-1]
    tree, folder = trees[1], _folder(trees[1])
    assert [(s["path"], s["moved"]) for s in factory.split_sides(tree)] == [
        ("old.txt", ["new.txt"])
    ]
    prompt, _, _ = factory._land_task(tree, folder, "train-resolve", "resolver")
    assert "Lines moved out of old.txt by a commit on one side went to new.txt" in prompt, prompt
    assert "braces.txt" not in prompt, prompt
    _carrying_split(tree, ["old.txt"])
    for other in ("README.md", "braces.txt"):
        kept = (tree / other).read_text(encoding="utf-8") if (tree / other).exists() else None
        (tree / other).write_text("not the split's\n", encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (1, "refused"), out
        assert other in out["refusals"][0] and "new.txt" not in out["refusals"][0], out
        if kept is None:
            (tree / other).unlink()
        else:
            (tree / other).write_text(kept, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"], out["carried"]) == (0, "resolved", ["new.txt"]), out
    assert _git(tree, "show", "HEAD:new.txt") == SPLIT_NEW.replace(
        "moved beta", "moved beta, edited"
    ).rstrip("\n")
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker[1] == "old.txt, new.txt", marker
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_a_path_staged_as_kept_is_no_deletion(tmp_path, capsys) -> None:
    """Nit 2026-11-20-29: a modify/delete whose path the resolution staged as kept (`git add`, so
    it is back in the index) is no deletion: `deleted_sides()` reads it from neither the index's
    unmerged stages nor the commits, though one side deleted it and the other changed it."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    assert [d["path"] for d in factory.deleted_sides(tree)] == ["old.txt"]
    _git(tree, "add", "old.txt")
    assert factory._conflicted(tree) == [], "staged: no unmerged entry left"
    assert factory.deleted_sides(tree) == []


@needs_uv
def test_a_moved_file_the_resolution_deleted_is_not_carried(tmp_path, capsys) -> None:
    """Nit 2026-11-20-30: `_neither_side()` is True for a path git can't hash, but a moved file
    the resolution deleted never reaches it: `deleted_sides()` names only moved files still in the
    tree, so the deletion is refused as an edit outside the conflicted files, never carried."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    (tree / "old.txt").unlink()
    (tree / "new.txt").unlink()
    assert factory.train._neither_side(tree, "new.txt"), "git can't hash it"
    assert [d["moved"] for d in factory.deleted_sides(tree)] == [[]]
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (1, "refused"), out
    why = out["refusals"][0]
    assert "new.txt" in why and "outside its conflicted files" in why, why
    assert not (folder / "runs" / "land-resolved").exists(), "no marker"
    assert factory._rebasing(tree), "the rebase is left under way"


@needs_uv
@pytest.mark.parametrize("staged", [False, True], ids=["deleted", "git-rm"])
def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    """197 (nit 2026-11-20-20): a conflicted file both sides changed (`UU`) that the resolution
    deletes, by hand or staged with `git rm`, is refused by `--continue`, naming it, with the
    rebase left under way: only one side of a modify/delete may go."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    if staged:
        _git(tree, "rm", "-q", "-f", "README.md")
    else:
        (tree / "README.md").unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (1, "refused"), out
    why = out["refusals"][0]
    assert "README.md" in why and "modify/delete" in why, why
    assert not (folder / "runs" / "land-resolved").exists(), "no marker"
    assert factory._rebasing(tree), "the rebase is left under way"


@needs_uv
def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    """196: the files the deleting commit added or changed are the only ones beyond the conflict a
    modify/delete resolution may edit: another tracked file is still refused."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _carrying(tree, ["old.txt"])
    (tree / "README.md").write_text("not the conflict's\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "README.md" in out["refusals"][0], out
    assert "new.txt" not in out["refusals"][0], out


@needs_uv
def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    """198 R1-R5 (bug 2026-11-20-27): a resolution that stages a path outside the replayed
    commit's own (an edit to a file it didn't touch, a new file, a `git rm` of a file only `HEAD`
    holds, a `git mv` of a file it didn't touch onto one it added) is refused by `--continue`,
    naming the path, with no marker and the rebase left under way; undone, the same resolution
    goes through, the file the replayed commit staged cleanly passing as its own. The four cases
    run in turn in one repo, each undone back to the status the resolution had before it, which
    the last `--continue` then finishes (416)."""
    root, trees = _conflicting(tmp_path, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    head_only = f".sdlc/work/{trees[0].name}/intent.md"
    assert _git(tree, "ls-tree", "--name-only", "REBASE_HEAD", head_only) == ""
    resolved = _outside_folder(tree)
    for how in ("edit", "add", "rm", "mv"):
        if how == "edit":
            stray = ".gitignore"
            with (tree / stray).open("a", encoding="utf-8") as f:
                f.write("# touched\n")
            _git(tree, "add", stray)
        elif how == "add":
            stray = "LICENSE.txt"
            (tree / stray).write_text("not the conflict's\n", encoding="utf-8")
            _git(tree, "add", stray)
        elif how == "rm":
            stray = head_only
            _git(tree, "rm", "-q", stray)
        else:
            # 235 R8: not the `edit` case's file, so this case alone pins that a rename's old path
            # is named when only its new path is the replayed commit's own.
            stray = INBOX
            _git(tree, "mv", "-f", stray, "notes.txt")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (how, out)
        why = out["refusals"][0]
        assert stray in why and "outside its conflicted files" in why, (how, why)
        if how == "mv":
            assert "notes.txt" not in why, why
        assert not (folder / "runs" / "land-resolved").exists(), f"{how}: no marker"
        assert factory._rebasing(tree), f"{how}: the rebase is left under way"
        assert factory._conflicted(tree) == ["README.md"], f"{how}: nothing staged"
        if how == "add":
            _git(tree, "rm", "-q", "--cached", stray)
            (tree / stray).unlink()
        else:
            _git(tree, "checkout", "HEAD", "--", stray)
        if how == "mv":
            _git(tree, "checkout", "REBASE_HEAD", "--", "notes.txt")
        assert _outside_folder(tree) == resolved, f"{how}: undone, as the resolution was"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", "HEAD:notes.txt") == "second's notes"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    """198 R8: `REBASE_HEAD` outlives its rebase; a `--continue` after the rebase finished refuses
    before it reads or stages anything, saying no rebase is under way."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert not factory._rebasing(tree) and _git(tree, "rev-parse", "-q", "--verify", "REBASE_HEAD")
    marker = folder / "runs" / "land-resolved"
    before = marker.read_bytes()
    with (tree / ".gitignore").open("a", encoding="utf-8") as f:
        f.write("# touched\n")
    _git(tree, "add", ".gitignore")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "no rebase under way" in out["refusals"][0], out
    assert _git(tree, "diff", "--cached", "--name-only") == ".gitignore", "nothing else staged"
    assert marker.read_bytes() == before and _git(tree, "rev-parse", "HEAD") == head


@needs_uv
def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    """198 R9 (nit 2026-11-20-28): a `--continue` with two staged deletions (the resolver's `git
    rm` of a modify/delete's file, and one the replayed commit made cleanly) reads `REBASE_HEAD`'s
    paths with one `diff-tree`, never a `cat-file` per deletion, and continues."""
    root = _repo(tmp_path, "true")
    (root / "old.txt").write_text("one\ntwo\n", encoding="utf-8")
    (root / "spare.txt").write_text("spare\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "old.txt and spare.txt")
    _ready(root, "first", {"old.txt": "edited one\ntwo\n"})
    second = _ready(
        root, "second", {"new.txt": "one\nthree\nfour\nfive\n"}, gone=("old.txt", "spare.txt")
    )
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    _carrying(second, ["old.txt"])
    _git(second, "rm", "-q", "--cached", "old.txt")
    staged = _git(second, "diff", "--cached", "--name-only", "--diff-filter=D").splitlines()
    assert sorted(staged) == ["old.txt", "spare.txt"], staged
    calls: list[list[str]] = []
    real = subprocess.run

    def recording(argv, *args, **kwargs):
        calls.append([str(a) for a in argv])
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", recording)
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    monkeypatch.undo()
    assert (code, out["state"]) == (0, "resolved"), out
    git = [c for c in calls if c and c[0] == "git"]
    assert not [c for c in git if "cat-file" in c], "no cat-file per deletion"
    reads = [c for c in git if "diff-tree" in c and "REBASE_HEAD" in c]
    assert len(reads) == 1, reads
