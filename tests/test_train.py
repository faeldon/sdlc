"""139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
before; the changes are closed in order, each by `sdlc.py close`'s fast-forward, so the base
branch's first-parent line reads as a one-at-a-time landing. Here: the train's repo, its question,
stacking and closing, the person's impact, the base moving under it, waiting its turn, the one
driver, ejections and their records, kept changes, the host's deploy, the notes of a landing
nobody saw, and how often its readings and steps ask git. The gate, the loop, the marshal, patch
rounds and conflicts each have a file of their own beside this one.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import inspect
import json
import os
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import in_process
import pytest
import train_helpers
from factory_helpers import (
    ROOT,
    _folder,
    git_calls,
    needs_uv,
)
from train_driver import asked_about, drive_train, fake_claude
from train_helpers import (
    INBOX,
    LIGHT_PATH,
    REGISTER,
    SCRIPT,
    _begin,
    _closes,
    _commit,
    _config,
    _conflicting,
    _file_an_idea,
    _first_parent,
    _gate_attempts,
    _git,
    _loop,
    _move,
    _plain_repo,
    _ready,
    _repo,
    _resolving,
    _run,
    _shipped,
    _state_file,
    _step,
    _stubbed_loop,
    _three,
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


# ---------------------------------------------------------------- the train's repo


def test_a_config_written_whole_keeps_the_light_listing(tmp_path) -> None:
    """668: a test that writes the base branch's config whole through `_config()` keeps the light
    listing ahead of its own `[commands]`, so the base still reviews at the light depth, and a key
    appended after it still lands under `[commands]`; with `light=False` it is the body alone."""
    body = '[commands]\ncheck = "true"\n'
    root = _repo(tmp_path)
    _commit(root, {".sdlc/config.toml": _config(body) + 'build = "true"\n'}, "the gates")
    read, warnings, parsed = sdlc.load_config(root)
    assert parsed and not warnings, warnings
    assert read["review"]["sensitive"] == [LIGHT_PATH], read["review"]
    assert read["commands"]["check"] == "true" and read["commands"]["build"] == "true", read
    assert _config(body, light=False) == body


# ---------------------------------------------------------------- land stops at its commit (R2)


@needs_uv
def test_land_commits_and_leaves_the_rebase_to_the_train(tmp_path, capsys) -> None:
    """R2: `land --by` ships and commits, then stops with `committed`: the branch's parent is
    still its old base though the base branch moved, and a rerun says the same."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    base = _git(root, "rev-parse", "main")
    _move(root, 1)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["round"]) == (0, "committed", None), out
    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    assert _git(tree, "rev-parse", "HEAD^") == base, "not rebased: the train stacks it"
    assert _git(tree, "status", "--porcelain") == ""
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD") == head, "a rerun commits nothing again"


# ---------------------------------------------------------------- the question (R16)


def _entry(name: str, **parts) -> dict:
    base = {"change": name, "checks": [], "cases": {}, "undone": [], "assumed": [], "recover": []}
    return {**base, **parts}


@pytest.mark.portable
def test_the_question_says_the_batch_is_stacked_and_gated_once() -> None:
    """R16: the one question says what a train does: stacked in this order, gated once at the
    tip, a red tip bisected and the change at fault patched in place (581 R16), conflicts
    resolved by one landing agent and reviewed again, up to date as often as the base moves,
    closed in order."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)
    assert plain == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, "
        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as main moves while "
        "landing, up to 4 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    assert "its builder" not in plain, "one landing agent, never each change's own builder"
    one = factory.landing.land_question(
        [_entry("001-a", checks=[{"name": "x", "command": "true"}])], "t"
    )
    assert one.startswith(
        "Land 1 change in this order, 001-a, each shipped with its approver's "
        "impact as shown, or the one you give, its acceptance checks run "
        "as shown, and again as stacked, "
        "committed, stacked in this "
        "order on t, gated once at the tip"
    )


# ---------------------------------------------------------------- driving a train as the skill does


# ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)


@needs_uv
def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys, monkeypatch) -> None:
    """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
    rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits.

    310 R1: at the train's first `close`, one more reading asks git each question the memo keeps
    once a checkout: no branch tip, `--git-path`, config at the base or intent at a commit read
    twice.

    R11: then stopped, every change not landed goes back to its pre-train commit: its parent is
    its old base again, its tree outside its own folder is its pre-train commit's, a `stop`
    record is in its commit, and no branch holds another change's commit.

    180 R4, 174 R4: the stopped train leaves one `stop` row in each committed change's commit,
    each naming the train by its `began`, 174's three keys first (its time, and the landing round
    the change had reached, which its commit still holds: nit 2026-11-19-38) and `train` last; a
    change the train never moved records nothing. One walk to the first close serves all four
    (416)."""
    root, trees = _three(tmp_path)
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1].get("change") == trees[0].name, readings
    heads = [_git(t, "rev-parse", "HEAD") for t in trees]
    base = _git(root, "rev-parse", "main")
    assert _git(trees[0], "rev-parse", "HEAD^") == base
    for k in (1, 2):
        assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
        own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
        assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
        dirty = _git(trees[k], "status", "--porcelain").splitlines()
        assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
            "only the folder's records are uncommitted, for the close to amend in; nothing stashed"
        )
    stacked = readings[-1]["changes"]
    assert [stacked[t.name]["stacked"] for t in trees] == heads
    assert all(stacked[t.name]["pre"] != stacked[t.name]["stacked"] for t in trees[1:])
    assert stacked[trees[0].name]["pre"] == heads[0], "the first change didn't move"
    assert "merge" not in " ".join(_git(root, "reflog", "--format=%gs").splitlines()[:5])

    # 310 R1: one more reading asks git each question once.
    calls = git_calls(monkeypatch)
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (code, out["next"]) == (0, "close"), out
    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    assert any(c[2] == "rev-parse" for c in kept) and any(c[2] == "show" for c in kept), calls
    twice = sorted({c for c in kept if kept.count(c) > 1})
    assert not twice, f"asked git twice in one reading: {twice}"

    # R11, 180 R4: the train stopped at its first close.
    pre = {n: c["pre"] for n, c in readings[-1]["changes"].items()}
    moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
    assert len(moved) >= 2, readings[-1]
    began = factory.read_train(root)["began"]
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
    assert [p["change"] for p in out["put_back"]] == [t.name for t in trees]
    undone = {p["change"]: p["undo"] for p in out["put_back"]}
    assert undone[trees[0].name] is None, "the first change never moved: nothing to undo"
    assert not _state_file(root).exists()
    for tree in trees:
        head = _git(tree, "rev-parse", "HEAD")
        assert _git(tree, "rev-parse", "HEAD^") == base, tree.name
        assert _git(tree, "status", "--porcelain") == "", tree.name
        assert subprocess.run(
            ["git", "-C", str(tree), "diff", "--quiet", pre[tree.name], head, "--", ".",
             ":(exclude).sdlc/work"], capture_output=True,
        ).returncode == 0, f"{tree.name}: outside its folder, its pre-train tree"  # fmt: skip
        assert _git(tree, "rev-list", "--count", f"main..{tree.name}") == "1"
        if tree is not trees[0]:
            step = factory.run_records.read_land_step(
                _git(
                    tree,
                    "show",
                    f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}",
                )
            )
            assert step["step"] == "stop" and step["problems"], step
        found = subprocess.run(
            ["git", "-C", str(tree), "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl"],
            capture_output=True,
            encoding="utf-8",
        ).stdout
        if tree.name not in moved:
            assert not found, "a change the train never moved has nothing to record"
            continue
        rows = [json.loads(x) for x in found.splitlines()]
        assert [(r["cause"], r["train"]) for r in rows] == [("stop", began)], rows
        assert list(rows[0]) == ["at", "land", "cause", "train"], rows
        assert rows[0]["land"] == factory.land_round(_folder(tree)), (tree.name, rows)
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", rows[0]["at"]), rows
    for tree in trees[1:]:
        assert undone[tree.name].startswith("git reset --keep "), undone


NOTES = "- SHOWN: the copy — it reads flat\n- SHOWN: a test may flake — it leans on a clock\n"


def _noted(tree: Path, notes: str = NOTES) -> None:
    """The approver's `notes` appended to change `tree`'s decision (831 R1)."""
    decision = _folder(tree) / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + notes, encoding="utf-8")


def _committed_notes(root: Path, name: str) -> dict:
    """The approver's notes change `name`'s landing commit carries, as `{shown, unchecked}`."""
    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    heads = {"Approver's notes:": "shown", "Approver's notes on what went unchecked:": "unchecked"}
    found = {"shown": [], "unchecked": []}
    for paragraph in body.split("\n\n"):
        head, *items = paragraph.splitlines() or [""]
        if head in heads:
            found[heads[head]] = [i.removeprefix("- ") for i in items]
    return found


@needs_uv
@pytest.mark.parametrize("by", ["auto", "person"])
def test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw(
    tmp_path, capsys, monkeypatch, by
) -> None:
    """831 R8: the loop's exit JSON's `notes` holds one item for each landed change no person's
    yes covered, `{change, shown, unchecked}` exactly as its landing commit carries them, and none
    for a change with no notes; a person's train gives `[]`."""
    root, trees = _three(tmp_path, check="true", n=2)
    _noted(trees[0])
    _begin(root, capsys, by)
    fake_claude(tmp_path, monkeypatch)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    names = [t.name for t in trees]
    assert out["landed"] == names, out
    committed = _committed_notes(root, names[0])
    assert committed["shown"] == ["the copy — it reads flat",
                                  "a test may flake — it leans on a clock"], committed  # fmt: skip
    want = [{"change": names[0], **committed}] if by == "auto" else []
    assert out["notes"] == want, out["notes"]


