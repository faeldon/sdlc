"""A change held until what it depends on lands (291): `start` reads `depends_on:` and proposes
the open changes whose diffs touch a path the change names, its question puts the hold first, and
`hold`, after the yes, sets `depends_on:` and starts nothing.

Each test builds a scratch host on `main`, the change under test in a worktree of its own, and
the other changes in theirs, as `new --worktree` makes them.
"""

from __future__ import annotations

import subprocess
from datetime import timedelta
from pathlib import Path

import pytest
from factory_helpers import _git, _run, factory

SCRIPT = "plugins/factory/scripts/factory.py"
INTENT = """\
---
id: {id}
slug: {slug}
tier: {tier}
impact:
stage: {stage}
created: 2026-12-07
updated: 2026-12-07
depends_on: {depends}
---

# {id} — {slug}

## Problem

{problem}
"""
SPEC = "# spec\n\n## Requirements\n\nR1. It keeps drafts.\n"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _host(tmp_path: Path) -> Path:
    """A host on `main` holding the factory's script, two READMEs (one basename twice) and a
    docs file, with worktrees ignored."""
    root = tmp_path / "host"
    for rel in (SCRIPT, "README.md", "docs/README.md", "docs/guide.md"):
        _write(root / rel, "text\n")
    _write(root / ".gitignore", ".claude/worktrees/\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _open(
    root: Path, name: str, stage: str = "build", tier: int = 1, depends: str = "",
    problem: str = "Real prose.", edits: tuple[str, ...] = (),
) -> Path:  # fmt: skip
    """Change `name` in a worktree of its own, its intent committed on its branch, then `edits`
    written uncommitted. Its checkout."""
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    ident, slug = name.split("-", 1)
    folder = tree / ".sdlc" / "work" / name
    _write(folder / "intent.md", INTENT.format(
        id=ident, slug=slug, tier=tier, stage=stage, depends=depends, problem=problem))  # fmt: skip
    if tier == 2:
        _write(folder / "spec.md", SPEC)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"wip {name}")
    for rel in edits:
        _write(tree / rel, "edited\n")
    return tree


def _close(root: Path, name: str) -> None:
    _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")


# ---------------------------------------------------------------- R1, R9: depends_on


def _said(waits: list[dict]) -> list[dict]:
    """Each wait's `change` and `why`, as 291 gave them (302 R10)."""
    return [{"change": w["change"], "why": w["why"]} for w in waits]


def _waits(capsys, tree: Path, ident: str = "008") -> dict:
    code, out = _run(capsys, factory.cmd_start, tree, ident, "build")
    assert code == 0, out
    return out


def test_start_reports_what_a_change_waits_on(tmp_path, capsys) -> None:
    """R1: an open change and one shipped but not closed are waited on; a closed one is met; a
    dropped one and one that names nothing are warnings, never a wait; ids by number, never by
    prefix (`28` names 028, never 288)."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    _open(root, "028-near-id")
    _open(root, "289-shipped-one", stage="shipped")
    _open(root, "290-closed-one")
    _close(root, "290-closed-one")
    _open(root, "291-dropped-one", stage="dropped")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288, 289, 290, 291, 777]")
    out = _waits(capsys, tree)
    assert _said(out["waits_on"]) == [
        {"change": "288-open-one", "why": "depends_on"},
        {"change": "289-shipped-one", "why": "depends_on"},
    ], out["waits_on"]
    warned = [w for w in out["warnings"] if "depends_on" in w]
    assert len(warned) == 2, warned
    assert "291" in warned[0] and "dropped" in warned[0], warned
    assert "777" in warned[1] and "no open or closed change" in warned[1], warned
    assert not any("290" in w for w in out["warnings"]), "a closed change is met"
    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "[288, 289, 290, 291, 777]", "[28]"), encoding="utf-8", newline="\n")  # fmt: skip
    assert _said(_waits(capsys, tree)["waits_on"]) == [
        {"change": "028-near-id", "why": "depends_on"}
    ]


def test_start_offers_the_build_once_what_it_waits_on_closed(tmp_path, capsys) -> None:
    """R9: the hold first while the change it waits on is open; once it has its `Close` commit,
    no wait, no hold, and the question as it always was."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    out = _waits(capsys, tree)
    assert out["hold"]["on"] == ["288"] and out["details"].startswith("008-reopen-drafts waits")
    _close(root, "288-open-one")
    out = _waits(capsys, tree)
    assert out["waits_on"] == [] and out.get("hold") is None
    assert out["details"] == _upto(factory.build_question(out, None, []))


# ---------------------------------------------------------------- R2: proposed by overlap


def test_start_proposes_an_open_change_whose_diff_touches_a_named_path(tmp_path, capsys) -> None:
    """R2: a draft naming `factory.py`, unique by basename, proposes the open change editing it,
    with both reasons when it is on `depends_on:` too; a named directory proposes one editing
    under it; never the change itself or one whose diff touches nothing named."""
    root = _host(tmp_path)
    _open(root, "288-edits-script", edits=(SCRIPT,))
    _open(root, "289-edits-guide", edits=("docs/guide.md",))
    _open(root, "290-edits-other", edits=("other.txt",))
    tree = _open(root, "008-reopen-drafts", "design", 2,
                 problem="`factory.py` reads it, and docs/guide.md says so.",
                 edits=(SCRIPT,))  # fmt: skip
    out = _waits(capsys, tree)
    assert _said(out["waits_on"]) == [
        {"change": "288-edits-script", "why": f"edits {SCRIPT}"},
        {"change": "289-edits-guide", "why": "edits docs/guide.md"},
    ], out["waits_on"]
    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "depends_on: \n", "depends_on: [288]\n").replace("docs/guide.md", "`docs/`"),
        encoding="utf-8", newline="\n")  # fmt: skip
    out = _waits(capsys, tree)
    assert _said(out["waits_on"]) == [
        {"change": "288-edits-script", "why": f"depends_on; edits {SCRIPT}"},
        {"change": "289-edits-guide", "why": "edits docs/guide.md"},
    ], out["waits_on"]


def test_a_basename_two_files_share_proposes_nothing(tmp_path, capsys) -> None:
    """R2: `README.md` names two tracked files, so it names neither."""
    root = _host(tmp_path)
    _open(root, "288-edits-readme", edits=("README.md",))
    tree = _open(root, "008-reopen-drafts", "design", 2, problem="The `README.md` says so.")
    assert _waits(capsys, tree)["waits_on"] == []


def test_a_change_waiting_on_this_one_is_never_proposed(tmp_path, capsys) -> None:
    """R2: an open change whose own `depends_on:` names this one would be a cycle."""
    root = _host(tmp_path)
    _open(root, "288-edits-script", depends="[008]", edits=(SCRIPT,))
    tree = _open(root, "008-reopen-drafts", "design", 2, problem="It edits `factory.py`.")
    assert _waits(capsys, tree)["waits_on"] == []


@pytest.mark.portable
def test_named_paths_keeps_only_tracked_paths_and_never_the_change_folders() -> None:
    """R2: a path is a backticked span or a token with a `/` or an extension, kept when tracked,
    a directory when a tracked path sits under it, a bare name when its basename is unique."""
    tracked = [SCRIPT, "README.md", "docs/README.md", "docs/guide.md",
               ".sdlc/work/007-x/intent.md"]  # fmt: skip
    text = (
        "`factory.py` and docs/guide.md, `docs/`, README.md, and/or e.g. `intent.md`, "
        ".sdlc/work/007-x/intent.md, `nothing.py`."
    )
    assert factory.holding.named_paths(tracked, [text]) == ({SCRIPT, "docs/guide.md"}, {"docs"})


# ---------------------------------------------------------------- R3 to R5: the question


def _answers(question: str) -> list[str]:
    return question.rpartition(" (")[2].rstrip(")").split(" / ")


def _upto(question: str) -> str:
    """A long question up to its answers: what `start`'s `details` holds (499 R1)."""
    return question.rpartition(" (")[0]


