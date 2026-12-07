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
    assert hold == {"on": ["288"], "answer": "yes, hold until 288 land", "typed": [],
                    "first": True}, hold  # fmt: skip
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
                        "typed": [typed], "first": True}  # fmt: skip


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


# ---------------------------------------------------------------- 302: a hold by overlap's degree


@pytest.mark.portable
def test_named_symbols_reads_spans_and_never_a_path() -> None:
    """302 R2: identifiers and dotted names in backticks (their last part, `()` dropped), `#`
    spans without their `#`s, and single-asterisk italics as section names; never a tracked
    path, nor bold."""
    tracked = [SCRIPT, "docs/guide.md"]
    text = (
        "`waits_on()` reads `factory.held`, and `## Requirements` says so; see *Writing a "
        "tracker* in `factory.py` and `docs/guide.md`, never **Bold** or `a b`, nor `*` or `*`."
    )
    found = factory.named_symbols([text], tracked)
    assert found == {"waits_on", "held", "Requirements", "Writing a tracker"}, found
    # An italic wrapped across one line, and one holding a code span, its backticks dropped; a
    # `*` inside code opens nothing, and a blank line ends an italic.
    wrapped = (
        "It edits *Writing a\nguide* and *`.sdlc/work/` and worktrees*, and *The `held` "
        "record*, with `a*b` and `c*d`.\n\n*Not\n\nan italic*"
    )
    found = factory.named_symbols([wrapped], tracked)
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
    spans = {name: (a, b) for name, a, b in factory.symbol_spans("src/x.py", PY)}
    assert spans["FILES"] == (3, 6), spans
    assert spans["LIMIT"] == (7, 9), spans
    assert spans["outer"] == (10, 17), spans
    assert spans["inner"] == (12, 14), spans
    assert spans["named_fn"] == (18, 22), spans
    assert spans["Kept"] == (23, 28), spans
    assert spans["method"] == (24, 28), spans
    assert "os" not in spans and "TEXT" not in spans, spans
    md = {name: (a, b) for name, a, b in factory.symbol_spans("docs/guide.md", MD)}
    assert md == {"Guide": (1, 17), "Writing a tracker": (5, 12), "A detail": (9, 12),
                  "Next section": (13, 17)}, md  # fmt: skip
    assert factory.symbol_spans("x.toml", "name = 1\n") == [], "a data file has no spans"
    js = "export function heat() {\n  return 1;\n}\n\nfunction cool() {}\n"
    assert factory.symbol_spans("x.js", js) == [("heat", 1, 4), ("cool", 5, 5)]
    quoted = "QUOTE = r\"'''\"\n\n\ndef after():  # a ''' here\n    return 1\n"
    assert [s[0] for s in factory.symbol_spans("q.py", quoted)] == ["QUOTE", "after"], (
        "a triple quote inside a one-line string or a comment opens nothing"
    )


@pytest.mark.portable
def test_a_heading_matches_a_section_or_a_whole_word() -> None:
    """302 R3: a heading matches a named section with case aside and `` ` `` and `*` dropped, or
    holds a named symbol as a whole word, never as part of one; code matches by name alone."""
    names = factory._names_span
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
    assert factory._hunks(diff) == [(5, 5), (3, 3), (12, 14)]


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
    assert wait["hold"] is True, wait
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