@needs_uv
def test_the_loops_end_reports_the_notes_of_a_commit_made_before_it(
    tmp_path, capsys, monkeypatch
) -> None:
    """831 R8: a change whose landing commit stood before the train began (a put-back's, kept
    when its train stopped) is never committed again, and its notes are still reported, read from
    that commit's message: never from a `decision.md` that changed since."""
    root, trees = _three(tmp_path, check="true", n=1)
    _noted(trees[0])
    code, out = _run(capsys, factory.landing.cmd_land, trees[0], "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    _noted(trees[0], "- SHOWN: a later note — the commit never carried it\n")
    _begin(root, capsys)
    fake_claude(tmp_path, monkeypatch)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    name = trees[0].name
    assert f"train: commit {name}" not in err, "its commit stood: the train made none"
    committed = _committed_notes(root, name)
    assert "a later note — the commit never carried it" not in committed["shown"], committed
    assert out["notes"] == [{"change": name, **committed}], out["notes"]


@needs_uv
def test_a_rerun_resumes_the_train_and_a_second_refuses(tmp_path, capsys) -> None:
    """R19: the train's state lives in the git common dir, never in a tree; a second `--begin`
    refuses while one is under way, and a later reading carries on where it was.

    R9: landed, on a base with no `[commands] check`, the base branch's first-parent line reads
    A, Close A, B, Close B, C, Close C, and `closed_changes()` reads three records in that order,
    each `sha` its `Close`'s parent, each intent shipped with its metrics from its `Close`
    commit (folded in by 416)."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    begun = _begin(root, capsys)
    assert begun["order"] == names
    assert _state_file(root).is_file() and ".git" in _state_file(root).parts, "the common dir"
    assert _git(root, "status", "--porcelain") == "", "the main checkout is untouched"
    drive_train(factory, root, capsys, until=lambda o: o["next"] == "stack")
    code, again = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
    assert code == 1 and "under way" in again["refusals"][0], again
    # A new session: the reading resumes from the state alone.
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 3
    # R9: three closes, in order.
    subjects = _first_parent(root)
    closes = [s for s in subjects if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], subjects
    for name in reversed(names):
        at = subjects.index(f"Close {name}")
        parent = _git(root, "rev-parse", f"main~{at + 1}")
        shown = _git(root, "show", f"{parent}:.sdlc/work/{name}/intent.md")
        assert "stage: shipped" in shown, name
        assert "Sdlc-Landed: by=auto" in _git(root, "log", "-1", "--format=%B", parent)
    records = sdlc.closed_changes(root, None, "main")
    assert [r["name"] for r in records] == names
    for r in records:
        assert r["sha"] == _git(root, "rev-parse", "--short", f"{r['close_sha']}^"), r
        assert r["metrics"] and "coverage" in r["metrics"], r["metrics"]
    assert not any(t.exists() for t in trees), "every worktree removed by close"
    assert not _state_file(root).exists(), "the train is over"
    assert _run(capsys, factory.train.cmd_train, root)[1]["under_way"] is False


# ---------------------------------------------------------------- the person's impact (275 R3)


@pytest.mark.portable
def test_factory_impacts_match_sdlcs() -> None:
    """275 R3: `factory.py` never imports `sdlc.py`, so its `IMPACTS` is a copy, pinned here."""
    assert factory.IMPACTS == sdlc.IMPACTS


@needs_uv
def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    """275 R3: `--impact <NNN>=<part>` is stored on that change's train entry; one equal to the
    approver's is no change, and nothing is stored for it."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    asked_about(factory, root, names)
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=names,
        by="person",
        impacts=["001=breaking", "2=minor"],
    )
    assert (code, out["state"]) == (0, "begun"), out
    changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    assert changes[names[0]]["impact"] == "breaking"
    assert "impact" not in changes[names[1]], "the approver's minor: no change"
    assert "impact" not in changes[names[2]]


@needs_uv
@pytest.mark.parametrize("by", ["auto", "autopilot"])
def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    """275 R3: only the person's yes carries a changed impact; any other `--by` is refused, and
    no state is written."""
    root, trees = _three(tmp_path)
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    code, out = _run(
        capsys, factory.train.cmd_train, root, begin=[trees[0].name], by=by, impacts=["001=patch"]
    )
    assert code == 1 and "--by person" in out["refusals"][0], out
    assert not _state_file(root).exists()


@needs_uv
@pytest.mark.parametrize(
    "impacts, said",
    [
        (["003=minor"], "isn't in the batch"),
        (["001=major"], "isn't one of breaking, minor, patch, none"),
        (["001=huge"], "isn't one of breaking, minor, patch, none"),
        (["001"], "isn't one of breaking, minor, patch, none"),
        (["001=breaking", "1=patch"], "two impacts"),
    ],
)
def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
    tmp_path, capsys, impacts, said
) -> None:
    """275 R3: a change not in the batch, a value not among the four, or one change named with two
    values: refused before any state is written."""
    root, trees = _three(tmp_path)
    asked_about(factory, root, [t.name for t in trees[:2]])
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=[t.name for t in trees[:2]],
        by="person",
        impacts=impacts,
    )
    assert code == 1 and said in out["refusals"][0], out
    assert not _state_file(root).exists()
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=[trees[0].name],
        by="person",
        impacts=["001=breaking", "001=breaking"],
    )
    assert code == 0, "the same value twice is one value"


# ---------------------------------------------------------------- what made it ask (817)

ASKED_AT = "2027-01-01T10:00:00Z"


def _shown_record(root: Path, text: str | None) -> None:
    """The landing's record of what it last showed (`LAND_SHOWN`), as `text`, or none."""
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    path = Path(common) / factory.landing.LAND_SHOWN
    if text is None:
        path.unlink(missing_ok=True)
    else:
        path.write_text(text, encoding="utf-8")


def _shown_of(name: str, **entry) -> str:
    """A record whose last question asked `name` alone, its entry `entry` over the plain one."""
    mine = {"asked": ASKED_AT, "lines": [name], **entry}
    return json.dumps({"asked": ASKED_AT, "batch": [name], "changes": {name: mine}})


@needs_uv
@pytest.mark.parametrize(
    "record, signals, why",
    [
        ("kinds", ["finding", "checks"], None),
        ("nothing", [], None),
        ("bare", None, "SIGNALS_NO_RECORD"),
        ("smell", None, "SIGNALS_UNKNOWN_KIND"),
    ],
)
def test_begin_by_person_records_the_kinds_its_question_showed(
    tmp_path, capsys, record, signals, why
) -> None:
    """817 R2: `--begin --by person` sets each member's `signals` from its `LAND_SHOWN` entry's
    `kinds`, and `signals: null` with one fixed why where its entry has no `kinds` or names a
    word outside `SIGNAL_KINDS`: never a refusal. A record that is missing, won't read or doesn't
    cover the change is `test_begin_by_person_refuses_a_change_its_question_didnt_cover`'s (835)."""
    root, trees = _three(tmp_path, n=1)
    name = trees[0].name
    texts = {
        "kinds": _shown_of(name, kinds=["finding", "checks"]),
        "nothing": _shown_of(name, kinds=[]),
        "bare": _shown_of(name),
        "smell": _shown_of(name, kinds=["finding", "smell"]),
    }
    _shown_record(root, texts.get(record, record))
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[name], by="person")
    assert (code, out["state"]) == (0, "begun"), out
    mine = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]
    assert mine["signals"] == signals, mine
    assert mine["signals_unread"] == (getattr(factory.landing, why) if why else None), mine


def _batch_of(*names: str) -> str:
    """A record whose last question asked `names` together, each with a plain entry."""
    changes = {n: {"asked": ASKED_AT, "lines": [n]} for n in names}
    return json.dumps({"asked": ASKED_AT, "batch": list(names), "changes": changes})


@needs_uv
@pytest.mark.parametrize(
    "record, named",
    [
        ("second", ["001"]),
        (None, ["001", "002"]),
        ("{not json", ["001", "002"]),
        ("shapeless", ["001", "002"]),
    ],
)
def test_begin_by_person_refuses_a_change_its_question_didnt_cover(
    tmp_path, capsys, monkeypatch, record, named
) -> None:
    """835: `--begin --by person` refuses when a change named isn't in the last landing
    question's `batch`, naming each such change and `/sdlc-factory:land`, or when no record of a
    question reads: before the base is pulled, and with no state written."""
    root, trees = _three(tmp_path, n=2)
    texts = {"second": _batch_of(trees[1].name), "shapeless": json.dumps({"batch": "all"})}
    _shown_record(root, texts.get(record, record))
    pulled: list[Path] = []
    monkeypatch.setattr(factory.train, "_begin_pull", lambda main: pulled.append(main) or {})
    monkeypatch.setattr(factory.landing, "through_pr", lambda main: True)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 1, out
    [why] = out["refusals"]
    assert "/sdlc-factory:land" in why, why
    assert [n for n in ("001", "002") if n in why] == named, why
    assert not _state_file(root).exists() and not pulled


@needs_uv
def test_begin_by_person_takes_part_of_its_questions_batch(tmp_path, capsys) -> None:
    """835: a person's train may begin with part of the batch its question asked about (`leave
    one out`), and `--by auto` begins with no record of a question at all."""
    root, trees = _three(tmp_path, n=2)
    _shown_record(root, _batch_of(trees[0].name, trees[1].name))
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["002"], by="person")
    assert (code, out.get("state"), out.get("order")) == (0, "begun", [trees[1].name]), out
    factory.train.write_train(root, None)
    _shown_record(root, None)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
    assert (code, out["state"]) == (0, "begun"), out


# ---------------------------------------------------------------- one yes, one landing (843)

USED_WORDS = "the answer to the last landing question was already used"


def _record_bytes(root: Path) -> bytes | None:
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    path = Path(common) / factory.landing.LAND_SHOWN
    return path.read_bytes() if path.exists() else None


def _record_json(root: Path) -> dict | None:
    text = _record_bytes(root)
    return json.loads(text) if text is not None else None


def _unpulled(monkeypatch) -> list[Path]:
    """Begin's pull, stood in for so a test sees whether it ran, the base landing through pull
    requests as `test_begin_by_person_refuses_a_change_its_question_didnt_cover`'s does."""
    pulled: list[Path] = []
    monkeypatch.setattr(factory.train, "_begin_pull", lambda main: pulled.append(main) or {})
    monkeypatch.setattr(factory.landing, "through_pr", lambda main: True)
    return pulled


@needs_uv
@pytest.mark.parametrize("second", ["landed", "put back", "left out"])
def test_a_persons_answer_begins_one_train(tmp_path, capsys, monkeypatch, second) -> None:
    """843 R1: a person's begin marks its question's record `train_began` with the train's
    `began`; a later `--begin --by person` on any change that record's batch names (the one that
    landed, the one put back, one the first begin left out) is refused, saying the answer was
    used, naming the train and `/sdlc-factory:land`, with no pull and no state written."""
    root, trees = _three(tmp_path, check="true")
    names = [t.name for t in trees]
    _shown_record(root, _batch_of(*names))
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names[:2], by="person")
    assert (code, out["state"]) == (0, "begun"), out
    began = factory.read_train(root)["began"]
    assert _record_json(root)["train_began"] == began
    if second == "landed":
        drive_train(factory, root, capsys)
        assert not _state_file(root).exists() and f"Close {names[0]}" in _first_parent(root)
    else:
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
    ident = {"landed": names[0], "put back": names[1], "left out": names[2]}[second]
    record = _record_bytes(root)
    pulled = _unpulled(monkeypatch)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[ident], by="person")
    assert code == 1, out
    [why] = out["refusals"]
    assert USED_WORDS in why and began in why and "/sdlc-factory:land" in why, why
    assert ident in why, why
    assert not _state_file(root).exists() and not pulled
    assert _record_bytes(root) == record


@needs_uv
def test_a_used_record_covers_no_change(tmp_path, capsys, monkeypatch) -> None:
    """843 R3: a used record refuses every change given in its used words, the one its batch
    named and the one it didn't alike, never in 835's "didn't ask" words."""
    root, trees = _three(tmp_path, n=2)
    record = json.loads(_batch_of(trees[0].name))
    _shown_record(root, json.dumps({**record, "train_began": "2027-01-02T09:00:00Z"}))
    pulled = _unpulled(monkeypatch)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 1, out
    [why] = out["refusals"]
    assert USED_WORDS in why and "didn't ask" not in why, why
    assert "001" in why and "002" in why, why
    assert not _state_file(root).exists() and not pulled