def _seed_start(tier: int) -> dict:
    """`start`'s run fields as the seed form gives them, without a repo."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
    models = {r: "opus" for r in factory.ROLES}
    return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "seed": "2026-12-07-8",
            "tier": tier, "slug": "keep-drafts", "spec": tier == 2, "base": "main",
            "models_at": {"light": models, "full": models}}  # fmt: skip


WAITS = [{"change": "288-open-one", "why": "depends_on"},
         {"change": "290-edits-script", "why": f"edits {SCRIPT}"}]  # fmt: skip


OLD_HOLD = "starts no agent"
APPROVES = (
    "once they have all closed, this answer starts {what} with no second question; it stops and "
    "asks instead if fresh can't bring the change up to date, if the base branch's factory config "
    "or gate has changed, or if a change it waits on was dropped."
)


def test_a_held_question_approves_the_run(tmp_path, capsys) -> None:
    """303 R1 (291 R3): on each of the four forms the hold comes first, worded as approving the
    run (`yes, build once …`, or `yes, draft the spec once …` with `spec_on_release`), `yes`
    second, the rest in their order, cut to four; the plain hold is last on `typed`; the hold
    names what it approves and the run's digest."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "plan", 1, depends="[288]")
    out = _waits(capsys, tree)
    hold = out["hold"]
    run = factory.run_digest(factory._run_fields(tree, 1), None, [])
    assert hold == {"on": ["288"], "answer": "yes, build once 288 land",
                    "plain": "hold until 288 land, then ask me",
                    "typed": ["hold until 288 land, then ask me"], "first": True,
                    "approves": "build", "run": run}, hold  # fmt: skip
    assert out["details"].startswith(
        "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
        "on its depends_on:; " + APPROVES.format(what="this run") + " Or run the factory on "
        "008-reopen-drafts: the builder plans and builds it"
    ), out["details"]
    assert OLD_HOLD not in out["details"]
    assert _answers(out["question"]) == [
        "yes, build once 288 land",
        "yes",
        "show the details",
        "change the reviewers or rounds",
    ]
    assert out["typed"] == ["no", "hold until 288 land, then ask me"], out["typed"]

    root = _host(tmp_path / "spec")
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "plan", 2, depends="[288]")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
    _write(folder / "runs" / "spec-draft.md", SPEC)
    out = _waits(capsys, tree)
    assert out["spec"] and out["details"].startswith("008-reopen-drafts waits on 288"), out
    assert "Or write this spec and run the factory on 008-reopen-drafts" in out["details"]
    assert OLD_HOLD not in out["details"]
    assert _answers(out["question"]) == [
        "yes, build once 288 land",
        "yes",
        "show the details",
        "revise a requirement",
    ]
    assert out["typed"] == [
        "change the reviewers or rounds", "no", "hold until 288 land, then ask me"
    ]  # fmt: skip
    # The spec is written before the hold, so the hold approves the build.
    assert out["hold"]["typed"] == ["no", "hold until 288 land, then ask me"], out["hold"]
    assert out["hold"]["approves"] == "build"
    assert out["hold"]["run"] == factory.run_digest(factory._run_fields(tree, 2), None, [])

    for tier, last, typed in ((2, "revise a requirement", "change the tier"),
                              (1, "change the tier", "no")):  # fmt: skip
        start = _seed_start(tier)
        plain = factory.seed_question(start, None, [], None, "self", "local")
        question, hold = factory.holding.held_question(
            plain, WAITS, "NNN-keep-drafts", seed=True, run="abc"
        )
        assert question.startswith(
            "NNN-keep-drafts waits on 288-open-one (depends_on) and 290-edits-script (edits "
            f"{SCRIPT}), not yet closed: the hold still opens the change (its number, worktree, "
            "issue and setup, and a Tier 2's spec), sets 288 and 290 on its depends_on:; "
            + APPROVES.format(what="this run")
            + " Or open 2026-12-07-8 as Tier"
        ), question
        assert _answers(question) == [
            "yes, build once 288 and 290 land",
            "yes",
            "edit the intent",
            last,
        ]
        assert hold == {"on": ["288", "290"], "answer": "yes, build once 288 and 290 land",
                        "plain": "hold until 288 and 290 land, then ask me",
                        "typed": [typed, "hold until 288 and 290 land, then ask me"],
                        "first": True, "approves": "build", "run": "abc"}  # fmt: skip

    plain = factory.seed_question(_seed_start(2), None, [], None, "self", "local")
    question, hold = factory.holding.held_question(
        plain, WAITS[:1], "NNN-keep-drafts", seed=True, spec_on_release=True, run="abc"
    )
    assert (
        APPROVES.format(what="only the spec-writer, whose draft is still shown and asked,")
        in question
    ), question
    assert OLD_HOLD not in question
    assert _answers(question) == [
        "yes, draft the spec once 288 land", "draft the spec now", "edit the intent",
        "change the tier"]  # fmt: skip
    assert hold["approves"] == "spec" and hold["run"] == "abc", hold
    assert hold["typed"] == ["hold until 288 land, then ask me"], hold

    # No wait in the same code (592): `yes` first and recommended, the hold second, only the
    # plain hold typed.
    question, hold = factory.holding.held_question(
        plain, [{"change": "290-edits-script", "why": "edits x", "hold": False}],
        "NNN-keep-drafts", seed=True, run="abc",
    )  # fmt: skip
    assert _answers(question)[:2] == ["yes", "yes, build once 290 land"], question
    assert hold["first"] is False and hold["recommended"] == "yes", hold
    assert hold["typed"][-1] == "hold until 290 land, then ask me", hold
    assert "yes, build once 290 land" not in hold["typed"], hold
    assert OLD_HOLD not in question


RUN_FIELDS = {
    "tier": 2, "reviewers": ["code"], "rounds": 3,
    "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
    "models_at": {"full": {"builder": "opus"}, "light": {"builder": "opus"}},
    "max_runs": 20, "mode": "auto", "ui": {}, "change": "ignored", "head": "ignored",
}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize("field", [
    "tier", "check", "sensitive", "reviewers", "rounds", "light", "models_at", "max_runs", "mode",
    "ui",
])  # fmt: skip
def test_the_run_digest_names_every_field_the_question_names(field) -> None:
    """303 R2: a change to any one field the question and preview name changes the digest; a field
    they don't name changes nothing, and neither does key order."""
    check, sensitive = "./check.sh", ["scripts/"]
    digest = factory.run_digest(RUN_FIELDS, check, sensitive)
    assert len(digest) == 64
    other = {"tier": 1, "reviewers": ["code", "test"], "rounds": 2,
             "light": {**RUN_FIELDS["light"], "rounds": 1},
             "models_at": {"full": {"builder": "sonnet"}, "light": {"builder": "opus"}},
             "max_runs": 21, "mode": "acceptEdits", "ui": {"serve": "npm run dev"}}  # fmt: skip
    if field == "check":
        assert factory.run_digest(RUN_FIELDS, "make check", sensitive) != digest
    elif field == "sensitive":
        assert factory.run_digest(RUN_FIELDS, check, ["docs/"]) != digest
    else:
        assert factory.run_digest({**RUN_FIELDS, field: other[field]}, check, sensitive) != digest
    rest = {**RUN_FIELDS, "change": "other", "head": "abc"}
    assert factory.run_digest(dict(reversed(list(rest.items()))), check, sensitive) == digest


@pytest.mark.portable
def test_the_run_digest_covers_the_round_check_when_set() -> None:
    """321: a build round's gate command is part of the run a yes approves, so a changed
    `round_check` changes the digest; unset, the digest is what it was before the key."""
    check, sensitive = "./check.sh", ["scripts/"]
    before = factory.run_digest(RUN_FIELDS, check, sensitive)
    assert factory.run_digest(RUN_FIELDS, check, sensitive, None) == before
    fast = factory.run_digest(RUN_FIELDS, check, sensitive, "./round-check.sh")
    assert fast != before
    assert factory.run_digest(RUN_FIELDS, check, sensitive, "make quick") not in (fast, before)


def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    """R4: with nothing waited on, and on a rerun at `build`, an upgraded run or a restart even
    with a wait, no hold, and the question and preview the plain functions give."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2)
    out = _waits(capsys, tree)
    assert out["waits_on"] == [] and out["hold"] is None
    assert out["details"] == _upto(factory.build_question(out, None, []))
    assert out["preview"] == factory.build_preview(out, None, None, [])

    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "depends_on: [288]\n")
    intent.write_text(text.replace("stage: design", "stage: build"), encoding="utf-8")
    out = _waits(capsys, tree)
    assert out["waits_on"] and out["hold"] is None, out
    assert out["details"] == _upto(factory.build_question(out, None, []))
    assert out["preview"] == factory.build_preview(out, None, None, [])

    intent.write_text(text.replace("stage: design", "stage: plan"), encoding="utf-8")
    upgrade = {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"}
    monkeypatch.setattr(factory, "read_upgrade", lambda folder: (upgrade, None))
    out = _waits(capsys, tree)
    assert out["upgraded"] and out["waits_on"] and out["hold"] is None, out
    assert out["details"] == _upto(factory.build_question(out, None, []))
    monkeypatch.undo()

    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8")
    restart = {"archive": "decision-1.md", "round": 3}
    monkeypatch.setattr(factory, "restart_state", lambda folder: (restart, None))
    out = _waits(capsys, tree)
    assert out["restart"] and out["waits_on"] and out["hold"] is None, out
    assert out["details"] == _upto(factory.build_question(out, None, []))
    assert out["preview"] == factory.build_preview(out, None, None, [])


def test_the_preview_names_each_wait(tmp_path, capsys) -> None:
    """R5: a held preview opens with a `Waits on:` line for each wait, the seed's too, and is
    still cut to `PREVIEW_LINES`."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    out = _waits(capsys, tree)
    assert out["preview"] == (
        "Waits on: 288-open-one (depends_on)\n" + factory.build_preview(out, None, None, [])
    )
    many = [{"change": f"{n}-x", "why": "depends_on"} for n in range(300, 360)]
    lines = factory.build_preview(out, None, None, [], waits=many).splitlines()
    assert len(lines) == factory.PREVIEW_LINES + 1 and lines[0] == "Waits on: 300-x (depends_on)"
    draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="[288]",
                          problem="Keep them.")  # fmt: skip
    seed = factory.seed_preview(draft, None, _seed_start(1), None, waits=WAITS)
    assert seed.startswith(
        f"Waits on: 288-open-one (depends_on)\nWaits on: 290-edits-script (edits {SCRIPT})\nid: NNN"
    ), seed


# ---------------------------------------------------------------- R6, R7: hold


def _held_tree(tmp_path: Path, depends: str = "[288]", stage: str = "design") -> Path:
    root = _host(tmp_path)
    _open(root, "288-open-one")
    _open(root, "290-open-two")
    tree = _open(root, "008-reopen-drafts", stage, 2, depends=depends)
    return tree


def _files(folder: Path) -> dict[str, bytes]:
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file()}  # fmt: skip