def test_a_hold_is_offered_only_for_the_same_code(tmp_path, capsys) -> None:
    """302 R6: a file named only as a list entry (2026-12-07's `evidence.py`), a named file whose
    named function the open change leaves alone (`run_state.py`) and a rewrap don't hold; the
    named function edited does, and so does `depends_on:` with no shared path."""
    heat = {"src/evidence.py": EVIDENCE.replace("return 1", "return 2")}
    [wait] = _wait(tmp_path / "list", capsys, "Heat files: `src/evidence.py`, `a.md`.", heat)
    assert wait["overlap"][0]["named"] == [] and wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "other", capsys, SAME, EDIT_OTHER)
    assert wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "rewrap", capsys, NAMES_SECTION, REWRAP)
    assert wait["hold"] is False, wait
    [wait] = _wait(tmp_path / "same", capsys, SAME, EDIT_NAMED)
    assert wait["hold"] is True, wait
    [wait] = _wait(tmp_path / "dep", capsys, "Nothing named.", {}, depends="[288]")
    assert wait == {"change": "288-open-one", "why": "depends_on", "hold": True}, wait
    edited = {"docs/guide.md": GUIDE.replace("It writes", "It now writes")}
    [wait] = _wait(tmp_path / "section", capsys, NAMES_SECTION, edited)
    assert wait["overlap"][0]["touched"] == ["Writing a tracker"] and wait["hold"] is True, wait


def _touched(wait: dict) -> tuple[list[str], bool]:
    return wait["overlap"][0]["touched"], wait["hold"]


SHIFT = "import os\nimport sys\n\n\n"


def test_the_diff_is_read_against_the_fork_in_its_old_lines(tmp_path, capsys) -> None:
    """302 R4: an edit committed on the open change's branch counts, as an uncommitted one does;
    the spans are read from the file at the fork, so lines inserted above `named_fn` move
    nothing; a pure insertion inside `named_fn` touches it."""
    [wait] = _wait(tmp_path / "committed", capsys, SAME, EDIT_NAMED, commit=True)
    assert _touched(wait) == (["named_fn"], True), wait
    body = SHIFT + RUN_STATE.replace("x + 1", "x + 2")
    [wait] = _wait(tmp_path / "shift-named", capsys, SAME, {"src/run_state.py": body})
    assert _touched(wait) == (["named_fn"], True), wait
    other = SHIFT + RUN_STATE.replace("y * 2", "y * 3")
    [wait] = _wait(tmp_path / "shift-other", capsys, SAME, {"src/run_state.py": other})
    assert _touched(wait) == ([], False), wait
    inserted = RUN_STATE.replace("    return x + 1\n", "    y = x\n    return x + 1\n")
    [wait] = _wait(tmp_path / "insert", capsys, SAME, {"src/run_state.py": inserted})
    assert _touched(wait) == (["named_fn"], True), wait


def test_a_users_diff_config_changes_no_hunk(tmp_path, capsys) -> None:
    """302 R4: an external diff and `color.ui=always` in the repo's config still give the hunks,
    so the named function edited is touched and holds."""
    config = (("diff.external", "true"), ("color.ui", "always"))
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED, config=config)
    assert _touched(wait) == (["named_fn"], True), wait


def test_a_deleted_or_unread_path_holds(tmp_path, capsys) -> None:
    """302's edge cases: a shared path the open change deleted touches every named span it had;
    one git can't read (not UTF-8 at the fork) is `unread` and holds; with no fork, `unread`."""
    [wait] = _wait(tmp_path / "deleted", capsys, SAME, {"src/run_state.py": None})
    assert _touched(wait) == (["named_fn"], True), wait
    latin = {"src/latin.py": b"def caf\xe9():\n    return 1\n"}
    [wait] = _wait(tmp_path / "unread", capsys, "It edits `src/latin.py`.",
                   {"src/latin.py": b"def caf\xe9():\n    return 2\n"}, extra=latin)  # fmt: skip
    assert wait["overlap"][0]["unread"] is True and wait["hold"] is True, wait
    measure = factory.overlap_of(tmp_path, None, "src/run_state.py", {"named_fn"}, [])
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
        text = factory.wait_text({"change": "288-x", "why": why, "overlap": [measure]})
        assert text == f"{why}: src/run_state.py +1 -1 of 6 lines, {kind}", text
    overlap = [_measure("a.py", sensitive=True), _measure("b.py", unread=True)]
    two = {"change": "288-x", "why": "depends_on; edits a.py, b.py", "overlap": overlap}
    assert factory.wait_text(two) == (
        "depends_on; edits a.py, b.py: a.py +1 -1 of 6 lines, mentioned only; sensitive | "
        "b.py unread"
    )
    assert factory.wait_text({"change": "288-x", "why": "depends_on"}) == "depends_on"
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER, sensitive="src/*")
    assert wait["overlap"][0]["sensitive"] is True and wait["hold"] is False, "never decides"
    assert factory.wait_lines([wait]) == [
        f"Waits on: 288-open-one ({why}: src/run_state.py +1 -1 of 6 lines, names named_fn, "
        "untouched; sensitive)"
    ]