@needs_uv
@pytest.mark.parametrize(
    "mark, used",
    [
        ("absent", False),
        (None, False),
        ("2027-01-02T09:00:00Z", True),
        ("", True),
        (True, True),
        (False, True),
        (0, True),
        (3, True),
        ([], True),
        ({"began": "x"}, True),
    ],
)
def test_any_mark_reads_as_used(tmp_path, capsys, mark, used) -> None:
    """843 R8: a record with no `train_began`, or `null`, reads as unused and begins; any other
    value (text, a boolean, a number, a list, an object) reads as used, a damaged mark failing
    closed."""
    root, trees = _three(tmp_path, n=1)
    record = json.loads(_batch_of(trees[0].name))
    if mark != "absent":
        record["train_began"] = mark
    _shown_record(root, json.dumps(record))
    assert factory.train.shown_used(factory.landing.read_shown(root)[0]) is used
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="person")
    if used:
        assert code == 1 and USED_WORDS in out["refusals"][0], out
        assert not _state_file(root).exists()
    else:
        assert (code, out["state"]) == (0, "begun"), out


@needs_uv
@pytest.mark.parametrize(
    "case",
    [
        "under way", "not ready", "impact", "pr-check", "direct unoffered",
        "cases unseen", "checks unshown", "bring-up", "undo fails",
    ],
)  # fmt: skip
def test_a_begin_refused_before_its_train_leaves_the_answer(tmp_path, capsys, case) -> None:
    """843 R4: each refusal before the mark (a train under way, a change not ready, a bad
    `--impact`, pr-check's refusal, `--way direct` no longer offered) and a begin whose every
    change is left out (cases unseen, checks unshown, a bring-up refused) leaves the record with
    no `train_began`, and a second begin on it begins. R6: where undoing the mark fails, the
    refusal says the answer now reads as used and the person must ask again."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    record = json.loads(_batch_of(*names[:2], "009-gone"))
    if case == "direct unoffered":
        record["direct"] = True
    _shown_record(root, json.dumps(record))
    begin = {"begin": names[:2], "by": "person"}
    # The stand-ins for this begin alone, undone before the second.
    monkeypatch = pytest.MonkeyPatch()
    if case == "under way":
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[names[2]], by="auto")
        assert code == 0, out
    elif case == "not ready":
        begin["begin"] = [*names[:2], "009"]
    elif case == "impact":
        begin["impacts"] = ["001=huge"]
    elif case == "pr-check":
        _unpulled(monkeypatch)
        monkeypatch.setattr(
            factory.landing, "_pr_reading", lambda main, pull=None: (["pr-check: no"], None, None)
        )
    elif case == "direct unoffered":
        _unpulled(monkeypatch)
        unoffered = {"offered": False, "why": "the role is read-only"}
        monkeypatch.setattr(
            factory.landing, "_pr_reading", lambda main, pull=None: ([], None, unoffered)
        )
        begin["way"] = "direct"
    elif case == "cases unseen":
        monkeypatch.setattr(factory.landing, "cases_unseen", lambda *a: "its cases went unseen")
    elif case == "checks unshown":
        monkeypatch.setattr(
            factory.train, "checks_unshown", lambda *a: factory.train.CHECKS_UNSHOWN
        )
    elif case in ("bring-up", "undo fails"):
        monkeypatch.setattr(
            factory.train, "_bring_up_behind",
            lambda main, cfg, state, moving, base: (
                {}, {r["change"]: "couldn't be brought up" for r in moving}, {}, []
            ),
        )  # fmt: skip
    if case == "undo fails":
        marking = factory.train.mark_shown
        monkeypatch.setattr(
            factory.train, "mark_shown",
            lambda root, asked, began: marking(root, asked, began) if began else "no room",
        )  # fmt: skip
    try:
        code, out = _run(capsys, factory.train.cmd_train, root, **begin)
    finally:
        monkeypatch.undo()
    assert code == 1 and out["refusals"], out
    if case == "undo fails":
        said = " ".join(out["refusals"])
        assert "now reads as used" in said and "/sdlc-factory:land" in said, said
        assert "no room" in said, said
        assert factory.train.shown_used(_record_json(root))
        return
    assert "train_began" not in _record_json(root), (case, _record_json(root))
    if case == "under way":
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names[:2], by="person")
    assert (code, out.get("state")) == (0, "begun"), (case, out)


@needs_uv
@pytest.mark.parametrize("cause", ["write fails", "gone", "rewritten"])
def test_a_begin_that_cant_mark_its_answer_refuses(tmp_path, capsys, monkeypatch, cause) -> None:
    """843 R5: a begin whose mark can't be written (the write raises, the record has gone, or a
    newer question was recorded between its read and the mark) refuses, writes no train state
    and moves no branch, the record left as the failed mark found it."""
    root, trees = _three(tmp_path, n=2)
    names = [t.name for t in trees]
    _shown_record(root, _batch_of(*names))
    heads = [_git(t, "rev-parse", "HEAD") for t in trees]
    newer = json.dumps({**json.loads(_batch_of(*names)), "asked": "2027-01-02T11:00:00Z"})
    if cause == "write fails":

        def refused(path: Path, text: str) -> None:
            raise PermissionError(f"read-only: {path}")

        monkeypatch.setattr(factory, "_write_atomic", refused)
    else:
        reading = factory.landing.cases_unseen

        def meanwhile(*args):
            _shown_record(root, None if cause == "gone" else newer)
            return reading(*args)

        monkeypatch.setattr(factory.landing, "cases_unseen", meanwhile)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    assert code == 1, out
    [why] = out["refusals"]
    assert "/sdlc-factory:land" in why, why
    assert {"write fails": "read-only", "gone": "gone", "rewritten": "newer"}[cause] in why, why
    assert not _state_file(root).exists()
    assert [_git(t, "rev-parse", "HEAD") for t in trees] == heads
    record = _record_json(root)
    if cause == "gone":
        assert record is None
    else:
        expected = json.loads(_batch_of(*names) if cause == "write fails" else newer)
        assert record == expected, record


@needs_uv
def test_a_used_answer_holds_no_train_up(tmp_path, capsys, monkeypatch) -> None:
    """843 R7: with the record used, the train under way reads (`train`), a change the marshal
    adds joins, `train --run` lands the train, and `--by auto` and `--by autopilot` begin: none
    refuses, and none writes `train_began` (the first train's mark stays as it was)."""
    root, trees = _three(tmp_path, check="true", n=2)
    names = [t.name for t in trees]
    _shown_record(root, _batch_of(*names))
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    assert (code, out["state"]) == (0, "begun"), out
    record = _record_bytes(root)
    assert factory.train.shown_used(json.loads(record))
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert code == 0 and not out.get("refusals"), out
    third = _ready(root, "cc", {"cc.txt": "cc\n"})
    state, cfg = factory.read_train(root), factory.load_config(root)[0]
    ready = factory.parking.ready(root)
    joined, said = factory.train.addition_refusal(root, cfg, state, ready, [], "003")
    assert said is None and joined["change"] == third.name, said
    fake_claude(tmp_path, monkeypatch)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done"), out.get("landed")) == (0, True, names), out
    assert _record_bytes(root) == record
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[third.name], by="auto")
    assert (code, out["state"]) == (0, "begun"), out
    assert _record_bytes(root) == record
    factory.train.write_train(root, None)
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[third.name], by="autopilot")
    assert (code, out["state"]) == (0, "begun"), out
    assert _record_bytes(root) == record


@needs_uv
def test_begin_by_autopilot_records_the_kinds_the_loop_passed(
    tmp_path, capsys, monkeypatch
) -> None:
    """817 R3: `--begin --by autopilot --signals <NNN>=<kind>[,<kind>…]|none` records each batch
    change's kinds in `SIGNAL_KINDS` order; one named with no item, a malformed one or an unknown
    word gets `signals: null` and its fixed why, never a refusal."""
    root, trees = _three(tmp_path)
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    names = [t.name for t in trees]
    code, out = _run(
        capsys, factory.train.cmd_train, root, begin=names, by="autopilot",
        signals=["001=checks,finding,checks", "2=none", "9=open"],
    )  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    got = [(changes[n]["signals"], changes[n]["signals_unread"]) for n in names]
    assert got == [
        (["finding", "checks"], None),
        ([], None),
        (None, factory.landing.SIGNALS_NOT_PASSED),
    ], got
    factory.train.write_train(root, None)
    code, out = _run(
        capsys, factory.train.cmd_train, root, begin=names, by="autopilot",
        signals=["001=finding,smell", "002=", "003"],
    )  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    got = [(changes[n]["signals"], changes[n]["signals_unread"]) for n in names]
    assert got == [
        (None, factory.landing.SIGNALS_UNKNOWN_KIND),
        (None, factory.landing.SIGNALS_NOT_PASSED),
        (None, factory.landing.SIGNALS_NOT_PASSED),
    ], got


@needs_uv
def test_begin_asks_git_for_no_changes_paths(tmp_path, capsys, monkeypatch) -> None:
    """817 R11: `train --begin` of two ready changes works out neither's paths; `ready(root,
    paths=False)` lists entries with neither `paths` nor `overlaps`, and the default still has
    both."""
    root, trees = _three(tmp_path, n=2)
    capsys.readouterr()
    plain = factory.parking.ready(root)
    assert all({"paths", "overlaps"} <= set(r) for r in plain), plain
    bare = factory.parking.ready(root, paths=False)
    assert [r["change"] for r in bare] == [r["change"] for r in plain]
    assert not any({"paths", "overlaps"} & set(r) for r in bare), bare
    asked: list[Path] = []
    real = factory._changed_paths

    def counted(tree: Path, base: str) -> list[str]:
        asked.append(tree)
        return real(tree, base)

    monkeypatch.setattr(factory, "_changed_paths", counted)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees],
                     by="auto")  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    assert asked == [], asked


@needs_uv
@pytest.mark.parametrize("by", ["person", "auto"])
def test_begin_refuses_signals_not_by_autopilot(tmp_path, capsys, by) -> None:
    """817 R3: `--signals` with any `--by` but `autopilot` is refused, and no state is written."""
    root, trees = _three(tmp_path, n=1)
    code, out = _run(
        capsys, factory.train.cmd_train, root, begin=[trees[0].name], by=by,
        signals=["001=none"],
    )  # fmt: skip
    assert code == 1 and "--by autopilot" in out["refusals"][0], out
    assert not _state_file(root).exists()


@needs_uv
def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
    """308 R4: `train --begin` appends its `began` to the train log in the git common dir, and
    the train's end, `--stop` or `done` (each removes the state through `write_train(.., None)`),
    appends `began` and `ended`; core reads the log with `run_records.train_spans()`, a begin
    with no end open until the close."""
    root, trees = _three(tmp_path)
    log = _state_file(root).parent / factory.run_records.TRAIN_LOG
    _begin(root, capsys, "auto", trees[0].name)
    [begun] = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert set(begun) == {"began"}, begun
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert rows[1]["began"] == begun["began"] and set(rows[1]) == {"began", "ended"}, rows
    _begin(root, capsys, "auto", trees[1].name)
    factory.train.write_train(root, None)  # as `done` ends a train
    rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 4 and set(rows[3]) == {"began", "ended"}, rows
    factory.train.write_train(root, None)  # no train: nothing more logged
    assert len(log.read_text(encoding="utf-8").splitlines()) == 4
    text = log.read_text(encoding="utf-8")
    closed = datetime.now(UTC)
    spans = sdlc.run_records.train_spans(text + '{"began": "2026-10-01T10:00:00Z"}\n', closed)
    assert len(spans) == 3 and spans[-1][1] == closed, "an open begin runs to the close"
    assert all(s <= e for s, e in spans)
    # A begin whose end was lost is ended by the next train's begin: only one is ever under way.
    lost = (
        '{"began": "2026-10-01T09:00:00Z"}\n'
        '{"began": "2026-10-01T10:00:00Z"}\n'
        '{"began": "2026-10-01T10:00:00Z", "ended": "2026-10-01T10:30:00Z"}\n'
    )
    spans = sdlc.run_records.train_spans(lost, closed)
    assert [(s.hour, s.minute, e.hour, e.minute) for s, e in spans] == [
        (9, 0, 10, 0), (10, 0, 10, 30),
    ]  # fmt: skip