def test_hold_writes_depends_on_in_place_and_starts_nothing(tmp_path, capsys) -> None:
    """R6: `hold` sets `depends_on:` to the union, ascending, editing that one line (or adding one
    before the closing `---`), writes `runs/held.md`, and nothing else: no session, no commit, no
    stage moved; a rerun with the same ids changes no byte."""
    tree = _held_tree(tmp_path, depends="[290]")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    intent = folder / "intent.md"
    before, head = intent.read_text(encoding="utf-8"), _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    assert code == 0 and out["depends_on"] == ["288", "290"], out
    after = intent.read_text(encoding="utf-8")
    assert after == before.replace("depends_on: [290]\n", "depends_on: [288, 290]\n")
    assert after.startswith("---\nid: 008\n") and "stage: design\n" in after
    record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
    assert record.startswith("HELD: 288, 290\nSINCE: 20"), record
    assert factory.run_records.held(folder) == ["288", "290"]
    assert not list(folder.glob("runs/*.sessions"))
    assert _git(tree, "rev-parse", "HEAD") == head
    files = _files(folder)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288,290")
    assert code == 0 and _files(folder) == files, "a rerun with the same ids changes nothing"

    tree = _held_tree(tmp_path / "none", depends="")
    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "")
    intent.write_text(text, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "8", "290")
    assert code == 0, out
    assert intent.read_text(encoding="utf-8") == text.replace(
        "updated: 2026-12-07\n---\n", "updated: 2026-12-07\ndepends_on: [290]\n---\n"
    )


@pytest.mark.parametrize("case", [
    "autopilot", "autopilot-approves", "autopilot-release", "autopilot-wait", "no change", "stage",
    "empty", "itself", "closed", "dropped", "unknown", "run changed", "approves without run",
    "run without approves", "approves off its stage", "spec off plan",
])  # fmt: skip
def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
    """291 R7: each case refuses, writing nothing; an id `start` wouldn't wait on now says to run
    `start` again. 303 R3: an approving hold whose run changed since it was shown, or whose
    approval doesn't fit the change's stage, is refused too. 303 R12: every form of `hold` is
    refused under a live autopilot run."""
    stage = {"stage": "build", "approves off its stage": "plan"}.get(case, "design")
    tree = _held_tree(tmp_path, stage=stage)
    root = tmp_path / "host"
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    ident, on = "008", "290"
    run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    kw: dict = {}
    if case.startswith("autopilot"):
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        kw = {"autopilot-approves": {"approves": "build", "run": run},
              "autopilot-release": {"release": True},
              "autopilot-wait": {"wait": True}}.get(case, {})  # fmt: skip
        if kw.get("release") or kw.get("wait"):
            on = None
    elif case == "run changed":
        kw = {"approves": "build", "run": "0" * 64}
    elif case == "approves without run":
        kw = {"approves": "build"}
    elif case == "run without approves":
        kw = {"run": run}
    elif case == "approves off its stage":
        kw = {"approves": "build", "run": run}  # a Tier 2 at plan: its spec isn't written yet
    elif case == "spec off plan":
        kw = {"approves": "spec", "run": run}  # at design: its spec is written
    elif case == "no change":
        ident = "099"
    elif case == "empty":
        on = " , "
    elif case == "itself":
        on = "8"
    elif case == "closed":
        _close(root, "290-open-two")
    elif case == "dropped":
        _open(root, "291-dropped-one", stage="dropped")
        on = "291"
    elif case == "unknown":
        on = "777"
    files = _files(folder)
    code, out = _run(capsys, lambda *a: factory.holding.cmd_hold(*a, **kw), tree, ident, on)
    assert code == 1 and out["refusals"], out
    assert _files(folder) == files, "a refusal writes nothing"
    if case in ("closed", "dropped", "unknown", "run changed"):
        assert "run start 008 again" in out["refusals"][0], out
    if case == "run changed":
        assert "the run changed since it was shown" in out["refusals"][0], out
    if case.startswith("autopilot"):
        assert out["refusals"] == ["a hold is the person's answer: never under autopilot"], out


def _approved(tmp_path: Path, capsys, on: str = "288", stage: str = "design") -> tuple:
    """`_held_tree()` held on `on` by the hold `start` offered, its run approved: the host, the
    change's checkout and folder, and `start`'s `hold`."""
    tree = _held_tree(tmp_path, depends=f"[{on}]", stage=stage)
    hold = _waits(capsys, tree)["hold"]
    code, out = _run(
        capsys, factory.holding.cmd_hold, tree, "008", on, hold["approves"], hold["run"]
    )
    assert code == 0, out
    return tmp_path / "host", tree, tree / ".sdlc" / "work" / "008-reopen-drafts", hold


def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys, monkeypatch) -> None:
    """303 R3: `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, vouched
    by the records ledger; a rerun with the same ids, approval and run changes no byte; without
    `--approves` the record is 291's two lines and 650's `KINDS:`."""
    root, tree, folder, hold = _approved(tmp_path, capsys)
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert lines[0] == "HELD: 288" and lines[1].startswith("SINCE: 20"), lines
    assert lines[2:] == ["KINDS: 288 dependency", "APPROVES: build", f"RUN: {hold['run']}"], lines
    assert factory.vouched(tree, folder, folder / "runs" / "held.md")
    assert (
        factory.run_records.held(folder) == ["288"]
        and factory.run_records.held_approves(folder) == "build"
    )
    files = _files(folder)
    # An hour on, so a record written again would carry another `SINCE:`.
    later = factory._clock() + timedelta(hours=1)
    monkeypatch.setattr(factory, "_clock", lambda: later)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", hold["run"])
    assert code == 0 and _files(folder) == files, "a rerun changes no byte"

    tree = _held_tree(tmp_path / "plain")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    assert code == 0, out
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 3 and lines[0] == "HELD: 288", lines
    assert lines[2] == "KINDS: 288 dependency", lines
    assert factory.run_records.held_approves(folder) is None


def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
    """303 R4: a record in 291's two-line form approves nothing: `start` gives `released: null`
    and the question it gives today, while the wait is open and once it has closed."""
    tree = _held_tree(tmp_path)
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    _write(folder / "runs" / "held.md", "HELD: 288\nSINCE: 2026-12-07T05:00:00Z\n")
    out = _waits(capsys, tree)
    assert out["released"] is None and out["hold"]["on"] == ["288"], out
    assert out["details"].startswith("008-reopen-drafts waits on 288-open-one"), out["details"]
    _close(tmp_path / "host", "288-open-one")
    out = _waits(capsys, tree)
    assert out["released"] is None and out["hold"] is None, out
    assert out["details"] == _upto(factory.build_question(out, None, []))


# ---------------------------------------------------------------- 302: a hold by overlap's degree


@pytest.mark.portable
def test_named_symbols_reads_spans_and_never_a_path() -> None:
    """302 R2: identifiers and dotted names in backticks (their last part, `()` dropped), `#`
    spans without their `#`s, and single-asterisk italics as section names; never a tracked
    path, nor bold."""
    tracked = [SCRIPT, "docs/guide.md"]
    text = (
        "`waits_on()` reads `factory.holding.held`, and `## Requirements` says so; see *Writing a "
        "tracker* in `factory.py` and `docs/guide.md`, never **Bold** or `a b`, nor `*` or `*`."
    )
    found = factory.holding.named_symbols([text], tracked)
    assert found == {"waits_on", "held", "Requirements", "Writing a tracker"}, found
    # An italic wrapped across one line, and one holding a code span, its backticks dropped; a
    # `*` inside code opens nothing, and a blank line ends an italic.
    wrapped = (
        "It edits *Writing a\nguide* and *`.sdlc/work/` and worktrees*, and *The `held` "
        "record*, with `a*b` and `c*d`.\n\n*Not\n\nan italic*"
    )
    found = factory.holding.named_symbols([wrapped], tracked)
    assert found == {"Writing a guide", ".sdlc/work/ and worktrees", "The held record",
                     "held"}, found  # fmt: skip


PY = """\
import os

FILES = [
    "a.py",
    "b.py",
]
LIMIT: int = 3


def outer():
    # a comment
    def inner():
        return 1

    return inner


@decorated
def named_fn(x):
    return x + 1


class Kept:
    def method(self):
        TEXT = \"\"\"
not code
\"\"\"
        return TEXT
"""

MD = """\
# Guide

Intro.

## Writing a tracker

It writes.

### A detail

More.

## Next section

```sh
# not a heading
```
"""


@pytest.mark.portable
def test_symbol_spans_cover_defs_assignments_and_sections() -> None:
    """302 R3: a def, class or function runs to the line before the next line no deeper; a
    top-level assignment covers its multi-line literal; a `##` section covers the `###` under it
    and ends before the next `##`; a fenced `#` is no heading."""
    spans = {name: (a, b) for name, a, b in factory.holding.symbol_spans("src/x.py", PY)}
    assert spans["FILES"] == (3, 6), spans
    assert spans["LIMIT"] == (7, 9), spans
    assert spans["outer"] == (10, 17), spans
    assert spans["inner"] == (12, 14), spans
    assert spans["named_fn"] == (18, 22), spans
    assert spans["Kept"] == (23, 28), spans
    assert spans["method"] == (24, 28), spans
    assert "os" not in spans and "TEXT" not in spans, spans
    md = {name: (a, b) for name, a, b in factory.holding.symbol_spans("docs/guide.md", MD)}
    assert md == {"Guide": (1, 17), "Writing a tracker": (5, 12), "A detail": (9, 12),
                  "Next section": (13, 17)}, md  # fmt: skip
    assert factory.holding.symbol_spans("x.toml", "name = 1\n") == [], "a data file has no spans"
    js = "export function heat() {\n  return 1;\n}\n\nfunction cool() {}\n"
    assert factory.holding.symbol_spans("x.js", js) == [("heat", 1, 4), ("cool", 5, 5)]
    quoted = "QUOTE = r\"'''\"\n\n\ndef after():  # a ''' here\n    return 1\n"
    assert [s[0] for s in factory.holding.symbol_spans("q.py", quoted)] == ["QUOTE", "after"], (
        "a triple quote inside a one-line string or a comment opens nothing"
    )


