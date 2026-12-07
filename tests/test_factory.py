"""A change held until what it depends on lands (291): `start` reads `depends_on:` and proposes
the open changes whose diffs touch a path the change names, its question puts the hold first, and
`hold`, after the yes, sets `depends_on:` and starts nothing.

Each test builds a scratch host on `main`, the change under test in a worktree of its own, and
the other changes in theirs, as `new --worktree` makes them.
"""

from __future__ import annotations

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
    assert out["waits_on"] == [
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
    assert _waits(capsys, tree)["waits_on"] == [{"change": "028-near-id", "why": "depends_on"}]


def test_start_offers_the_build_once_what_it_waits_on_closed(tmp_path, capsys) -> None:
    """R9: the hold first while the change it waits on is open; once it has its `Close` commit,
    no wait, no hold, and the question as it always was."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
    out = _waits(capsys, tree)
    assert out["hold"]["on"] == ["288"] and out["question"].startswith("008-reopen-drafts waits")
    _close(root, "288-open-one")
    out = _waits(capsys, tree)
    assert out["waits_on"] == [] and out.get("hold") is None
    assert out["question"] == factory.build_question(out, None, [])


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
    assert out["waits_on"] == [
        {"change": "288-edits-script", "why": f"edits {SCRIPT}"},
        {"change": "289-edits-guide", "why": "edits docs/guide.md"},
    ], out["waits_on"]
    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "depends_on: \n", "depends_on: [288]\n").replace("docs/guide.md", "`docs/`"),
        encoding="utf-8", newline="\n")  # fmt: skip
    out = _waits(capsys, tree)
    assert out["waits_on"] == [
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
    assert factory.named_paths(tracked, [text]) == ({SCRIPT, "docs/guide.md"}, {"docs"})


# ---------------------------------------------------------------- R3 to R5: the question


def _answers(question: str) -> list[str]:
    return question.rpartition(" (")[2].rstrip(")").split(" / ")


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


def test_a_held_question_puts_the_hold_first_in_four_answers_at_most(tmp_path, capsys) -> None:
    """R3: on each of the four forms the hold comes first, `yes` second, the rest in their order,
    cut to four, the cut ones `typed`; the question names each wait and its why first."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "plan", 1, depends="[288]")
    out = _waits(capsys, tree)
    hold = out["hold"]
    assert hold == {"on": ["288"], "answer": "yes, hold until 288 land", "typed": []}, hold
    assert out["question"].startswith(
        "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
        "on its depends_on: and starts no agent. Or run the factory on 008-reopen-drafts: the "
        "builder plans and builds it"
    ), out["question"]
    assert _answers(out["question"]) == [
        "yes, hold until 288 land", "yes", "change the reviewers or rounds", "no"]  # fmt: skip

    root = _host(tmp_path / "spec")
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "plan", 2, depends="[288]")
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
    _write(folder / "runs" / "spec-draft.md", SPEC)
    out = _waits(capsys, tree)
    assert out["spec"] and out["question"].startswith("008-reopen-drafts waits on 288"), out
    assert "Or write this spec and run the factory on 008-reopen-drafts" in out["question"]
    assert _answers(out["question"]) == [
        "yes, hold until 288 land",
        "yes",
        "revise a requirement",
        "change the reviewers or rounds",
    ]
    assert out["hold"]["typed"] == ["no"]

    for tier, last, typed in ((2, "revise a requirement", "change the tier"),
                              (1, "change the tier", "no")):  # fmt: skip
        start = _seed_start(tier)
        plain = factory.seed_question(start, None, [], None, "self", "local")
        question, hold = factory.held_question(plain, WAITS, "NNN-keep-drafts", seed=True)
        assert question.startswith(
            "NNN-keep-drafts waits on 288-open-one (depends_on) and 290-edits-script (edits "
            f"{SCRIPT}), not yet closed: the hold still opens the change (its number, worktree, "
            "issue and setup, and a Tier 2's spec), sets 288 and 290 on its depends_on: and "
            "starts no agent. Or open 2026-12-07-8 as Tier"
        ), question
        assert _answers(question) == [
            "yes, hold until 288 and 290 land",
            "yes",
            "edit the intent",
            last,
        ]
        assert hold == {"on": ["288", "290"], "answer": "yes, hold until 288 and 290 land",
                        "typed": [typed]}  # fmt: skip