# ------------------------------------------------------------- the base moves under the train (R10)


@needs_uv
def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    """2026-11-18-20, in the train: a stray file refusing the stack, a stack git refuses and
    markers left after `resolve --continue` each record a plain line naming the way on, git's or
    the script's raw words under it, and the refusal keeps the raw words."""

    def stop(tree: Path) -> list[str]:
        return factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )["problems"]

    for sub in ("three", "two"):
        (tmp_path / sub).mkdir()
    root, _ = _three(tmp_path / "three", check="true")
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
    tree, num = Path(out["worktree"]), out["change"].split("-")[0]
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=out["onto"])
    assert code == 1 and done["refusals"][0].startswith("uncommitted outside"), done
    plain, raw = stop(tree)
    assert (
        "stray.txt" in plain and f"/sdlc-factory:land {num}" in plain and raw == done["refusals"][0]
    )
    (tree / "stray.txt").unlink()
    code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto="0" * 40)
    assert code == 1 and done["refusals"][0].startswith("git rebase --onto"), done
    plain, raw = stop(tree)
    assert plain.startswith("stacking it onto") and f"/sdlc-factory:land {num}" in plain
    assert raw == done["refusals"][0]

    root, (_, second) = _conflicting(tmp_path / "two")
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda r: r.get("next") == "resolve")
    code, done = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert code == 1 and "conflict markers left" in done["refusals"][0], "not resolved yet"
    plain, raw = stop(second)
    assert "factory.py resolve 002 --continue" in plain, "a plain line first"
    assert "eject 002" in plain and "sdlc.py resolve" not in plain, plain  # 298 R8
    assert raw.startswith("conflict markers left in: README.md"), "the raw text"


@needs_uv
def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    """R10, 270 R4: an `inbox-commit` and a commit touching a code path, between `Close A` and B,
    are a move: B and C re-stack onto the base, the new tip is gated once more, B is reviewed
    again, the move counts once for the train, and B lands with `Close B`'s parent being B. With
    `[land] moves = 1` on the base branch, that first move is followed and a second, before C
    closes, stops the train, C back at its pre-train commit. The register beside a code path is
    never a register-only move."""
    root = _repo(tmp_path, check="true")
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.moves = 1")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    names = [t.name for t in trees]
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    assert readings[-1]["next"] == "close" and readings[-1]["change"] == names[1], readings[-1]
    pre = {n: c["pre"] for n, c in readings[-1]["changes"].items()}
    _file_an_idea(root, capsys, 1)
    _move(root, 1)
    more = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:2])
    assert more[-1]["moves"] == 1, "one move, counted once for the train"
    steps = [(r["next"], r.get("change")) for r in readings + more]
    assert [c for step, c in steps if step == "gate"] == [names[2], names[2]], "one more gate"
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 2, "B re-stacked"
    assert [c for step, c in steps if step == "review"].count(names[1]) == 2, "B reviewed again"
    subjects = _first_parent(root)
    assert subjects[:4] == [
        f"Close {names[1]}",
        _title(root, names[1]),
        "main moves on, 1",
        "File 2026-10-02-1",
    ], subjects
    assert "Late 1" in (root / INBOX).read_text(encoding="utf-8")
    text = _git(root, "show", f"{_closes(root)[names[1]]}:.sdlc/work/{names[1]}/runs/land-train.md")
    assert "STACKED ON: " + names[0] in text and "TIP GATE: PASS" in text

    _file_an_idea(root, capsys, 2)
    _move(root, 2)
    rest = drive_train(factory, root, capsys)
    assert rest[-2]["next"] == "stop" and "moved 2 times" in rest[-2]["reason"], rest[-2]
    assert rest[-1]["state"] == "stopped"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2
    tree = trees[2]
    assert tree.exists() and _git(tree, "rev-parse", "HEAD^") == base
    assert _git(tree, "status", "--porcelain") == ""
    assert subprocess.run(
        ["git", "-C", str(tree), "diff", "--quiet", pre[tree.name], "HEAD", "--", ".",
         ":(exclude).sdlc/work"], capture_output=True,
    ).returncode == 0  # fmt: skip
    assert not _state_file(root).exists()


def _title(root: Path, name: str) -> str:
    """A landed change's commit subject: its intent's title, as `land_message()` writes it."""
    own = _closes(root)
    return _git(root, "log", "-1", "--format=%s", own[name])


# ------------------------------------------------- a move of the register alone (270)


@pytest.mark.portable
def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    """270 R1: a move is the register's alone when the base's new tip descends from the tip the
    train expected, their trees differ in the register or nowhere, and no live change's own
    commits touch the register; anything else, git failing included, is not."""
    root = _repo(tmp_path)
    only = factory.landing.register_only
    filed = REGISTER + "\n## [2026-10-02-1] [idea] Late\n\nx\n"
    old = _git(root, "rev-parse", "HEAD")
    new = _commit(root, {INBOX: filed}, "File 2026-10-02-1")
    assert only(root, old, new, []) is True, "a File commit"
    mixed = _commit(root, {"elsewhere.txt": "code\n"}, "a code commit")
    assert only(root, old, mixed, []) is False, "a File commit and a code path"
    empty = _commit(root, {}, "changes nothing")
    assert only(root, mixed, empty, []) is True, "no path at all"
    _git(root, "checkout", "-q", "-b", "side", old)
    rewritten = _commit(root, {INBOX: filed + "y\n"}, "a rewritten base")
    assert only(root, new, rewritten, []) is False, "the old tip isn't the new one's ancestor"
    carrying = _commit(root, {INBOX: filed + "z\n"}, "a change's own register edit")
    live = [{"on": rewritten, "stacked": carrying}, {"on": None, "stacked": None}]
    _git(root, "checkout", "-q", "main")
    assert only(root, old, new, live) is False, "a live change carries the register"
    assert only(root, old, new, live[1:]) is True, "a change not stacked yet carries nothing"
    monkeypatch.setattr(factory.landing, "_z_listing", lambda *a: None)
    assert only(root, old, new, []) is False, "git failing"


@needs_uv
def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    """270 R2, R3: an idea filed before A's close and another before B's are followed by the
    close's own rebase past: nothing re-stacks, the tip is gated once, B is reviewed once, and
    under `[land] moves = 1` the train still lands both, the two moves counted apart. Two changes
    take a move before each close, with B still to close after the first (339)."""
    root = _repo(tmp_path, check="true")
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.moves = 1")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1]["change"] == names[0], readings[-1]
    _file_an_idea(root, capsys, 1)
    readings += drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    _file_an_idea(root, capsys, 2)
    readings += drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names, last
    assert (last["moves"], last["register_moves"]) == (0, 2), last
    ended = json.loads(_ran(capsys, factory.train._run_end, root, last, []))
    assert (ended["moves"], ended["register_moves"]) == (0, 2), ended
    steps = [(r["next"], r.get("change")) for r in readings]
    assert [c for step, c in steps if step == "gate"] == [names[1]], "one gate, at the tip"
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 1, "B stacked once"
    assert [c for step, c in steps if step == "review"].count(names[1]) == 1, "B reviewed once"
    own = _closes(root)
    landing = _git(
        root, "ls-tree", "-d", "--name-only", own[names[1]], f".sdlc/work/{names[1]}/reviews/"
    )
    assert f".sdlc/work/{names[1]}/reviews/land-2" not in landing.splitlines(), landing
    attempts = [a for name, sha in own.items() for a in _gate_attempts(root, sha, name)]
    assert [a["verdict"] for a in attempts] == ["PASS"], attempts
    assert _first_parent(root)[:6] == [
        f"Close {names[1]}",
        _title(root, names[1]),
        "File 2026-10-02-2",
        f"Close {names[0]}",
        _title(root, names[0]),
        "File 2026-10-02-1",
    ]
    register = (root / INBOX).read_text(encoding="utf-8")
    assert "Late 1" in register and "Late 2" in register