@pytest.mark.portable
def test_a_heading_matches_a_section_or_a_whole_word() -> None:
    """302 R3: a heading matches a named section with case aside and `` ` `` and `*` dropped, or
    holds a named symbol as a whole word, never as part of one; code matches by name alone."""
    names = factory.holding._names_span
    assert names({"writing a tracker"}, "Writing A `Tracker`", "docs/guide.md")
    assert names({"Writing a tracker"}, "*Writing* a tracker", "docs/guide.md")
    assert names({"waits_on"}, "How `waits_on()` decides", "docs/guide.md")
    assert not names({"waits_on"}, "How waits_onward decides", "docs/guide.md")
    assert not names({"waits_on"}, "How waits_on decides", "src/x.py"), "code: by name alone"
    assert names({"waits_on"}, "waits_on", "src/x.py")


@pytest.mark.portable
def test_a_hunk_is_read_at_its_old_lines() -> None:
    """302 R4: a hunk's old side, an insertion (`-a,0`) at old line `a`, a bare `-a` one line."""
    diff = "@@ -5,0 +6,2 @@ def f\n+x\n@@ -3 +3 @@\n-a\n+b\n@@ -12,3 +12 @@\n"
    assert factory.holding._hunks(diff) == [(5, 5), (3, 3), (12, 14)]


RUN_STATE = "def named_fn(x):\n    return x + 1\n\n\ndef other_fn(y):\n    return y * 2\n"
EVIDENCE = 'FILES = [\n    "a.md",\n]\n\n\ndef heat():\n    return 1\n'
GUIDE = (
    "# Guide\n\n## Writing a tracker\n\nIt writes and it reads\nwhat it was given.\n\n"
    "## Next section\n\nMore.\n"
)


def _code_host(tmp_path: Path, sensitive: str = "", extra: dict[str, bytes] | None = None) -> Path:
    """`_host()` with two code files and a guide of sections on `main`, `extra` files (path to
    bytes) beside them, and `sensitive` as its `[review] sensitive` when given."""
    root = _host(tmp_path)
    _write(root / "src" / "run_state.py", RUN_STATE)
    _write(root / "src" / "evidence.py", EVIDENCE)
    _write(root / "docs" / "guide.md", GUIDE)
    for rel, data in (extra or {}).items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(data)
    if sensitive:
        _write(root / ".sdlc" / "config.toml", f'[review]\nsensitive = ["{sensitive}"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "code")
    return root


def _wait(
    tmp_path: Path, capsys, problem: str, edits: dict[str, str | bytes | None],
    depends: str = "", sensitive: str = "", extra: dict[str, bytes] | None = None,
    config: tuple[tuple[str, str], ...] = (), commit: bool = False,
) -> list[dict]:  # fmt: skip
    """The waits `start` gives 008, whose intent says `problem`, while 288 has `edits` (path to
    new text, or bytes, or None to delete it) in its worktree, uncommitted unless `commit`, with
    each of `config` set in the repo's git config."""
    root = _code_host(tmp_path, sensitive, extra)
    for key, value in config:
        _git(root, "config", key, value)
    other = _open(root, "288-open-one")
    for rel, text in edits.items():
        if text is None:
            (other / rel).unlink()
        elif isinstance(text, bytes):
            (other / rel).write_bytes(text)
        else:
            _write(other / rel, text)
    if commit:
        _git(other, "commit", "-q", "-am", "edit")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends=depends, problem=problem)
    return _waits(capsys, tree)["waits_on"]


SAME = "It changes `src/run_state.py`'s `named_fn()`."
EDIT_NAMED = {"src/run_state.py": RUN_STATE.replace("x + 1", "x + 2")}
EDIT_OTHER = {"src/run_state.py": RUN_STATE.replace("y * 2", "y * 3")}
REWRAP = {"docs/guide.md": GUIDE.replace("and it reads\nwhat", "and\nit reads what")}
NAMES_SECTION = "It rewrites *Writing a tracker* in `docs/guide.md`."


def test_an_edits_wait_carries_its_overlap(tmp_path, capsys) -> None:
    """302 R1: an `edits` wait keeps `change` and `why` as 291 gave them, and gains `hold` and
    one `overlap` entry per shared path, each field there."""
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED)
    assert (wait["change"], wait["why"]) == ("288-open-one", "edits src/run_state.py"), wait
    assert wait["hold"] is False, "460 R3: the same code is measured, and never holds"
    assert wait["overlap"] == [{
        "path": "src/run_state.py", "added": 1, "removed": 1, "lines": 6,
        "layout_only": False, "named": ["named_fn"], "touched": ["named_fn"],
        "sensitive": False, "unread": False,
    }], wait["overlap"]  # fmt: skip


def test_a_named_function_the_open_change_edits_is_touched(tmp_path, capsys) -> None:
    """302 R4: an edit inside the named function touches it; one inside another function of the
    same file touches nothing named."""
    [wait] = _wait(tmp_path / "a", capsys, SAME, EDIT_NAMED)
    assert wait["overlap"][0]["touched"] == ["named_fn"], wait
    [wait] = _wait(tmp_path / "b", capsys, SAME, EDIT_OTHER)
    assert wait["overlap"][0]["named"] == ["named_fn"], wait
    assert wait["overlap"][0]["touched"] == [], wait


def test_a_rewrap_is_layout_only(tmp_path, capsys) -> None:
    """302 R5: the texts name a section the open change only rewraps: layout only, no hold."""
    [wait] = _wait(tmp_path, capsys, NAMES_SECTION, REWRAP)
    [measure] = wait["overlap"]
    assert measure["layout_only"] is True and measure["touched"] == [], measure
    assert measure["named"] == ["Writing a tracker"], measure
    assert wait["hold"] is False, wait


def test_a_hold_is_offered_only_for_depends_on(tmp_path, capsys) -> None:
    """460 R1: a file named only as a list entry (2026-12-07's `evidence.py`), a named file whose
    named function the open change leaves alone (`run_state.py`), a rewrap, and the named
    function or section edited (the same code, still on `touched`) don't hold; `depends_on:`
    with no shared path does."""
    heat = {"src/evidence.py": EVIDENCE.replace("return 1", "return 2")}
    [wait] = _wait(tmp_path / "list", capsys, "Heat files: `src/evidence.py`, `a.md`.", heat)
    assert wait["overlap"][0]["named"] == [] and wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "other", capsys, SAME, EDIT_OTHER)
    assert wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "rewrap", capsys, NAMES_SECTION, REWRAP)
    assert wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "same", capsys, SAME, EDIT_NAMED)
    assert _touched(wait) == (["named_fn"], False), wait
    [wait] = _wait(tmp_path / "dep", capsys, "Nothing named.", {}, depends="[288]")
    assert wait == {"change": "288-open-one", "why": "depends_on", "hold": True}, wait
    edited = {"docs/guide.md": GUIDE.replace("It writes", "It now writes")}
    [wait] = _wait(tmp_path / "section", capsys, NAMES_SECTION, edited)
    assert _touched(wait) == (["Writing a tracker"], False), wait


def _touched(wait: dict) -> tuple[list[str], bool]:
    return wait["overlap"][0]["touched"], wait["hold"]


SHIFT = "import os\nimport sys\n\n\n"


def test_the_diff_is_read_against_the_fork_in_its_old_lines(tmp_path, capsys) -> None:
    """302 R4: an edit committed on the open change's branch counts, as an uncommitted one does;
    the spans are read from the file at the fork, so lines inserted above `named_fn` move
    nothing; a pure insertion inside `named_fn` touches it."""
    [wait] = _wait(tmp_path / "committed", capsys, SAME, EDIT_NAMED, commit=True)
    assert _touched(wait) == (["named_fn"], False), wait
    body = SHIFT + RUN_STATE.replace("x + 1", "x + 2")
    [wait] = _wait(tmp_path / "shift-named", capsys, SAME, {"src/run_state.py": body})
    assert _touched(wait) == (["named_fn"], False), wait
    other = SHIFT + RUN_STATE.replace("y * 2", "y * 3")
    [wait] = _wait(tmp_path / "shift-other", capsys, SAME, {"src/run_state.py": other})
    assert _touched(wait) == ([], False), wait
    inserted = RUN_STATE.replace("    return x + 1\n", "    y = x\n    return x + 1\n")
    [wait] = _wait(tmp_path / "insert", capsys, SAME, {"src/run_state.py": inserted})
    assert _touched(wait) == (["named_fn"], False), wait


def test_a_users_diff_config_changes_no_hunk(tmp_path, capsys) -> None:
    """302 R4: an external diff and `color.ui=always` in the repo's config still give the hunks,
    so the named function edited is touched (shown, and holding nothing since 460)."""
    config = (("diff.external", "true"), ("color.ui", "always"))
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED, config=config)
    assert _touched(wait) == (["named_fn"], False), wait


def test_an_unread_path_holds_and_a_deleted_one_is_measured(tmp_path, capsys) -> None:
    """460 R2 (302's edge cases): a shared path the open change deleted touches every named span
    it had, and holds nothing; one git can't read (not UTF-8 at the fork) is `unread` and holds;
    with no fork, `unread`."""
    [wait] = _wait(tmp_path / "deleted", capsys, SAME, {"src/run_state.py": None})
    assert _touched(wait) == (["named_fn"], False), wait
    latin = {"src/latin.py": b"def caf\xe9():\n    return 1\n"}
    [wait] = _wait(tmp_path / "unread", capsys, "It edits `src/latin.py`.",
                   {"src/latin.py": b"def caf\xe9():\n    return 2\n"}, extra=latin)  # fmt: skip
    assert wait["overlap"][0]["unread"] is True and wait["hold"] is True, wait
    measure = factory.holding.overlap_of(tmp_path, None, "src/run_state.py", {"named_fn"}, [])
    assert measure["unread"] is True, measure


def _measure(path: str = "src/run_state.py", **fields) -> dict:
    base = {"path": path, "added": 1, "removed": 1, "lines": 6, "layout_only": False,
            "named": [], "touched": [], "sensitive": False, "unread": False}  # fmt: skip
    return {**base, **fields}