def test_a_mixed_wait_holds_only_on_the_same_code(tmp_path, capsys) -> None:
    """302 R8: with one wait in the same code and one not, the hold is first, on the holding
    wait's number alone, `yes` second, and the other is named after the clause with its
    measure, as an overlap the landing train absorbs."""
    root = _code_host(tmp_path)
    _write(_open(root, "288-open-one") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
    heat = EVIDENCE.replace("return 1", "return 2")
    _write(_open(root, "289-open-two") / "src" / "evidence.py", heat)
    tree = _open(root, "008-reopen-drafts", "design", 2,
                 problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
    out = _waits(capsys, tree)
    assert [w["hold"] for w in out["waits_on"]] == [True, False], out["waits_on"]
    hold = out["hold"]
    assert hold["on"] == ["288"] and hold["first"] is True, hold
    assert _answers(out["question"])[:2] == ["yes, hold until 288 land", "yes"], out["question"]
    clause = out["question"].partition(" Or ")[0]
    assert clause.startswith(
        "008-reopen-drafts waits on 288-open-one (edits src/run_state.py: "
        "src/run_state.py +1 -1 of 6 lines, same code: named_fn)"
    ), clause
    assert (
        "It also overlaps 289-open-two (edits src/evidence.py: src/evidence.py +1 -1 of 7 lines, "
        "mentioned only), not in the same code: the landing train absorbs that."
    ) in clause, clause


def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsys) -> None:
    """302 R9: with waits and none in the same code, `hold` is still given, `first` false: the
    question names each overlap with its measure, says the train absorbs it and that typing
    `hold.answer` holds instead, then asks the plain question with its answers as they were,
    `yes` first; the preview opens with a `Waits on:` line, for a change and for a seed."""
    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER)
    tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
    out = _waits(capsys, tree)
    hold = out["hold"]
    assert hold == {"on": ["288"], "answer": "yes, hold until 288 land",
                    "typed": ["yes, hold until 288 land"], "first": False}, hold  # fmt: skip
    plain = factory.build_question(out, None, [])
    assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
    assert out["question"].endswith(plain), out["question"]
    measure = factory.wait_text(wait)
    assert out["question"].startswith(
        f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
        "same code: the landing train absorbs that. Typed, `yes, hold until 288 land` holds it "
        "instead: the hold sets 288 on its depends_on: and starts no agent. "
    ), out["question"]
    assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    question, hold = factory.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
    assert _answers(question) == _answers(seed_plain) and _answers(question)[0] == "yes"
    assert hold["typed"] == [hold["answer"]] and hold["first"] is False, hold
    assert "the hold still opens the change" in question, question
    draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
                          problem="Keep them.")  # fmt: skip
    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview


@pytest.mark.portable
def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    """302 R11: `waits_on()`'s docstring, the build skill and the factory README say a hold is
    first only for the same code, and the skill says what `hold.first` false asks."""
    root = Path(__file__).resolve().parents[1] / "plugins" / "factory"
    skill = (root / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")
    doc = " ".join(factory.waits_on.__doc__.split())
    for name in ("named_symbols()", "symbol_spans()", "layout_only", "same code"):
        assert name in doc, name
    flat = " ".join(skill.split())
    assert "same code" in flat and "hold.first" in flat, "the build skill"
    assert "same code" in " ".join(readme.split()), "the factory README"