@needs_uv
def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    """270 R6: B's own commit edits the register, so even a `File` commit alone, before B's close,
    is followed as any move: B re-stacks, where only `resolve --onto` handles the register."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    names = [t.name for t in trees]
    code, out = _run(capsys, factory.landing.cmd_land, trees[1], names[1][:3], "auto")
    assert (code, out["state"]) == (0, "committed"), out
    text = (trees[1] / INBOX).read_text(encoding="utf-8")
    (trees[1] / INBOX).write_text(text.replace("# Inbox", "# Inbox, as B left it"), "utf-8")
    _git(trees[1], "add", INBOX)
    _git(trees[1], "commit", "-q", "--amend", "--no-edit")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    _file_an_idea(root, capsys, 1)
    more = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "stack")
    assert (more[-1]["change"], more[-1]["moves"]) == (names[1], 1), more[-1]
    steps = [(r["next"], r.get("change")) for r in readings + more]
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 2, "B re-stacked"
    assert more[-1].get("register_moves") == 0, more[-1]


def _ran(capsys, fn, *args) -> str:
    capsys.readouterr()
    fn(*args)
    return capsys.readouterr().out


# ---------------------------------------------------------------- waiting its turn (145 R22)


@needs_uv
def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    """145 R22: as the train turns to a change, each committed change after it records `wait`
    and the live change before it: to stack on while it isn't stacked, to close after once it is;
    the train lands all three as before."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "stack")
    assert readings[-1]["change"] == names[1], readings[-1]
    assert _waits(trees[2]) == ("wait", f"stack on {names[1]}")
    assert _waits(trees[0])[0] != "wait", "a change before the one acted on never waits"
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1]["change"] == names[0], readings[-1]
    assert _waits(trees[1]) == ("wait", f"close after {names[0]}")
    assert _waits(trees[2]) == ("wait", f"close after {names[1]}")
    times = factory.run_records.read_land_times(
        (_folder(trees[2]) / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
    )
    assert any(row["step"] == "wait" for row in times), times
    drive_train(factory, root, capsys)
    assert [s for s in _first_parent(root) if s.startswith("Close ")] == [
        f"Close {n}" for n in reversed(names)
    ]


# ------------------------------------------------------- a resolution leaves it clean (147 R14)


@needs_uv
def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    """147 R14: after `resolve --continue`, the landing agent's reply and `runs/land-resolved`
    are in the rebased commit, and the worktree is clean."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")[-1]
    tree, folder = trees[1], _folder(trees[1])
    reply = folder / "build" / f"land-{out['round']}.md"
    reply.parent.mkdir(exist_ok=True)
    reply.write_text("Kept both lines.\n\n## Evidence\n\n$ true\nexit: 0\n", encoding="utf-8")
    _resolving(tree, out["files"])
    code, done = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, done["state"]) == (0, "resolved"), done
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    rel = f".sdlc/work/{tree.name}"
    marker = _git(tree, "show", f"HEAD:{rel}/runs/land-resolved")
    assert marker.splitlines() == [f"land-{out['round']}", "README.md"], marker
    assert "Kept both lines." in _git(tree, "show", f"HEAD:{rel}/build/land-{out['round']}.md")


@needs_uv
def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    """147 R14: a second conflict aborts the rebase, and the abort takes the staged marker with
    it: the branch is where it was, and no `runs/land-resolved` is left."""
    root = _repo(tmp_path)
    tree = _ready(root, "twice", {"README.md": "twice's one\ntwo\nthree\n"})
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "built")
    (tree / "README.md").write_text("twice's one, again\ntwo\nthree\n", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "built again")
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main moves")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert (code, out["state"]) == (0, "conflict"), out
    (tree / "README.md").write_text("main's one, and twice's\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert code == 1 and "second conflict" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "the abort put the branch back"
    assert not (_folder(tree) / "runs" / "land-resolved").exists(), "no marker left"


# ------------------------------------------------------------- one driver for a train (147 R15)


@pytest.mark.portable
def test_the_train_driver_takes_every_step_a_reading_names() -> None:
    """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
    calls, `_train_gate()`'s and the landing round's, as `land_verdict()` names them), and both
    the shared test driver (by a branch of `drive_train()`'s own, read from its source) and the
    loop (`RUN_STEPS`, a stop in `RUN_STOPS`, or `done`) take each; no test file keeps a driver
    of its own."""
    emitted = set(re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.train._train_reading)))
    for steps in (factory.train._train_gate, factory.train._train_build):
        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
    verdicts = inspect.getsource(factory.landing.land_verdict)
    emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
    emitted |= set(factory.train.ROUND_STEPS.values())  # a train round's, through `done(nxt)`
    emitted.discard("pass")  # a passing round goes on to the next change, never a step
    assert {"commit", "stack", "gate", "build", "review", "close", "done"} <= emitted
    assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
    # The driver's own branches, read from its source: `nxt == "<step>"` and `nxt in (…)`.
    driver = inspect.getsource(drive_train)
    taken = set(re.findall(r'\bnxt == "([\w-]+)"', driver))
    for group in re.findall(r"\bnxt in \(([^)]*)\)", driver):
        taken |= set(re.findall(r'"([\w-]+)"', group))
    assert set(factory.train.TRAIN_STEPS) <= taken, set(factory.train.TRAIN_STEPS) - taken
    covered = set(factory.train.RUN_STEPS) | set(factory.train.RUN_STOPS) | {"done"}
    assert covered == set(factory.train.TRAIN_STEPS), covered ^ set(factory.train.TRAIN_STEPS)
    # 185: `accept` is both, the loop's own step while cleared and the person's while not.
    assert set(factory.train.RUN_STEPS) & set(factory.train.RUN_STOPS) == {"accept"}
    own = [f"def _{name}(" for name in ("drive", "land_train")]  # never this test's own text
    for path in (ROOT / "tests").glob("test_*.py"):
        text = path.read_text(encoding="utf-8")
        assert not any(d in text for d in own), path.name


# ------------------------------------------------------- an ejection leaves a durable record (174)


@pytest.mark.portable
def test_the_cores_train_gate_copy_reads_every_gate_line() -> None:
    """175 R10: `run_records.TRAIN_GATE_RE` reads each `GATE:` line `train_record()` writes, a
    red prefix of two and a green tip, and the record's path is `run_records.LAND_TRAIN`."""
    state = {"order": ["001-a", "002-b"], "base": "main", "changes": {"001-a": {}, "002-b": {}}}
    gates = [
        {"prefix": 2, "verdict": "FAIL", "commit": "ab" * 20, "file": "002-b/build/land-1.gate.md"},
        {"prefix": 1, "verdict": "PASS", "commit": "cd" * 20, "file": "001-a/build/land-1.gate.md"},
    ]
    text = factory.train.train_record(state, "002-b", gates)
    lines = [ln for ln in text.splitlines() if ln.startswith("GATE: ")]
    read = [sdlc.run_records.TRAIN_GATE_RE.match(ln) for ln in lines]
    assert len(lines) == 2 and all(read), lines
    assert [m.groups() for m in read] == [
        ("2", "FAIL", "ab" * 6, "002-b/build/land-1.gate.md"),
        ("1", "PASS", "cd" * 6, "001-a/build/land-1.gate.md"),
    ]
    assert not sdlc.run_records.TRAIN_GATE_RE.match(text.splitlines()[4]), "TIP GATE: isn't"
    assert not hasattr(factory.landing, "LAND_TRAIN"), "one name, factory.py's"


# ------------------------------------------------- an ejection's row names its train (180 R4, R5)


@needs_uv
def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    """180 R5: when the row can't be appended (`OSError`, here a directory where the file goes),
    the change is ejected all the same, its undo printed and the train's state written, and the
    failure is a problem naming the file. Two changes are enough for a red tip with the fault in
    the second (416)."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt", n=2)
    tree = trees[1]
    (_folder(tree) / "runs" / "ejections.jsonl").mkdir(parents=True)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [e["change"] for e in readings[-1]["ejected"]] == [tree.name]
    [did] = [r["did"] for r in readings if r.get("next") == "eject"]
    assert did["state"] == "ejected" and did["undo"], did
    assert [p for p in did["problems"] if "runs/ejections.jsonl" in p], did


@needs_uv
def test_a_stop_that_cant_be_recorded_still_stops(tmp_path, capsys) -> None:
    """Nit 2026-11-19-55, 180 R5: the stop's half of it. When a change's row can't be appended,
    the train stops all the same, that change put back, and the failure is a problem naming the
    change and the file."""
    root, trees = _three(tmp_path)
    tree = trees[0]
    (_folder(tree) / "runs" / "ejections.jsonl").mkdir(parents=True)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
    assert readings[-1]["changes"][tree.name].get("pre"), readings[-1]
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert tree.name in [p["change"] for p in out["put_back"]], out
    assert [
        p for p in out["problems"] if p.startswith(f"{tree.name}: ") and "runs/ejections.jsonl" in p
    ], out
    assert factory.read_train(root) is None or factory.read_train(root)["state"] == "stopped"


@needs_uv
def test_a_stop_before_any_change_moved_leaves_no_row(tmp_path, capsys) -> None:
    """Nit 2026-11-19-57, 180's edge case: a train stopped before it stacked anything moved no
    branch, so each change has no undo and no row to count."""
    root, trees = _three(tmp_path)
    _begin(root, capsys)
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
    assert [p["undo"] for p in out["put_back"]] == [None, None, None], out
    for tree in trees:
        assert not (_folder(tree) / "runs" / "ejections.jsonl").exists(), tree.name


# ---------------------------------------------------------------- one reading asks git once (310)


@needs_uv
def test_the_memo_changes_no_reading(tmp_path, capsys, monkeypatch) -> None:
    """310 R3: through a train that stacks, gates, bisects and ejects, each reading taken with the
    memo off and again with it on, the state file and every `runs/land-step.md` put back between
    the two, prints the same JSON."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    _begin(root, capsys)
    real, memo = factory.train.cmd_train, factory.git_memo
    state = _state_file(root)
    steps = [_folder(t) / factory.run_records.LAND_STEP for t in trees]
    compared: list[str] = []

    def both(root_, **kwargs):
        if kwargs:
            return real(root_, **kwargs)
        kept = {p: p.read_bytes() if p.exists() else None for p in [state, *steps]}
        monkeypatch.setattr(factory, "git_memo", contextlib.nullcontext)
        capsys.readouterr()
        real(root_)
        off = capsys.readouterr().out
        for p, data in kept.items():
            if data is None:
                p.unlink(missing_ok=True)
            else:
                p.write_bytes(data)
        monkeypatch.setattr(factory, "git_memo", memo)
        code = real(root_)
        on = capsys.readouterr().out
        assert json.loads(off) == json.loads(on), (off, on)
        compared.append(json.loads(on)["next"])
        print(on, end="")
        return code

    monkeypatch.setattr(factory.train, "cmd_train", both)
    drive_train(factory, root, capsys, until=lambda o: bool(o.get("ejected")))
    assert {"stack", "gate", "eject"} <= set(compared), compared
    assert compared.count("gate") >= 3, f"a tip gate, then a bisected prefix or two: {compared}"


def _a_landed_change(tmp_path: Path) -> tuple[Path, Path]:
    """A repo with one change committed as its landing commits it (`Sdlc-Landed:`, its intent
    shipped) and a train over it under way, its state written as `train --begin` writes it: git
    and the scripts in process alone, no `uv`. Returns the main checkout and the worktree."""
    root = _plain_repo(tmp_path)
    tree, folder = _shipped(root, "reopen")
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--amend", "-q", "-m",
         f"ship {tree.name}\n\n{factory.run_records.LANDED}: by=auto")  # fmt: skip
    tip = _git(root, "rev-parse", "main")
    mine = {"worktree": str(tree), "pre": None, "on": None, "stacked": None, "stacking": None,
            "landed": None, "ejected": None, "failed": None, "fault": None,
            "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip
    factory.train.write_train(root, {
        "base": "main", "by": "auto", "order": [tree.name], "changes": {tree.name: mine},
        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
        "ejections": [], "began": factory._utc_now(),
    })  # fmt: skip
    return root, tree


@pytest.mark.portable
def test_the_memo_lives_for_one_reading(tmp_path, capsys, monkeypatch) -> None:
    """310 R4: nothing outlives a reading. A fix amended into the change between two readings is
    the second's `stacked` tip, and once a reading returns the memo is gone, so a `_git` call
    runs git again."""
    root, tree = _a_landed_change(tmp_path)
    code, first = _run(capsys, factory.train.cmd_train, root)
    assert (code, first["next"]) == (0, "close"), first
    assert factory._GIT_MEMO is None, "the memo outlived its reading"
    (tree / f"{tree.name}.txt").write_text("the change, fixed\n", encoding="utf-8")
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-a", "--amend",
         "--no-edit")  # fmt: skip
    fixed = _git(tree, "rev-parse", "HEAD")
    assert fixed != first["changes"][tree.name]["stacked"]
    code, second = _run(capsys, factory.train.cmd_train, root)
    assert second["changes"][tree.name]["stacked"] == fixed, second
    calls = git_calls(monkeypatch)
    for _ in range(2):
        assert factory._git(tree, "rev-parse", f"refs/heads/{tree.name}") == fixed
    assert len(calls) == 2, f"each call outside a reading runs git: {calls}"