def test_each_wait_is_shown_with_its_measure(tmp_path, capsys) -> None:
    """302 R7: `why`, then each shared path's size and kind, `; sensitive` where the base
    branch's `[review] sensitive` names it; a wait with no overlap is its `why` alone."""
    why = "edits src/run_state.py"
    cases = [
        (_measure(named=["named_fn"], touched=["named_fn"]), "same code: named_fn"),
        (_measure(layout_only=True, named=["named_fn"]), "layout only"),
        (_measure(), "mentioned only"),
        (_measure(named=["named_fn", "other_fn"]), "names named_fn and other_fn, untouched"),
    ]
    for measure, kind in cases:
        text = factory.holding.wait_text({"change": "288-x", "why": why, "overlap": [measure]})
        assert text == f"{why}: src/run_state.py +1 -1 of 6 lines, {kind}", text
    overlap = [_measure("a.py", sensitive=True), _measure("b.py", unread=True)]
    two = {"change": "288-x", "why": "depends_on; edits a.py, b.py", "overlap": overlap}
    assert factory.holding.wait_text(two) == (
        "depends_on; edits a.py, b.py: a.py +1 -1 of 6 lines, mentioned only; sensitive | "
        "b.py unread"
    )
    assert factory.holding.wait_text({"change": "288-x", "why": "depends_on"}) == "depends_on"
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER, sensitive="src/*")
    assert wait["overlap"][0]["sensitive"] is True and wait["hold"] is False, "never decides"
    assert factory.holding.wait_lines([wait]) == [
        f"Waits on: 288-open-one ({why}: src/run_state.py +1 -1 of 6 lines, names named_fn, "
        "untouched; sensitive)"
    ]


RECOMMEND_YES = (
    "Recommended: yes, since the landing train absorbs the overlap with {changes}: a resolve "
    "takes minutes, a hold hours."
)


def test_a_same_code_overlap_recommends_yes_and_still_names_the_same_code(tmp_path, capsys) -> None:
    """650 R1 (592, 460 R4): with an overlap in the same code and no `depends_on:`, `hold` is
    given with `first` false and `recommended` `yes`: the dialog offers `yes` first and the hold
    second, then `show the details`; the hold is on no `typed`, its plain hold is; the question
    says the overlap is in the same code as the open change's named function, never `not in the
    same code`, and that the train absorbs it; the preview opens with its `Waits on:` line; a
    seed's held question the same."""
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED)
    tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
    out = _waits(capsys, tree)
    hold = out["hold"]
    assert hold["first"] is False and hold["on"] == ["288"], hold
    assert hold["recommended"] == "yes", hold
    assert hold["answer"] not in hold["typed"] and hold["typed"][-1] == hold["plain"], hold
    plain = factory.build_question(out, None, [])
    assert _answers(out["question"]) == [
        "yes", "yes, build once 288 land", "show the details", "change the reviewers or rounds"
    ], out["question"]  # fmt: skip
    assert out["typed"] == ["no", hold["plain"]], out["typed"]
    assert out["details"].endswith(_upto(plain)), out["details"]
    measure = factory.holding.wait_text(wait)
    assert "same code: named_fn" in measure, measure
    approves = APPROVES.format(what="this run")
    assert out["details"].startswith(
        f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
        "as 288-open-one's named_fn: the landing train absorbs that, or `yes, build once 288 "
        f"land` holds it instead: the hold sets 288 on its depends_on:; {approves} "
        + RECOMMEND_YES.format(changes="288-open-one")
        + " "
    ), out["details"]
    assert "not in the same code" not in out["details"], out["details"]
    assert "in the same code as 288-open-one's named_fn" in out["question"], "499 R4"
    assert RECOMMEND_YES.format(changes="288-open-one") in out["question"], "the short form"
    assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

    for tier in (1, 2):
        seed_plain = factory.seed_question(_seed_start(tier), None, [], None, "self", "local")
        question, hold = factory.holding.held_question(
            seed_plain, [wait], "NNN-keep-drafts", seed=True
        )
        assert _answers(question)[:2] == ["yes", hold["answer"]], question
        assert hold["recommended"] == "yes" and hold["first"] is False, hold
        assert RECOMMEND_YES.format(changes="288-open-one") in question, question
        assert hold["typed"][-1] == hold["plain"] and hold["answer"] not in hold["typed"], hold
        assert question.startswith(
            f"NNN-keep-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
            "as 288-open-one's named_fn: the landing train absorbs that, or"
        ), question
        assert "not in the same code" not in question, question


def test_a_mixed_wait_holds_only_on_depends_on(tmp_path, capsys) -> None:
    """460 R6 (302 R8): with a `depends_on:` wait (288) and an overlap in the same code (289),
    the hold is first, on 288 alone, `yes` second, and 289 is named after the clause with its
    measure, in the same code, as an overlap the landing train absorbs; an overlap that isn't
    the same code (290) is still worded `not in the same code`."""
    root = _code_host(tmp_path)
    _open(root, "288-open-one")
    _write(_open(root, "289-open-two") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]",
                 problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
    out = _waits(capsys, tree)
    assert [w["hold"] for w in out["waits_on"]] == [True, False], out["waits_on"]
    hold = out["hold"]
    assert hold["on"] == ["288"] and hold["first"] is True, hold
    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]
    clause = out["details"].partition(" Or ")[0]
    assert clause.startswith("008-reopen-drafts waits on 288-open-one (depends_on)"), clause
    measure = factory.holding.wait_text(out["waits_on"][1])
    assert clause.endswith(
        f" It also overlaps 289-open-two ({measure}), in the same code as 289-open-two's "
        "named_fn: the landing train absorbs that."
    ), clause

    heat = EVIDENCE.replace("return 1", "return 2")
    _write(_open(root, "290-open-three") / "src" / "evidence.py", heat)
    out = _waits(capsys, tree)
    assert out["hold"]["on"] == ["288"] and out["hold"]["first"] is True, out["hold"]
    clause = out["details"].partition(" Or ")[0]
    assert clause.endswith(
        f" It also overlaps 289-open-two ({measure}), in the same code as 289-open-two's "
        "named_fn, and 290-open-three (edits src/evidence.py: src/evidence.py +1 -1 of 7 lines, "
        "mentioned only), not in the same code: the landing train absorbs that."
    ), clause


def test_a_small_overlap_offers_yes_first_and_the_hold_second(tmp_path, capsys) -> None:
    """592 (302 R9): with waits and none in the same code, `hold` is given, `first` false and
    `recommended` `yes`: the question names each overlap with its measure, says the train absorbs
    it or `hold.answer` holds it, and why `yes` is recommended; the dialog offers `yes` first and
    the hold second, the plain hold typed; the preview opens with a `Waits on:` line, for a change
    and for a seed."""
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER)
    tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
    out = _waits(capsys, tree)
    hold = out["hold"]
    plain_hold = "hold until 288 land, then ask me"
    run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                    "typed": [plain_hold], "first": False, "recommended": "yes",
                    "approves": "build", "run": run}, hold  # fmt: skip
    plain = factory.build_question(out, None, [])
    assert _answers(out["question"]) == [
        "yes", "yes, build once 288 land", "show the details", "change the reviewers or rounds"
    ], out["question"]  # fmt: skip
    assert out["typed"] == ["no", plain_hold], out["typed"]
    assert RECOMMEND_YES.format(changes="288-open-one") in out["question"], "the short form"
    assert out["details"].endswith(_upto(plain)), out["details"]
    measure = factory.holding.wait_text(wait)
    assert out["details"].startswith(
        f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
        "same code: the landing train absorbs that, or `yes, build once 288 land` holds it "
        "instead: the hold sets 288 on its depends_on:; "
        + APPROVES.format(what="this run")
        + " "
        + RECOMMEND_YES.format(changes="288-open-one")
        + " "
    ), out["details"]
    assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
    assert _answers(question) == ["yes", hold["answer"], "edit the intent", "change the tier"]
    assert hold["typed"] == ["no", hold["plain"]] and hold["first"] is False, hold
    assert hold["recommended"] == "yes", hold
    assert "the hold still opens the change" in question, question
    draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
                          problem="Keep them.")  # fmt: skip
    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview


def _two_overlaps(tmp_path: Path, depends: str = "") -> tuple[Path, Path]:
    """008 overlapping 288 in the same code (`named_fn`) and 290 sharing a file only
    (`src/evidence.py`), with `depends` as its `depends_on:`: the host and 008's checkout."""
    root = _code_host(tmp_path)
    _write(_open(root, "288-open-one") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    _write(_open(root, "290-open-three") / "src" / "evidence.py",
           EVIDENCE.replace("return 1", "return 2"))  # fmt: skip
    tree = _open(root, "008-reopen-drafts", "design", 2, depends=depends,
                 problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
    return root, tree


def test_an_overlap_hold_waits_only_on_the_same_code(tmp_path, capsys) -> None:
    """650 R3: with overlaps alone, one in the same code (288) and one sharing a file only (290),
    the hold's `on`, `answer` and `plain` name 288 alone, while the question still names both,
    290 as not in the same code; with no overlap in the same code, the hold is on every one."""
    _, tree = _two_overlaps(tmp_path)
    out = _waits(capsys, tree)
    hold = out["hold"]
    assert hold["first"] is False and hold["recommended"] == "yes", hold
    assert hold["on"] == ["288"], hold
    assert hold["answer"] == "yes, build once 288 land", hold
    assert hold["plain"] == "hold until 288 land, then ask me", hold
    assert _answers(out["question"])[:2] == ["yes", "yes, build once 288 land"], out["question"]
    other = factory.holding.wait_text(out["waits_on"][1])
    assert (
        f"and 290-open-three ({other}), not in the same code, none yet closed" in out["details"]
    ), out["details"]
    assert RECOMMEND_YES.format(changes="288-open-one and 290-open-three") in out["details"]
    assert "Overlaps 290-open-three (" in out["question"], "the short form names it too"

    root = _code_host(tmp_path / "files")
    for name, rel in (("288-open-one", "src/run_state.py"), ("290-open-three", "src/evidence.py")):
        _write(_open(root, name) / rel, "edited\n")
    tree = _open(root, "008-reopen-drafts", "design", 2,
                 problem="It reads `src/run_state.py` and `src/evidence.py`.")  # fmt: skip
    hold = _waits(capsys, tree)["hold"]
    assert hold["on"] == ["288", "290"], "none in the same code: every overlap, as before"
    assert hold["answer"] == "yes, build once 288 and 290 land", hold


def test_a_narrowed_hold_sees_the_rest_and_releases_without_them(tmp_path, capsys) -> None:
    """650 R4: the approving hold R3's question offers writes `HELD: 288` and `SEEN: 290`, and
    starts once 288 closes, 290 still open."""
    root, tree = _two_overlaps(tmp_path)
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    hold = _waits(capsys, tree)["hold"]
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", hold["run"])
    assert code == 0, out
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert "HELD: 288" in lines and "SEEN: 290" in lines, lines
    _close(root, "288-open-one")
    out = _waits(capsys, tree)
    assert [w["change"] for w in out["waits_on"]] == ["290-open-three"], out["waits_on"]
    assert out["released"]["starts"] is True and out["released"]["why"] == [], out["released"]


def _kinds(folder: Path) -> str:
    """`runs/held.md`'s `KINDS:` line, or `""` without one."""
    text = (folder / "runs" / "held.md").read_text(encoding="utf-8")
    return next((ln for ln in text.splitlines() if ln.startswith("KINDS:")), "")


def test_the_hold_record_says_each_id_s_kind(tmp_path, capsys, monkeypatch) -> None:
    """650 R5: each record `hold` writes says, after `SINCE:`, each held id's kind in `HELD:`'s
    order: `overlap` for a wait that didn't hold before the hold, `dependency` for one already on
    `depends_on:`; a later hold on an overlap's id keeps `overlap`; an approving record's kinds
    are vouched. R7: a rerun over a record with no `KINDS:` line changes no byte."""
    _, tree = _two_overlaps(tmp_path / "plain")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    run = _waits(capsys, tree)["hold"]["run"]
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    assert code == 0, out
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert lines[0] == "HELD: 288" and lines[1].startswith("SINCE: ") and len(lines) == 3, lines
    assert lines[2] == "KINDS: 288 overlap", lines
    # The approving hold after it: 288 is on `depends_on:` now, and still an overlap.
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 0, out
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert lines[2] == "KINDS: 288 overlap" and lines[3] == "APPROVES: build", lines
    assert factory.vouched(tree, folder, folder / "runs" / "held.md")

    _, tree = _two_overlaps(tmp_path / "approving")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    hold = _waits(capsys, tree)["hold"]
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", hold["run"])
    assert code == 0, out
    lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    assert lines[2:] == ["KINDS: 288 overlap", "APPROVES: build", f"RUN: {hold['run']}",
                         "SEEN: 290"], lines  # fmt: skip
    assert factory.vouched(tree, folder, folder / "runs" / "held.md")

    _, tree = _two_overlaps(tmp_path / "depends", depends="[288]")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    assert code == 0, out
    assert _kinds(folder) == "KINDS: 288 dependency"

    _, tree = _two_overlaps(tmp_path / "mixed", depends="[290]")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
    assert code == 0 and out["depends_on"] == ["288", "290"], out
    assert _kinds(folder) == "KINDS: 288 overlap, 290 dependency"

    # R7: a record from before, with no `KINDS:` line, is left as it is by a rerun.
    record = folder / "runs" / "held.md"
    record.write_text("HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", encoding="utf-8",
                      newline="\n")  # fmt: skip
    files = _files(folder)
    later = factory._clock() + timedelta(hours=1)
    monkeypatch.setattr(factory, "_clock", lambda: later)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288,290")
    assert code == 0 and _files(folder) == files, "a rerun over an old record changes no byte"


def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    """302 R11: `waits_on()`'s docstring, the build skill and the factory README say a hold is
    first only for the same code, and the skill says what `hold.first` false asks."""
    root = Path(__file__).resolve().parents[1] / "plugins" / "factory"
    skill = (root / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")
    doc = " ".join(factory.holding.waits_on.__doc__.split())
    for name in ("named_symbols()", "symbol_spans()", "layout_only", "same code"):
        assert name in doc, name
    flat = " ".join(skill.split())
    assert "same code" in flat and "hold.first" in flat, "the build skill"
    assert "same code" in " ".join(readme.split()), "the factory README"


# ---------------------------------------------------------------- 303 R5, R6: a hold released


RELEASE_CASES = {
    "all closed": None, "dropped": "290 was dropped, not landed",
    "unknown": "290 names no open or closed change", "still waiting": "still waits on 290",
    "rounds changed": "factory config or gate changed", "check changed": "factory config or gate",
    "new edits wait": None, "new same-code wait": None,
    "new depends_on wait": "a new wait the yes didn't weigh: 291-new-dep",
    "unvouched": "records ledger doesn't vouch", "released": None,
}  # fmt: skip
# The cases whose hold starts: a new overlap, same code or not, stops nothing (460 R7).
STARTS = ("all closed", "new edits wait", "new same-code wait")


@pytest.mark.parametrize("case", list(RELEASE_CASES))
def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    """303 R5: `start` gives `released.starts` true only when every id the approving hold waits on
    has closed and nothing has changed since the yes; otherwise `why` names what did, and a spent
    record approves nothing (`released: null`). 460 R7, R8: only a new wait that holds (a
    `depends_on:` id, or an unread path) is a change; a new overlap, same code or not, is shown
    in the preview, spends nothing and stops nothing."""
    two = case in ("dropped", "unknown", "still waiting")
    root, tree, folder, _ = _approved(tmp_path, capsys, "288,290" if two else "288")
    _close(root, "288-open-one")
    other = root / ".claude" / "worktrees" / "290-open-two"
    if case == "dropped":
        intent = other / ".sdlc" / "work" / "290-open-two" / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "stage: build", "stage: dropped"), encoding="utf-8", newline="\n")  # fmt: skip
    elif case == "unknown":
        _git(root, "worktree", "remove", "--force", str(other))
    elif case == "rounds changed":
        _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "fewer rounds")
    elif case == "check changed":
        _write(root / ".sdlc" / "config.toml", '[commands]\ncheck = "make check"\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "a gate")
    elif case == "new edits wait":
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "Real prose.", "It reads `factory.py`."), encoding="utf-8", newline="\n")  # fmt: skip
        _open(root, "291-edits-script", edits=(SCRIPT,))
    elif case == "new same-code wait":
        _write(root / "src" / "run_state.py", RUN_STATE)
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "code")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "Real prose.", SAME), encoding="utf-8", newline="\n")  # fmt: skip
        _write(_open(root, "291-same-code") / "src" / "run_state.py",
               EDIT_NAMED["src/run_state.py"])  # fmt: skip
    elif case == "new depends_on wait":
        _open(root, "291-new-dep")
        intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("[288]", "[288, 291]")
        intent.write_text(text, encoding="utf-8", newline="\n")
    elif case == "unvouched":
        record = folder / "runs" / "held.md"
        record.write_text(record.read_text(encoding="utf-8").replace("SINCE: 20", "SINCE: 19"),
                          encoding="utf-8", newline="\n")  # fmt: skip
    elif case == "released":
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
        assert code == 0, out
    record = folder / "runs" / "held.md"
    text = record.read_text(encoding="utf-8")
    out = _waits(capsys, tree)
    state = out["released"]
    if case in STARTS:
        assert state == {"approves": "build", "on": ["288"], "since": state["since"],
                         "starts": True, "why": []}, state  # fmt: skip
        assert record.read_text(encoding="utf-8") == text, "a hold that starts spends nothing"
    if case == "all closed":
        assert out["hold"] is None
        # 460 R8: a new wait that holds (an unread path) is named; one that doesn't is not.
        unread = {"change": "292-unread", "why": "edits x.py", "hold": True,
                  "overlap": [_measure("x.py", unread=True)]}  # fmt: skip
        other = {"change": "293-other", "why": "edits y.py", "hold": False,
                 "overlap": [_measure("y.py", named=["f"], touched=["f"])]}  # fmt: skip
        start = {**out, "waits_on": [unread, other], "hold": {"first": True}}
        why = factory.holding.release_state(tree, folder, start)["why"]
        assert why == ["a new wait the yes didn't weigh: 292-unread (edits x.py: x.py unread)"], why
    elif case in STARTS:
        [wait] = out["waits_on"]
        assert out["preview"].startswith(f"Waits on: {wait['change']} ("), out["preview"]
        if case == "new same-code wait":
            assert wait["overlap"][0]["touched"] == ["named_fn"], wait
    elif case == "released":
        assert state is None, state
    else:
        assert state is not None and state["starts"] is False, state
        assert RELEASE_CASES[case] in " | ".join(state["why"]), state["why"]
    if case == "still waiting":
        assert out["hold"] and out["hold"]["on"] == ["290"], out["hold"]