def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    """R4: with nothing waited on, and on a rerun at `build`, an upgraded run or a restart even
    with a wait, no hold, and the question and preview the plain functions give."""
    root = _host(tmp_path)
    _open(root, "288-open-one")
    tree = _open(root, "008-reopen-drafts", "design", 2)
    out = _waits(capsys, tree)
    assert out["waits_on"] == [] and out["hold"] is None
    assert out["question"] == factory.build_question(out, None, [])
    assert out["preview"] == factory.build_preview(out, None, None, [])

    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "depends_on: [288]\n")
    intent.write_text(text.replace("stage: design", "stage: build"), encoding="utf-8")
    out = _waits(capsys, tree)
    assert out["waits_on"] and out["hold"] is None, out
    assert out["question"] == factory.build_question(out, None, [])
    assert out["preview"] == factory.build_preview(out, None, None, [])

    intent.write_text(text.replace("stage: design", "stage: plan"), encoding="utf-8")
    upgrade = {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"}
    monkeypatch.setattr(factory, "read_upgrade", lambda folder: (upgrade, None))
    out = _waits(capsys, tree)
    assert out["upgraded"] and out["waits_on"] and out["hold"] is None, out
    assert out["question"] == factory.build_question(out, None, [])
    monkeypatch.undo()

    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8")
    restart = {"archive": "decision-1.md", "round": 3}
    monkeypatch.setattr(factory, "restart_state", lambda folder: (restart, None))
    out = _waits(capsys, tree)
    assert out["restart"] and out["waits_on"] and out["hold"] is None, out
    assert out["question"] == factory.build_question(out, None, [])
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
    code, out = _run(capsys, factory.cmd_hold, tree, "008", "288")
    assert code == 0 and out["depends_on"] == ["288", "290"], out
    after = intent.read_text(encoding="utf-8")
    assert after == before.replace("depends_on: [290]\n", "depends_on: [288, 290]\n")
    assert after.startswith("---\nid: 008\n") and "stage: design\n" in after
    record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
    assert record.startswith("HELD: 288, 290\nSINCE: 20"), record
    assert factory.held(folder) == ["288", "290"]
    assert not list(folder.glob("runs/*.sessions"))
    assert _git(tree, "rev-parse", "HEAD") == head
    files = _files(folder)
    code, out = _run(capsys, factory.cmd_hold, tree, "008", "288,290")
    assert code == 0 and _files(folder) == files, "a rerun with the same ids changes nothing"

    tree = _held_tree(tmp_path / "none", depends="")
    intent = tree / ".sdlc" / "work" / "008-reopen-drafts" / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("depends_on: \n", "")
    intent.write_text(text, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_hold, tree, "8", "290")
    assert code == 0, out
    assert intent.read_text(encoding="utf-8") == text.replace(
        "updated: 2026-12-07\n---\n", "updated: 2026-12-07\ndepends_on: [290]\n---\n"
    )


@pytest.mark.parametrize("case", ["autopilot", "no change", "stage", "empty", "itself",
                                  "closed", "dropped", "unknown"])  # fmt: skip
def test_hold_refuses(tmp_path, capsys, monkeypatch, case) -> None:
    """R7: each case refuses, writing nothing; an id `start` wouldn't wait on now says to run
    `start` again."""
    tree = _held_tree(tmp_path, stage="build" if case == "stage" else "design")
    root = tmp_path / "host"
    folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
    ident, on = "008", "290"
    if case == "autopilot":
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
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
    code, out = _run(capsys, factory.cmd_hold, tree, ident, on)
    assert code == 1 and out["refusals"], out
    assert _files(folder) == files, "a refusal writes nothing"
    if case in ("closed", "dropped", "unknown"):
        assert "run start 008 again" in out["refusals"][0], out