@pytest.mark.portable
def test_a_git_write_empties_the_memo(tmp_path, monkeypatch) -> None:
    """310 R5: inside one scope a branch tip is read once; a commit made through `_git` (a
    command the memo doesn't know as a read) empties it, so the next read is git's new tip."""
    root = _plain_repo(tmp_path)
    calls = git_calls(monkeypatch)
    with factory.git_memo():
        old = factory._git(root, "rev-parse", "refs/heads/main")
        assert factory._git(root, "rev-parse", "refs/heads/main") == old
        assert len(calls) == 1, f"the second read is the memo's: {calls}"
        assert factory._git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit",
                            "--allow-empty", "-q", "-m", "moved") is not None  # fmt: skip
        new = factory._git(root, "rev-parse", "refs/heads/main")
    assert new and new != old, "the read after the write was the memo's"
    assert new == _git(root, "rev-parse", "main")


@pytest.mark.portable
def test_the_memo_keeps_git_z_unstripped(tmp_path, monkeypatch) -> None:
    """310 R6, 246: `_git()` and `_git_z()` are kept under keys of their own, so a listing whose
    first path starts with a space keeps it, read through `_git_z()` after `_git()` asked the
    same, and again from the memo."""
    root = _plain_repo(tmp_path)
    old = _git(root, "rev-parse", "HEAD")
    (root / " lead.txt").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "lead")
    args = ("diff", "--name-only", "-z", old, "HEAD")
    calls = git_calls(monkeypatch)
    with factory.git_memo():
        assert factory._git(root, *args) == "lead.txt\0", "`_git()` strips, as ever"
        assert factory._git_z(root, *args) == [" lead.txt"]
        assert factory._git_z(root, *args) == [" lead.txt"]
    assert len(calls) == 2, f"one call a kind, the second `_git_z()` the memo's: {calls}"


@pytest.mark.portable
def test_the_memo_never_keeps_a_working_tree_or_index_read(tmp_path) -> None:
    """310: inside one open memo, `status`, `ls-files`, a one-revision `diff`, and `show`,
    `rev-parse` and `cat-file` of an index path (`:<path>`) are asked of git each time: the tree
    and the index changed with the test's own git, never through `factory._git()` (which would
    empty the memo), each is read anew."""
    root = _plain_repo(tmp_path)
    reads = [
        ("status", "--porcelain"),
        ("ls-files",),
        ("diff", "--name-only", "HEAD"),
        ("show", ":.gitignore"),
        ("rev-parse", ":.gitignore"),
        ("cat-file", "blob", ":.gitignore"),
    ]
    with factory.git_memo():
        before = [factory._git(root, *args) for args in reads]
        (root / ".gitignore").write_text(".claude/worktrees/\nbuild/\n", encoding="utf-8")
        (root / "new.txt").write_text("new\n", encoding="utf-8")
        _git(root, "add", ".gitignore", "new.txt")
        after = [factory._git(root, *args) for args in reads]
    for args, old, new in zip(reads, before, after, strict=True):
        assert old != new, f"{' '.join(args)} was the memo's answer: {new!r}"


@needs_uv
def test_a_run_of_sdlc_empties_the_memo(tmp_path) -> None:
    """310: `_sdlc()` empties an open memo before it runs `sdlc.py`, which may move a ref: a tip
    moved outside `factory._git()` is read anew after it."""
    root = _plain_repo(tmp_path)
    with factory.git_memo():
        old = factory._git(root, "rev-parse", "refs/heads/main")
        _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--allow-empty", "-q",
             "-m", "moved")  # fmt: skip
        assert factory._git(root, "rev-parse", "refs/heads/main") == old, "the memo's, as yet"
        factory._sdlc(["config"], root)
        new = factory._git(root, "rev-parse", "refs/heads/main")
    assert new == _git(root, "rev-parse", "main") != old


# ------------------------------------------------- each landing step asks git once (326)


def _read_through_memo(root: Path, ref: str) -> str | None:
    """`ref` read twice through `factory._git()` under the open memo: the second is the memo's."""
    first = factory._git(root, "rev-parse", ref)
    assert factory._git(root, "rev-parse", ref) == first
    return first