def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    """303 R6: `hold --release` refuses while the hold still waits, writing nothing; once it can
    start it adds `RELEASED:`, vouched, and a second release is refused; `start` after it reads a
    plain hold."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    files = _files(folder)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
    assert code == 1 and "still waits on 288" in out["refusals"], out
    assert _files(folder) == files, "a refused release writes nothing"
    _close(root, "288-open-one")
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
    assert code == 0 and out["approves"] == "build" and out["released"], out
    record = folder / "runs" / "held.md"
    assert record.read_text(encoding="utf-8").endswith(f"RELEASED: {out['released']}\n")
    assert factory.vouched(tree, folder, record)
    assert factory.run_records.held_approves(folder) is None
    files = _files(folder)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
    assert code == 1 and _files(folder) == files, out
    assert _waits(capsys, tree)["released"] is None


def _only_waits(capsys, tree: Path, folder: Path, on: str) -> None:
    """`start`'s release says only that the hold still waits on `on`, and spends nothing."""
    released = _waits(capsys, tree)["released"]
    assert released["why"] == [f"{factory.STILL_WAITS}{on}"], released
    assert "RELEASED:" not in (folder / "runs" / "held.md").read_text(encoding="utf-8")


def test_a_dependency_mid_rebase_still_waits(tmp_path, capsys) -> None:
    """599: a change whose worktree stopped mid-rebase, as a train's `stack` or `resolve` leaves
    it (HEAD detached, `rebase-merge/head-name` naming its branch), still reads `waits`, so the
    hold waiting on it keeps waiting and its yes stands."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    other = root / ".claude" / "worktrees" / "288-open-one"
    _write(other / "README.md", "288's\n")
    _git(other, "commit", "-qam", "288's readme")
    _write(root / "README.md", "main's\n")
    _git(root, "commit", "-qam", "main's readme")
    stopped = subprocess.run(["git", "-C", str(other), "rebase", "main"], capture_output=True)
    assert stopped.returncode != 0 and _git(other, "branch", "--show-current") == ""
    said = factory.holding.dep_states(root, "main", ["288"], folder.name)
    assert said == [("288", "waits", "288-open-one")], said
    _only_waits(capsys, tree, folder, "288")


def test_a_train_member_with_no_branch_out_still_waits(tmp_path, capsys) -> None:
    """599: a change live in the train under way reads `waits` whatever its worktree shows (here
    detached, no rebase under way); once the train ejects it, it reads as its worktree does."""
    root, tree, folder, _ = _approved(tmp_path, capsys, "290")
    other = root / ".claude" / "worktrees" / "290-open-two"
    _git(other, "checkout", "-q", "--detach")
    member = {"worktree": str(other), "landed": None, "ejected": None}
    state = {"base": "main", "order": ["290-open-two"], "changes": {"290-open-two": member}}
    factory.train.write_train(root, state)
    said = factory.holding.dep_states(root, "main", ["290"], folder.name)
    assert said == [("290", "waits", "290-open-two")], said
    _only_waits(capsys, tree, folder, "290")
    member["ejected"] = "it refused"
    factory.train.write_train(root, state)
    said = factory.holding.dep_states(root, "main", ["290"], folder.name)
    assert said == [("290", "unknown", None)], said


def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
    """303 D5: a `start` whose approving hold stops, so the skill asks its question, spends the
    yes (`RELEASED:`, vouched, named as `released.voided`): once the cause clears, the next
    `start` approves nothing, so the later answer wins. A hold that starts is left to
    `--release`, and under autopilot `start` writes nothing."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    _close(root, "288-open-one")
    record = folder / "runs" / "held.md"
    text = record.read_text(encoding="utf-8")
    assert _waits(capsys, tree)["released"]["starts"] is True
    assert record.read_text(encoding="utf-8") == text, "a hold that starts is --release's"
    _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "fewer rounds")
    monkeypatch.setattr(factory, "autopilot_running", lambda _root: True)
    assert _waits(capsys, tree)["released"]["starts"] is False
    assert record.read_text(encoding="utf-8") == text, "autopilot's start writes nothing"
    monkeypatch.undo()
    state = _waits(capsys, tree)["released"]
    assert state["starts"] is False and state["voided"], state
    assert record.read_text(encoding="utf-8") == text + f"RELEASED: {state['voided']}\n"
    assert (
        factory.vouched(tree, folder, record) and factory.run_records.held_approves(folder) is None
    )
    _git(root, "rm", "-q", ".sdlc/factory.toml")
    _git(root, "commit", "-qm", "rounds as they were")
    assert _waits(capsys, tree)["released"] is None, "the cause cleared, and nothing starts"


def test_a_hold_still_waiting_keeps_its_yes(tmp_path, capsys) -> None:
    """421 (bug 2026-12-11-17): `start` on an approving hold whose only reason not to start is
    `still waits on <n>`, the hold's own condition, writes nothing and spends nothing, so the run
    still starts by itself once those land; beside any other reason it spends the yes, as 303 D5
    does."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    record = folder / "runs" / "held.md"
    text = record.read_text(encoding="utf-8")
    state = _waits(capsys, tree)["released"]
    assert state["starts"] is False and state["why"] == ["still waits on 288"], state
    assert "voided" not in state, state
    assert record.read_text(encoding="utf-8") == text, "a hold only still waiting is unspent"
    assert factory.run_records.held_approves(folder) == "build"
    _close(root, "288-open-one")
    assert _waits(capsys, tree)["released"]["starts"] is True, "and it starts once they land"

    root, tree, folder, _ = _approved(tmp_path / "changed", capsys, "288,290")
    _close(root, "288-open-one")
    _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "fewer rounds")
    record = folder / "runs" / "held.md"
    text = record.read_text(encoding="utf-8")
    state = _waits(capsys, tree)["released"]
    assert any(w.startswith("still waits on") for w in state["why"]), state
    assert len(state["why"]) == 2 and state["voided"], state
    assert record.read_text(encoding="utf-8") == text + f"RELEASED: {state['voided']}\n"


def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
    """Stand in for `hold --wait`'s pause: each call recorded, `then(n)` run on the n-th, and a
    failure past `most` calls, so a wait that never returns fails rather than loops. Like the real
    pause, it empties the memo after (385 R3), so what `then` moved is read anew."""
    pauses: list[float] = []

    def pause(seconds: float) -> None:
        pauses.append(seconds)
        assert len(pauses) <= most, "the wait didn't return"
        if then is not None:
            then(len(pauses))
        factory._git_forget()

    monkeypatch.setattr(factory.holding, "_pause", pause)
    return pauses


def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
    return _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, False, True)


def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    """303 R7: `hold --wait` pauses while any id the hold waits on is open, returns once the last
    closes, writes nothing, and prints `start`'s `released`; it returns at once with the record
    gone, and with `released: null`, never a traceback, once the change's folder is gone."""
    root, tree, folder, _ = _approved(tmp_path, capsys, "288,290")
    # Each pause, one more of the two closes: the wait returns only after the second.
    pauses = _pauses(monkeypatch, lambda n: _close(root, ["288-open-one", "290-open-two"][n - 1]))
    files, head = _files(folder), _git(tree, "rev-parse", "HEAD")
    code, out = _wait_on(capsys, tree)
    assert code == 0 and len(pauses) == 2 and pauses[0] == factory.HOLD_POLL, (out, pauses)
    assert _files(folder) == files and _git(tree, "rev-parse", "HEAD") == head, "writes nothing"
    assert out["released"] == _waits(capsys, tree)["released"], out
    assert out["released"]["starts"] is True, out

    # A record gone: it returns at once.
    (folder / "runs" / "held.md").unlink()
    pauses.clear()
    code, out = _wait_on(capsys, tree)
    assert code == 0 and pauses == [] and out["released"] is None, out


def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    """303 R7: the held change's folder removed while it waits (dropped and closed): the wait
    returns with `released: null`, reading no intent and starting no `start`."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    import shutil

    pauses = _pauses(monkeypatch, lambda n: shutil.rmtree(folder))
    monkeypatch.setattr(factory, "_start_out", lambda *a: pytest.fail("start read a gone change"))
    code, out = _wait_on(capsys, tree)
    assert code == 0 and len(pauses) == 1, (out, pauses)
    assert out == {"change": "008-reopen-drafts", "released": None}, out


def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    """303 R7: the change moved to `stage: build` while it waits (a plain yes after all): one
    pause, then it returns, the hold still open, with nothing to release."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    intent = folder / "intent.md"

    def build(n: int) -> None:
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "stage: design", "stage: build"), encoding="utf-8", newline="\n")  # fmt: skip

    pauses = _pauses(monkeypatch, build)
    code, out = _wait_on(capsys, tree)
    assert code == 0 and len(pauses) == 1 and out["released"] is None, (out, pauses)