@pytest.mark.portable
def test_the_landings_git_writes_empty_the_memo(tmp_path) -> None:
    """326 R1: each kind of git write the landing makes (its commit, `rebase --onto`, `rebase
    --continue`, `reset --keep`), run through `landing._git_run()` under an open memo, empties
    it: the ref it moved, read through `factory._git()` before, is git's new value after."""
    root = _plain_repo(tmp_path)
    run = factory.landing._git_run
    editor = {**os.environ, "GIT_EDITOR": "true"}
    with factory.git_memo():
        # The landing's commit.
        (root / "a.txt").write_text("one\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        old = _read_through_memo(root, "HEAD")
        done = run(root, ["commit", "-q", "-F", "-"], input="the commit\n")
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != old
        # `reset --keep` back to where it was.
        moved = _read_through_memo(root, "HEAD")
        assert run(root, ["reset", "-q", "--keep", old]).returncode == 0
        assert factory._git(root, "rev-parse", "HEAD") == old != moved
        # `rebase --onto` a side branch: `a.txt` written one way on main, another on `side`.
        _git(root, "checkout", "-q", "-b", "side")
        (root / "a.txt").write_text("side\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        _git(root, "commit", "-q", "-m", "side")
        _git(root, "checkout", "-q", "main")
        (root / "b.txt").write_text("b\n", encoding="utf-8", newline="\n")
        _git(root, "add", "b.txt")
        _git(root, "commit", "-q", "-m", "main moves")
        _git(root, "checkout", "-q", "side")
        before = _read_through_memo(root, "HEAD")
        done = run(root, ["rebase", "-q", "--onto", "main", old], env=editor)
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != before
        # `rebase --continue` past a conflict the test's own git resolved.
        _git(root, "checkout", "-q", "main")
        (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        _git(root, "commit", "-q", "-m", "main edits a")
        _git(root, "checkout", "-q", "side")
        base = _git(root, "merge-base", "side", "main")
        assert run(root, ["rebase", "-q", "--onto", "main", base], env=editor).returncode != 0
        stopped = _read_through_memo(root, "HEAD")
        (root / "a.txt").write_text("both\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        done = run(root, ["rebase", "--continue"], env=editor)
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != stopped


@pytest.mark.portable
def test_landing_starts_git_only_through_its_runner() -> None:
    """326 R2: no call in `landing.py` starts git but `_git_run()`'s own: a `subprocess` call whose
    argv is a list starting with `"git"` anywhere else would read stale under a step's memo. But
    for `_git_env()`, the landing probe's pinned copy of `sdlc.py`'s (365 R12), which reads no
    memo and writes only a throwaway index under the temp dir (`_base_tree()`)."""
    import ast

    path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    runners = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name in ("_git_run", "_git_env")
    ]
    assert sorted(n.name for n in runners) == ["_git_env", "_git_run"]
    inside = {id(n) for runner in runners for n in ast.walk(runner)}
    found = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        owner = node.func.value
        if not (isinstance(owner, ast.Name) and owner.id == "subprocess" and node.args):
            continue
        argv = node.args[0]
        first = argv.elts[0] if isinstance(argv, ast.List) and argv.elts else None
        if isinstance(first, ast.Constant) and first.value == "git" and id(node) not in inside:
            found.append(node.lineno)
    assert found == [], f"landing.py starts git outside _git_run() at lines {found}"
    # 500 R8: the train and the patch round start git only through `factory.landing._git_run()`.
    for name in ("train.py", "patch_round.py"):
        other = ast.parse((path.parent / name).read_text(encoding="utf-8"))
        starts = [
            node.lineno
            for node in ast.walk(other)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "subprocess"
            and node.args
            and isinstance(node.args[0], ast.List)
            and node.args[0].elts
            and isinstance(node.args[0].elts[0], ast.Constant)
            and node.args[0].elts[0].value == "git"
        ]
        assert starts == [], f"{name} starts git outside _git_run() at lines {starts}"


def _tag_steps(monkeypatch) -> tuple[list[tuple[str, bool]], list[bool]]:
    """`land`, `gate` (`gate --land` with `land`), `land --close` and `land-verdicts` wrapped where
    a step reaches them: each `factory.emit` made inside one as `(step, memo open)`; and each
    `factory.main()` call's return as whether no memo outlived it (385 R10)."""
    emitted: list[tuple[str, bool]] = []
    returned: list[bool] = []
    current: list[str] = []
    real_emit, real_main = factory.emit, factory.main

    def emit(out: dict, code: int = 0) -> int:
        if current:
            emitted.append((current[-1], factory._GIT_MEMO is not None))
        return real_emit(out, code)

    def wrap(owner, name: str, label) -> None:
        real = getattr(owner, name)

        def step(*args, **kwargs):
            current.append(label(args, kwargs))
            try:
                return real(*args, **kwargs)
            finally:
                current.pop()

        monkeypatch.setattr(owner, name, step)

    def main() -> int:
        try:
            return real_main()
        finally:
            returned.append(factory._GIT_MEMO is None)

    monkeypatch.setattr(factory, "emit", emit)
    monkeypatch.setattr(factory, "main", main)
    wrap(factory.landing, "cmd_land", lambda a, k: "land")
    wrap(factory.landing, "cmd_land_close", lambda a, k: "land --close")
    wrap(factory.landing, "cmd_land_verdicts", lambda a, k: "land-verdicts")
    gate = lambda a, k: "gate --land" if (a[2] if len(a) > 2 else k.get("land")) else "gate"  # noqa: E731
    wrap(factory, "cmd_gate", gate)
    return emitted, returned


@needs_uv
def test_each_landing_step_opens_one_memo_for_its_call(tmp_path, capsys, monkeypatch) -> None:
    """326 R3: `land`, `gate --land`, `land-verdicts` and `land --close` each emit with a memo
    open; and (388 R8) so does a build round's `gate`, called by itself, under its command's memo
    (`memo_call`), as every command now is. 385 R10: each step's memo is its
    command's, `main()`'s, so none outlives a `factory.main()` call. A train of one takes every
    one of those steps (339): driven to its close, `land-verdicts` run through `main()`, then
    `train --run`, its steps in process, each through `main()`."""
    root, trees = _three(tmp_path, check="true", n=1)
    fake_claude(tmp_path, monkeypatch)
    emitted, returned = _tag_steps(monkeypatch)
    code, out = _run(capsys, factory.cmd_gate, trees[0], "001")
    assert out.get("verdict") == "PASS", out
    _begin(root, capsys)
    first = drive_train(factory, root, capsys, strict=True, until=lambda o: o["next"] == "close")
    tree, num = Path(first[-1]["worktree"]), first[-1]["change"].split("-")[0]
    with monkeypatch.context() as m:
        m.setattr(sys, "argv", [str(SCRIPT), "land-verdicts", num])
        m.chdir(tree)
        assert factory.main() == 0
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    steps = {tag for tag, _ in emitted}
    assert steps == {"gate", "land", "gate --land", "land-verdicts", "land --close"}, emitted
    wrong = [(tag, open_) for tag, open_ in emitted if not open_]
    assert not wrong, f"a step emitted with the memo the wrong way: {wrong}"
    assert returned and all(returned), f"a memo outlived its main(): {returned}"


def test_a_hosts_check_empties_the_memo(tmp_path) -> None:
    """326 R4: `_run_check()` empties an open memo before the host's command runs, which may move
    a ref: a tip moved outside `factory._git()` is read anew after it."""
    root = _plain_repo(tmp_path)
    with factory.git_memo():
        old = _read_through_memo(root, "HEAD")
        _git(root, "commit", "--allow-empty", "-q", "-m", "moved")
        assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
        assert factory._run_check(root, "true", True, 1).returncode == 0
        new = factory._git(root, "rev-parse", "HEAD")
    assert new == _git(root, "rev-parse", "HEAD") != old


@needs_uv
def test_a_landing_gate_keeps_nothing_across_its_slot_wait(tmp_path, capsys, monkeypatch) -> None:
    """326 R4: a landing's gate asks git anew once its slot is taken: no answer its memo held as it
    entered `machine_slots()` is still there when the host's check starts."""
    root, _ = _three(tmp_path, check="true")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "gate")
    tree, num = Path(readings[-1]["worktree"]), readings[-1]["change"].split("-")[0]
    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    entered: list[dict] = []

    @contextlib.contextmanager
    def slot(*args, **kwargs):
        entered.append(dict(factory._GIT_MEMO or {}))
        with real_slot(*args, **kwargs) as held:
            yield held

    def check(*args, **kwargs):
        memo = factory._GIT_MEMO or {}
        stale = [key for key, kept in entered[-1].items() if memo.get(key) is kept]
        assert not stale, f"kept across the slot wait: {stale}"
        return real_check(*args, **kwargs)

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    monkeypatch.setattr(factory, "_run_check", check)
    code, out = _run(capsys, factory.cmd_gate, tree, num, True)
    assert (code, out.get("verdict")) == (0, "PASS"), out
    assert entered and entered[0], "the step's memo held answers as it entered its slot"


def test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait(tmp_path, capsys, monkeypatch):
    """388 R4: a build round's gate called directly, now under its command's memo, holds answers
    as it enters its slot, and reads the base's tip moved while it waited anew: no answer kept as
    it entered is still there when the host's check starts, and the tip it reads then is git's."""
    root, trees = _three(tmp_path, check="true", n=1)
    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    entered: list[dict] = []
    tips: list[tuple[str, str | None]] = []

    @contextlib.contextmanager
    def slot(*args, **kwargs):
        entered.append(dict(factory._GIT_MEMO or {}))
        factory._git(root, "rev-parse", "main")  # kept, as the wait begins
        _git(root, "commit", "--allow-empty", "-q", "-m", "moved while the gate waited")
        with real_slot(*args, **kwargs) as held:
            yield held

    def check(*args, **kwargs):
        memo = factory._GIT_MEMO or {}
        stale = [key for key, kept in entered[-1].items() if memo.get(key) is kept]
        assert not stale, f"kept across the slot wait: {stale}"
        tips.append((_git(root, "rev-parse", "main"), factory._git(root, "rev-parse", "main")))
        return real_check(*args, **kwargs)

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    monkeypatch.setattr(factory, "_run_check", check)
    code, out = _run(capsys, factory.cmd_gate, trees[0], "001")
    assert (code, out.get("verdict")) == (0, "PASS"), out
    assert entered and entered[0], "the command's memo held answers as it entered its slot"
    assert tips and tips[0][0] == tips[0][1], f"the memo's tip, not git's: {tips}"
    assert factory._GIT_MEMO is None, "the memo outlived its command"


# What R5 compares of every JSON a reading or a step prints.
COMPARED = ("next", "change", "state", "verdict", "refusals")

# Every git process a driven train of two starts, `train --begin` and every in-process step's and
# `sdlc.py` call's included (385 R11): 593 on the base branch before 385, 535 with it; 527 on the
# base branch before 388, measured with the bound set to 0, and 508 with every command function
# under its own memo (`memo_call`) and the base's `factory.toml` read once a commit (388 R9, its
# notes.md, `## Measurements`), the bound that plus 10% then. 512 on the base branch before 407,
# 468 with its cuts to the readings (407's notes.md, `## Bounds`), the bound that plus 10%.
# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
# before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
# `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
# branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
# readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
# (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
# once each `sdlc.py` command asks git each question once (671), the bound that exactly. 485 once
# `train --begin` asks no change's paths (817), the bound that exactly.
TRAIN_GIT_BOUND = 485


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
    """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with
    `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
    the same `state`, `verdict` and `refusals` from every step. Two changes take every one of
    those steps: the tip is red, `aa` alone is green, and `bb` is ejected (339).

    385 R11: the memo-on train of two, begun and driven to `done`, starts at most
    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    real_emit, memo = factory.emit, factory.git_memo
    runs: dict[str, list] = {}
    calls: list = []
    for name, opened in (("off", contextlib.nullcontext), ("on", memo)):
        (tmp_path / name).mkdir()
        root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)
        if name == "on":
            calls = git_calls(monkeypatch, children=True)
        seen: list = []

        def emit(out: dict, code: int = 0, seen=seen, root=root) -> int:
            text = json.dumps({k: out.get(k) for k in COMPARED})
            for where in (str(root.resolve()), str(root)):
                text = text.replace(where, "<root>")
            seen.append(json.loads(text))
            return real_emit(out, code)

        monkeypatch.setattr(factory, "emit", emit)
        monkeypatch.setattr(factory, "git_memo", opened)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done", readings[-1]
        assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
        runs[name] = seen
    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    steps = [o for o in runs["on"] if o["state"] or o["verdict"] in ("PASS", "FAIL")]
    assert len(steps) >= 6, f"the steps printed too little to compare: {runs['on']}"
    assert runs["off"] == runs["on"]


# ---------------------------------------------------------------- a kept change at landing (311)


def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    """A repo whose `HEAD` is a landing commit ending in `line`, and change `001-alone`'s folder."""
    tmp_path.mkdir(parents=True)
    root = _plain_repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-alone"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: shipped\n---\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Alone\n\nIt does.\n\nRefs #1\n{line}")
    return root, folder


def _train_of(
    root: Path, folder: Path, by: str, relanded: bool, signals: list[str] | None = None
) -> None:
    mine = {"worktree": str(root), "relanded": relanded, "signals": signals}
    state = {"by": by, "order": [folder.name], "base": "main", "changes": {folder.name: mine}}
    factory.train.write_train(root, state)


def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    """311 D2: `_relanded_by_person()` rewrites `by=` and, 817 R6, `signals=` from this train's
    entry (an earlier one replaced, before any `gate=`; `unknown` and its why with no reading),
    nothing else, and only for a change already committed when a train the person began took it:
    never under an `auto` or `autopilot` train, nor for a change that train committed itself. An
    earlier person's `signals=` is rewritten too (835), amended only when the text changes."""
    L = factory.landing
    for n, (by, relanded) in enumerate((("auto", True), ("autopilot", True), ("person", False))):
        root, folder = _landed_alone(tmp_path / str(n), "Sdlc-Landed: by=auto")
        _train_of(root, folder, by, relanded)
        before = _git(root, "log", "-1", "--format=%B")
        assert L._relanded_by_person(root, folder) is None
        assert _git(root, "log", "-1", "--format=%B") == before, (by, relanded)
    line = "Sdlc-Landed: by=autopilot impact=minor proposed=patch unreviewed=2"
    root, folder = _landed_alone(tmp_path / "person", line)
    _train_of(root, folder, "person", True, ["open", "checks"])
    before = _git(root, "log", "-1", "--format=%B")
    assert L._relanded_by_person(root, folder) is None
    after = _git(root, "log", "-1", "--format=%B")
    assert after == before.replace("by=autopilot", "by=person").replace(
        "unreviewed=2", "unreviewed=2 signals=open,checks"
    ), after
    assert L._relanded_by_person(root, folder) is None
    assert _git(root, "log", "-1", "--format=%B") == after, "once"
    line = "Sdlc-Landed: by=person impact=minor signals=open gate=full"
    root, folder = _landed_alone(tmp_path / "again", line)
    _train_of(root, folder, "person", True, ["checks"])
    assert L._relanded_by_person(root, folder) is None
    after = _git(root, "log", "-1", "--format=%B")
    assert after.endswith("Sdlc-Landed: by=person impact=minor signals=checks gate=full"), after
    moves = _git(root, "reflog", "--format=%gs", "HEAD")
    assert L._relanded_by_person(root, folder) is None
    assert _git(root, "reflog", "--format=%gs", "HEAD") == moves, "835: a rerun commits nothing"
    line = "Sdlc-Landed: by=autopilot signals=sensitive gate=full"
    root, folder = _landed_alone(tmp_path / "unread", line)
    _train_of(root, folder, "person", True)
    assert L._relanded_by_person(root, folder) is None
    after = _git(root, "log", "-1", "--format=%B")
    why = L.SIGNALS_UNREAD_SAID.format(why=L.SIGNALS_NO_RECORD)
    assert after == (
        f"Alone\n\nIt does.\n\n{why}\n\nRefs #1\nSdlc-Landed: by=person signals=unknown gate=full"
    ), after


@needs_uv
def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    """311 D2: a file staged outside the change's folder before `land --close` of a relanded
    change stays out of its commit: the rewrite of `by=` amends the message alone, and close
    refuses the stray."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    _begin(root, capsys, "person", "001")
    assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
    (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
    _git(tree, "add", "stray.txt")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1, out
    assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()


# ------------------------------------------------- a close a train stopped past its commit (792)


def _landed_unfinished(root: Path, tree: Path, capsys, monkeypatch) -> None:
    """The train's next close lands `tree`'s change on the base, then stops at `remove worktree`:
    recorded `landed`, its worktree still standing."""
    reading = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")[-1]
    assert reading["change"] == tree.name, reading
    with monkeypatch.context() as m:
        m.setattr(sdlc.closing, "_step_remove_worktree", lambda c: "the worktree was busy")
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
    assert code == 1 and out["skipped"][0] == "remove worktree", out
    assert factory.read_train(root)["changes"][tree.name]["landed"] and tree.is_dir()


@needs_uv
@pytest.mark.parametrize("n", [1, 3])
def test_a_landed_change_with_its_worktree_standing_is_finished_first(
    tmp_path, capsys, monkeypatch, n
) -> None:
    """Bug 2026-12-31-53 (792 R1): a member at `landed` whose worktree stands makes the reading
    name `finish` for it before anything else: before `done`, before the next change's step, before
    a proposed change's `wait`, and, with two such members, for the first in the train's order."""
    root, trees = _three(tmp_path, n=n)
    _begin(root, capsys)
    _landed_unfinished(root, trees[0], capsys, monkeypatch)
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (code, out["next"], out["change"]) == (0, "finish", trees[0].name), out
    assert out["worktree"] == str(trees[0]), out
    if n == 1:
        return
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][trees[1].name]["proposed"] = {"number": 7, "url": "u", "commits": 1}
    state["changes"][trees[2].name]["landed"] = state["changes"][trees[0].name]["landed"]
    path.write_text(json.dumps(state), encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (code, out["next"], out["change"]) == (0, "finish", trees[0].name), out


@needs_uv
def test_a_landed_change_whose_close_the_base_lost_is_refused_never_closed_again(
    tmp_path, capsys, monkeypatch
) -> None:
    """792 R1 (D2): the base branch moved back by hand past a landed member's `Close`: the reading
    stops the train naming the change and the lost commit, `land --close` refuses it the same way,
    neither runs `sdlc.py close`, and the base, the train's record and the worktree stay as they
    were; `train --stop` names the way back, never `/sdlc:close` alone."""
    root, trees = _three(tmp_path, n=2)
    _begin(root, capsys)
    _landed_unfinished(root, trees[0], capsys, monkeypatch)
    close = _git(
        root, "log", "main", "--first-parent", "--format=%H", f"--grep=^Close {trees[0].name}$"
    )
    assert _git(root, "branch", "--show-current") == "main"
    _git(root, "reset", "-q", "--keep", f"{close}^1")
    moved = _git(root, "rev-parse", "main")
    real, ran = factory._sdlc, []

    def spied(args, cwd, **more):
        ran.append(list(args))
        return real(args, cwd, **more)

    monkeypatch.setattr(factory, "_sdlc", spied)
    lost = f"main no longer holds its Close {trees[0].name} commit"
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (code, out["next"]) == (0, "stop"), out
    assert lost in out["reason"] and f"put Close {trees[0].name} back on main" in out["reason"]
    code, out = _run(capsys, factory.landing.cmd_land_close, trees[0], "001")
    assert code == 1 and lost in out["refusals"][0], out
    assert out["way_on"].startswith(f"put Close {trees[0].name} back on main"), out
    assert not [a for a in ran if a[:1] == ["close"]], ran
    assert _git(root, "rev-parse", "main") == moved and trees[0].is_dir()
    assert factory.read_train(root)["changes"][trees[0].name]["landed"]
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and lost in out["reason"], out
    [left] = out["left_unfinished"]
    assert left["way_on"].startswith(f"put Close {trees[0].name} back on main"), left


@needs_uv
def test_a_finish_asked_for_another_deploy_stops_before_close(
    tmp_path, capsys, monkeypatch
) -> None:
    """792 R3: the finish runs on the landing's yes alone, so a `--check` naming a deploy that yes
    didn't stops it, naming both, and close never runs."""
    root, trees = _three(tmp_path, n=1)
    _begin(root, capsys)
    _landed_unfinished(root, trees[0], capsys, monkeypatch)
    real, sdlc_run, ran = factory.landing._close_check, factory._sdlc, []

    def asking(main, num):
        code, shown, said = real(main, num)
        return code, {**shown, "asks": True, "approves": "k",
                      "deploy": {"command": "make deploy 001"}}, said  # fmt: skip

    def spied(args, cwd, **more):
        if "--check" in args:
            return sdlc_run(args, cwd, **more)
        ran.append(list(args))
        return 1, None, ""

    monkeypatch.setattr(factory.landing, "_close_check", asking)
    monkeypatch.setattr(factory, "_sdlc", spied)
    code, out = _run(capsys, factory.landing.cmd_land_close, trees[0], "001")
    said = out["refusals"][0]
    assert code == 1 and "deploy make deploy 001" in said and "no deploy or cleanup" in said, out
    assert "001-aa has landed on main" in said and "/sdlc:close 001" in out["way_on"], out
    assert not ran, "close never runs"
    assert trees[0].is_dir()


@needs_uv
def test_stop_leaves_a_landed_unfinished_change_and_names_it(tmp_path, capsys, monkeypatch) -> None:
    """792 R6: `train --stop` never puts back a member at `landed` whose worktree stands: its
    branch stays where it is, and the output's `left_unfinished` names it with `/sdlc:close`."""
    root, trees = _three(tmp_path, n=2)
    _begin(root, capsys)
    _landed_unfinished(root, trees[0], capsys, monkeypatch)
    head = _git(trees[0], "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    left = [{"change": trees[0].name, "way_on": "/sdlc:close 001"}]
    assert out.get("left_unfinished") == left, out
    assert [p["change"] for p in out["put_back"]] == [trees[1].name], out
    assert _git(trees[0], "rev-parse", "HEAD") == head and trees[0].is_dir()


# ------------------------------------------------- a fix a train stored before 456 (R21)


@needs_uv
@pytest.mark.parametrize("how", ["stop", "eject"])
def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
    """456 R21: a train state written before 456, holding a fix for change one the landing no
    longer makes, stops its reading as soon as one is stacked, naming the fix and the way on;
    `--stop`, or `--eject` of the change, still carries the fix in `runs/land-fix-carried`,
    vouched and amended into the change's commit, for a patch round to build."""
    root, trees = _three(tmp_path, check="true", n=2)
    one = trees[0].name
    (_folder(trees[0]) / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, fix): say it louder\n", encoding="utf-8"
    )
    _begin(root, capsys, "person")
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][one]["fix"] = {"ask": "R1", "round": None, "done": False}
    path.write_text(json.dumps(state), encoding="utf-8")
    readings = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stop")
    said = f"{one} holds the fix R1 the landing no longer makes: train --stop, then " \
        "/sdlc-factory:build 001"  # fmt: skip
    assert readings[-1]["next"] == "stop" and readings[-1]["reason"] == said, readings[-1]
    assert not factory.read_train(root)["gates"], "no gate past it"
    if how == "stop":
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    else:
        factory.train._train_fail(trees[0], _folder(trees[0]), "a refusal for the test")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=one)
    assert code == 0, out
    folder = _folder(trees[0])
    carried = folder / factory.train.LAND_FIX_CARRIED
    assert carried.read_text(encoding="utf-8") == "R1\n"
    assert factory.vouched(trees[0], folder, carried), "the ledger vouches for it"
    rel = carried.relative_to(trees[0]).as_posix()
    assert _git(trees[0], "show", f"HEAD:{rel}") == "R1", "amended in with the records"
    assert factory.landing.carried_fix(trees[0], folder) == {"ask": "R1", "words": "say it louder"}