def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    """303 R7: past `HOLD_WAIT` it returns with no pause, the hold still waiting: `starts` false,
    saying what it waits on."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    monkeypatch.setattr(factory, "HOLD_WAIT", 0)
    pauses = _pauses(monkeypatch)
    code, out = _wait_on(capsys, tree)
    assert code == 0 and pauses == [], (out, pauses)
    assert out["released"]["starts"] is False, out
    assert "still waits on 288" in out["released"]["why"], out


# ---------------------------------------------------------------- 303 R10, R11, R13: the words

PLUGIN = Path(__file__).resolve().parents[1]


def _flat(rel: str) -> str:
    return " ".join((PLUGIN / rel).read_text(encoding="utf-8").split())


def _flat_skill(rel: str) -> str:
    """A skill as it runs (508), flattened: its `SKILL.md` and every file beside it."""
    skill = PLUGIN / rel / "SKILL.md"
    side = sorted(p for p in skill.parent.glob("*.md") if p.name != "SKILL.md")
    return " ".join("\n".join(p.read_text(encoding="utf-8") for p in [skill, *side]).split())


@pytest.mark.portable
def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    """303 R10: the build skill runs the approving hold, waits it out in the background, and on
    `released.starts` spends it and starts the run with no question."""
    skill = _flat_skill("plugins/factory/skills/build")
    for name in ("hold <NNN> --wait", "hold <NNN> --release", "--approves <hold.approves>",
                 "--run <hold.run>", "released.starts", "hold.plain", "released.why"):  # fmt: skip
        assert name in skill, name
    assert "ask no question" in skill


@pytest.mark.portable
def test_the_land_skill_reports_released_holds() -> None:
    """303 R11: the land skill's Step 4 reports each of the loop's `released`."""
    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    step4 = " ".join(skill[skill.index("## Step 4") : skill.index("## Out of scope")].split())
    for name in ("`released`", "`/sdlc-factory:build NNN` asks", "`starts`", "`why`"):
        assert name in step4, name


@pytest.mark.portable
def test_the_docs_name_the_approving_hold() -> None:
    """303 R13: the factory README names the approving answer, its record and the wait; the
    reference names the step a released hold shows; both docstrings say what the hold approves."""
    readme = _flat("plugins/factory/README.md")
    for name in ("yes, build once", "APPROVES:", "hold <NNN> --wait", "RELEASED:", "RUN:"):
        assert name in readme, name
    assert "starts its approved run" in _flat("docs/REFERENCE.md")
    assert (
        "approves" in factory.holding.cmd_hold.__doc__
        and "run_digest()" in factory.holding.cmd_hold.__doc__
    )
    assert "yes, build once" in " ".join(factory.holding.held_question.__doc__.split())


# ---------------------------------------------------------------- 303, round 1


def test_seen_names_every_overlap_the_yes_saw(tmp_path, capsys) -> None:
    """460 R9 (303 round 3): held on `depends_on:` 288, with an overlap in the same code (289) and
    another (290) beside it, `SEEN:` names both, since neither holds; a same-code change opened
    after the yes (291) is in no record, and stops nothing once 288 closes."""
    root = _code_host(tmp_path)
    _open(root, "288-open-one")
    _write(_open(root, "289-open-two") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    heat = EVIDENCE.replace("return 1", "return 2")
    _write(_open(root, "290-open-three") / "src" / "evidence.py", heat)
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]",
                 problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    hold = _waits(capsys, tree)["hold"]
    assert hold["on"] == ["288"] and hold["first"] is True, hold
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", hold["run"])
    assert code == 0, out
    record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
    assert "SEEN: 289, 290\n" in record, record
    _write(_open(root, "291-open-four") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    _close(root, "288-open-one")
    state = _waits(capsys, tree)["released"]
    assert state["starts"] is True and state["why"] == [], state


def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    """460 R9 (303 R5, 302 R8): held on `depends_on:` 288, with an overlap in the same code the yes
    saw (289): `SEEN:` records it, and once 288 closes the hold starts though 289 is still open.
    A same-code change opened after the yes (290) stops nothing; added to `depends_on:`, it
    does."""
    root = _code_host(tmp_path)
    _open(root, "288-open-one")
    _write(_open(root, "289-open-two") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]", problem=SAME)
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    hold = _waits(capsys, tree)["hold"]
    assert hold["on"] == ["288"] and hold["first"] is True, hold
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", hold["run"])
    assert code == 0, out
    assert "SEEN: 289\n" in (folder / "runs" / "held.md").read_text(encoding="utf-8")
    assert factory.vouched(tree, folder, folder / "runs" / "held.md")
    _close(root, "288-open-one")
    out = _waits(capsys, tree)
    assert out["hold"] and out["hold"]["on"] == ["289"], "289 still overlaps, offered typed"
    assert out["released"]["starts"] is True, out["released"]

    _write(_open(root, "290-open-three") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    out = _waits(capsys, tree)
    assert [w["change"] for w in out["waits_on"]] == ["289-open-two", "290-open-three"], out
    assert out["released"]["starts"] is True, out["released"]

    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "depends_on: [288]", "depends_on: [288, 290]"), encoding="utf-8", newline="\n")  # fmt: skip
    out = _waits(capsys, tree)
    assert out["released"]["starts"] is False, out["released"]
    assert "a new wait the yes didn't weigh: 290-open-three" in " | ".join(out["released"]["why"])


BASE_FACTORY = """\
reviewers = ["code", "test"]
rounds = 2
mode = "acceptEdits"

[light]
reviewers = ["code"]
rounds = 1

[models]
builder = "sonnet"

[ui]
serve = "npm run dev -- --port {port}"
shoot = "shoot {url} {out}"
paths = ["web/"]
"""


def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    """303 R2: on a host whose base branch sets every part of the run, `_run_fields()` gives the
    run `start` names, key for key; `start`'s `hold.run`, with a gate and a sensitive list, is taken
    by `hold`, and is another digest, which `hold` refuses, once the base branch's
    `[review] sensitive` list changes."""
    root = _host(tmp_path)
    _write(root / ".sdlc" / "factory.toml", BASE_FACTORY)
    gate = '[commands]\ncheck = "make check"\n'
    _write(root / ".sdlc" / "config.toml", gate + '[review]\nsensitive = ["docs/"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "a run of its own")
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    out = _waits(capsys, tree)
    fields = factory._run_fields(tree, 2)
    for key in factory.RUN_KEYS:
        assert fields[key] == out[key], key
    assert (fields["mode"], fields["rounds"], fields["ui"]["serve"]) == (
        "acceptEdits", 2, "npm run dev -- --port {port}"), fields  # fmt: skip
    assert fields["models_at"]["full"]["builder"] == "sonnet", fields["models_at"]
    run = out["hold"]["run"]
    assert run == factory.run_digest(fields, "make check", ["docs/"])
    code, held = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 0 and held["approves"] == "build", held
    _write(root / ".sdlc" / "config.toml", gate + '[review]\nsensitive = ["scripts/"]\n')
    _git(root, "commit", "-qam", "another sensitive list")
    assert _waits(capsys, tree)["hold"]["run"] != run
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out


def test_a_round_check_on_the_base_is_the_same_run_from_start_to_release(tmp_path, capsys) -> None:
    """408 (321): with `[commands] round_check` set on the base branch, `start`'s `hold.run` is the
    digest with it, `hold --run` takes that digest, and once the wait closes the release reads the
    same run: it starts with nothing changed, and `hold --release` spends it. A call site that
    dropped the round check would digest another run, and the hold would read as changed."""
    root = _host(tmp_path)
    _write(root / ".sdlc" / "config.toml", '[commands]\ncheck = "make check"\n'
           'round_check = "make quick"\n')  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "a round check")
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    run = _waits(capsys, tree)["hold"]["run"]
    fields = factory._run_fields(tree, 2)
    assert run == factory.run_digest(fields, "make check", [], "make quick")
    assert run != factory.run_digest(fields, "make check", [])
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 0 and out["approves"] == "build", out
    _close(root, "288-open-one")
    state = _waits(capsys, tree)["released"]
    assert state is not None and (state["starts"], state["why"]) == (True, []), state
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
    assert code == 0 and out["released"], out


def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    """303 R5's last condition: a change moved to `stage: build` is refused a release, writing
    nothing; and a `start` carrying a restart, an upgrade or a reask never starts the hold."""
    root, tree, folder, _ = _approved(tmp_path, capsys)
    _close(root, "288-open-one")
    start = _waits(capsys, tree)
    assert start["released"]["starts"] is True, start["released"]
    for key, value in (("restart", {"archive": "decision-1.md", "round": 2}),
                       ("upgraded", {"round": 2, "decision": "D1", "answer": "upgrade"}),
                       (factory.REASK, {"round": 1, "roles": ["code"]})):  # fmt: skip
        state = factory.holding.release_state(tree, folder, {**start, key: value})
        assert state["starts"] is False, key
        assert "a restart, an upgrade or a reask under way" in " | ".join(state["why"]), key
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "stage: design", "stage: build"), encoding="utf-8", newline="\n")  # fmt: skip
    files = _files(folder)
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
    assert code == 1 and _files(folder) == files, out
    assert any("past where a hold stands" in r for r in out["refusals"]), out


@pytest.mark.portable
def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
    """303 R10, round 1: the wait gets the two hours its bound assumes, its return is read before
    Step 0 so a hold still waiting is waited on again with no question, and the report says the
    run starts by itself only while the session stays open."""
    skill = _flat_skill("plugins/factory/skills/build")
    assert "`timeout: 7200000`" in skill
    assert "with no Step 0, no `fresh` and no question" in skill
    assert "only while this session stays open" in skill
    assert "`released.voided`" in skill and "a no leaves nothing approved" in skill, "303 D5"
    readme = _flat("plugins/factory/README.md")
    assert "`released.voided`" in readme and "or start did before a stop's question" in readme


def test_an_approving_hold_on_fable_releases_its_run(tmp_path, capsys, as_the_person) -> None:
    """454 R12: the digest a hold approves holds each role's effort and the builder's Fable, so a
    hold whose question showed Fable (`start --model fable`) is refused until the person's `fable`
    records it, then taken, and once its wait closes it starts its run on Fable with no question.
    """
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    code, out = _run(capsys, factory.cmd_start, tree, "008", "build", "fable")
    assert code == 0 and out["models_at"]["full"]["builder"] == "fable", out
    run = out["hold"]["run"]
    fields = factory._run_fields(tree, 2, tree / ".sdlc" / "work" / "008-reopen-drafts", True)
    assert fields["fable"] == {"chosen": True, "round": 1, "roles": ["builder"]}
    assert fields["efforts_at"]["full"]["builder"] == "high"
    assert run == factory.run_digest(fields, None, [])
    assert run != _waits(capsys, tree)["hold"]["run"], "a run without Fable is another run"
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out
    assert _run(capsys, factory.cmd_fable, tree, "008")[0] == 0
    code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
    assert code == 0 and out["approves"] == "build", out
    _close(root, "288-open-one")
    out = _waits(capsys, tree)
    assert out["released"]["starts"] is True and out["released"]["why"] == [], out["released"]
    assert out["models_at"]["full"]["builder"] == "fable"