# ---------------------------------------------------------------- the host's deploy (448)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("deploy", "said"),
    [
        ({"state": "stopped", "exit": 77, "line": '{"run": "./admin.sh 2"}',
          "command": "make deploy 002", "tail": {"stdout": [], "stderr": []}},
         '002-bb landed, but its deploy stopped (exit 77): {"run": "./admin.sh 2"}'),
        ({"state": "stopped", "exit": None, "line": "timed out after 1800s",
          "command": "make deploy 002"},
         "002-bb landed, but its deploy stopped (timed out): timed out after 1800s"),
        ({"state": "stopped", "exit": None, "why": "didn't run: no such shell",
          "command": "make deploy 002"},
         "002-bb landed, but its deploy stopped (never ran: didn't run: no such shell)"),
        # A report from an older close still stops the train.
        ({"state": "failed", "exit": 4, "line": "it broke"},
         "002-bb landed, but its deploy stopped (exit 4): it broke"),
    ],
)  # fmt: skip
def test_train_run_stops_after_a_close_whose_deploy_stopped(
    tmp_path, capsys, monkeypatch, deploy, said
) -> None:
    """488 R13: a `land --close` whose `deploy.state` is anything but `done` stops the loop with
    the change landed; the reason names how it ended and its own last line, its way on is to do
    what its output says, `sdlc.py deployed`, then the landing again; and the exit JSON lists
    each close's deploy."""
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 1 and len(ran) == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"]) == ("close", "002-bb"), stopped
    assert stopped["reason"] == said, stopped
    assert stopped["way_on"] == (
        "do what its output says (sdlc.py status shows its last lines); then sdlc.py deployed "
        f"002; then {factory.train.RERUN}"
    ), stopped
    for word in ("fix", "by hand"):
        assert word not in stopped["way_on"], stopped
    assert out["deploys"] == [{"change": "002-bb", **deploy}]


WAITING = {"state": "waiting", "exit": 77, "line": "make: Error 77", "command": "make deploy 002",
           "tail": {"stdout": [], "stderr": ["make: Error 77"]},
           "person_command": "! make deploy -- 2"}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    ("deploy", "said"),
    [
        (WAITING, "002-bb landed, but its deploy is waiting on you (exit 77): ! make deploy -- 2"),
        ({k: v for k, v in WAITING.items() if k != "person_command"},
         "002-bb landed, but its deploy is waiting on you (exit 77): make: Error 77"),
    ],
)  # fmt: skip
def test_train_run_stops_at_a_waiting_deploy(tmp_path, capsys, monkeypatch, deploy, said) -> None:
    """516 R9: a close whose deploy handed the rest to the person stops the loop, the change
    landed, as a stopped one does: the person's step is owed before the next change lands. Its
    reason says it waits on you, with the person's command, else its own line."""
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 1 and len(ran) == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"]) == ("close", "002-bb"), stopped
    assert stopped["reason"] == said, stopped
    assert out["deploys"] == [{"change": "002-bb", **deploy}]


@pytest.mark.portable
@pytest.mark.parametrize(
    "deploy",
    [
        WAITING,
        {k: v for k, v in WAITING.items() if k != "person_command"},
        {"state": "stopped", "exit": 77, "line": '{"run": "./admin.sh 2"}'},
        {"state": "stopped", "exit": None, "line": "timed out after 1800s"},
        {"state": "stopped", "exit": None, "why": "the push was refused"},
        {"state": "stopped", "exit": None, "why": "its close ended", "started": "t"},
        {"state": "stopped", "exit": 3},
    ],
)
def test_deploy_said_agrees_with_deploy_line(deploy) -> None:
    """516 R9: the train's words for how a deploy ended are `sdlc.py`'s `deploy_line()`'s, for a
    waiting deploy and a stopped one alike: the line opens with `<change>'s deploy ` and them."""
    line = sdlc.deploy_line("002-bb", deploy)
    assert line.startswith(f"002-bb's deploy {factory.train.deploy_said(deploy)}; "), line


@pytest.mark.portable
def test_a_refused_push_and_a_stopped_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    """448 R13, 488 R13: with the push refused too, the stop names both, the push's way first."""
    deploy = {"state": "stopped", "exit": None, "command": "make deploy 002",
              "why": "the push was refused"}  # fmt: skip
    result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    stopped = out["stopped"]
    assert code == 1 and stopped["reason"] == (
        "002-bb landed, but its push was refused and its deploy stopped (never ran: the push was "
        "refused)"
    ), stopped
    assert stopped["way_on"] == (
        "rejected; do what its output says (sdlc.py status shows its last lines); then sdlc.py "
        f"deployed 002; then {factory.train.RERUN}"
    ), stopped


@pytest.mark.portable
def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    """488 R13: a close that ran no deploy (`ran: false`, no state) is no deploy stop."""
    why = "its record holds no deploy to run"
    deploy = {"command": "make deploy 002", "ran": False, "why": why}
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"] is True, out


@pytest.mark.portable
def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"] is True, out
    assert out["deploys"] == [{"change": "002-bb", "state": "done"}]


def test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet(tmp_path, capsys) -> None:
    """555 R2, retiring 527 R28's refusal: with `[git] land = "pr"` on the base branch, `train
    --begin` refuses before it writes its state while `sdlc.py pr-check` finds a prerequisite
    unmet, naming it with its way on."""
    root, _ = _three(tmp_path, n=1)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(_config('[git]\nland = "pr"\n'), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land through a pull request")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
    assert code == 1 and out["refusals"][0].startswith("pr-check: tracker is unmet"), out
    assert factory.read_train(root) is None
