"""The output checks (428): what `sync`, `ship`, `inbox-commit` and `vet` refuse or report in a
change's artifacts or the register, whoever wrote them, each gap naming the skill step that
supplies it. Close's refusals of the same gaps are `tests/test_archive.py`'s."""

from __future__ import annotations

import importlib.util
import re
import subprocess
from pathlib import Path

import pytest
from register_forms import both_forms, record

ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_output", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

PRODUCT = "# Product\n\n## Outcomes\n\n- O1. **Unaided setup.** A new user finishes setup\n"

# An intent in the shape `/sdlc:intent` Step 5 writes it.
INTENT = """\
---
id: 042
slug: keep-drafts
tier: {tier}
impact:
stage: {stage}
created: 2026-10-17
updated: 2026-10-17
idea:
depends_on:
serves: [O1]
origin: self
---

# 042 — Keep drafts

> Stage 1: why this change is worth making.

## Problem

Drafts vanish when the tab closes.

## Outcome

A reopened tab shows the draft.

## Affected

- **Area:** the editor
- **Files & components:** `drafts.py`
- **Downstream:** none
- **Contracts:** none

## Constraints

None.

## Open questions

- ~~Keep forever?~~ Resolved: 30 days.
"""
APPROACH = "\n## Approach\n\nSave to local storage on each keystroke.\n"

SPEC = """\
---
id: 042
slug: keep-drafts
kind: spec
---

# 042 — Keep drafts · spec

## Requirements

R1. A reopened tab shows the draft, and `test_reopen` fails without it.

## Design

Local storage.
"""
PLAN = "---\nid: 042\nkind: plan\n---\n\n# 042 · plan\n\n## Work order\n\n1. Save.\n"


def _change(tmp_path: Path, tier: int = 1, stage: str = "build", product: bool = True) -> Path:
    if product:
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, "utf-8", newline="\n")
    folder = tmp_path / ".sdlc" / "work" / "042-keep-drafts"
    folder.mkdir(parents=True)
    text = INTENT.format(tier=tier, stage=stage) + (APPROACH if tier == 1 else "")
    (folder / "intent.md").write_text(text, "utf-8", newline="\n")
    if tier == 2:
        (folder / "spec.md").write_text(SPEC, "utf-8", newline="\n")
        (folder / "plan.md").write_text(PLAN, "utf-8", newline="\n")
    return folder


def _edit(folder: Path, name: str, old: str, new: str) -> None:
    path = folder / name
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), "utf-8", newline="\n")


def _gaps(folder: Path, at: str = "ship") -> list[tuple[str, str]]:
    return [(g["field"], g["detail"]) for g in sdlc.artifact_gaps(folder, folder, at)]


# ---------------------------------------------------------------- R1: the intent


@pytest.mark.portable
@pytest.mark.parametrize("tier", [1, 2])
def test_a_full_intent_has_no_gap(tmp_path: Path, tier: int) -> None:
    assert _gaps(_change(tmp_path, tier)) == []


REMOVALS = [
    ("origin: self\n", "", "origin", "origin: missing"),
    ("origin: self\n", "origin: elsewhere\n", "origin",
     "origin: must be one of host|self, got 'elsewhere'"),
    ("serves: [O1]\n", "", "serves", "serves: missing, and the repo has a product doc"),
    ("serves: [O1]\n", "serves: [O9]\n", "serves",
     "serves: 'O9' isn't an outcome in the product doc"),
    ("## Problem\n\nDrafts vanish when the tab closes.\n", "", "problem",
     "no `## Problem` section"),
    ("Drafts vanish when the tab closes.\n", "", "problem", "`## Problem` is empty"),
    ("## Outcome\n\nA reopened tab shows the draft.\n", "", "outcome", "no `## Outcome` section"),
    ("A reopened tab shows the draft.\n", "\n", "outcome", "`## Outcome` is empty"),
    ("\n## Approach\n\nSave to local storage on each keystroke.\n", "", "approach",
     "no `## Approach` section"),
    ("Save to local storage on each keystroke.\n", "", "approach", "`## Approach` is empty"),
    ("- **Contracts:** none\n",
     "- **Contracts:** <any invariant in the repo's policy doc this comes near, or \"none\">\n",
     "intent scaffold",
     "template text left: `- **Contracts:** <any invariant in the repo's policy doc thi…`"),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("old", "new", "field", "detail"), REMOVALS)
def test_each_missing_intent_field_is_one_gap(tmp_path, old, new, field, detail) -> None:
    folder = _change(tmp_path, 1)
    _edit(folder, "intent.md", old, new)
    assert _gaps(folder) == [(field, detail)]


@pytest.mark.portable
def test_no_product_doc_asks_no_serves_line(tmp_path: Path) -> None:
    folder = _change(tmp_path, 1, product=False)
    _edit(folder, "intent.md", "serves: [O1]\n", "")
    assert _gaps(folder) == []
    _edit(folder, "intent.md", "origin: self\n", "origin: self\nserves: [O1]\n")
    assert _gaps(folder) == [("serves", "serves: set, but there is no product doc")]


@pytest.mark.portable
@pytest.mark.parametrize("empty", ["serves: []\n", "serves:\n"])
def test_an_empty_serves_line_is_the_missing_lines_gap(tmp_path: Path, empty: str) -> None:
    """447: `[]` or a bare `serves:` is no answer, so it owes what a missing line owes, and is
    never taken for `none`."""
    folder = _change(tmp_path, 1)
    _edit(folder, "intent.md", "serves: [O1]\n", empty)
    assert _gaps(folder) == [("serves", "serves: missing, and the repo has a product doc")]
    bare = _change(tmp_path / "bare", 1, product=False)
    _edit(bare, "intent.md", "serves: [O1]\n", empty)
    assert _gaps(bare) == []


@pytest.mark.portable
def test_a_prose_line_opening_with_a_bracket_is_no_gap(tmp_path: Path) -> None:
    folder = _change(tmp_path, 1)
    _edit(folder, "intent.md", "Drafts vanish", "<Ctrl-W> closes it and drafts vanish")
    assert _gaps(folder) == []


@pytest.mark.portable
def test_a_gap_names_its_skill_step(tmp_path: Path) -> None:
    folder = _change(tmp_path, 1)
    _edit(folder, "intent.md", "serves: [O1]\n", "")
    (gap,) = sdlc.artifact_gaps(folder, folder, "sync")
    assert gap["step"] == "/sdlc:intent Step 1 — Interview (What it serves)"
    assert sdlc.gap_lines(folder, [gap]).splitlines()[0] == (
        "⚠  042-keep-drafts/intent.md: serves: missing, and the repo has a product doc. "
        "/sdlc:intent Step 1 — Interview (What it serves) supplies it."
    )


# ---------------------------------------------------------------- R2: a Tier 2's spec and plan


@pytest.mark.portable
def test_a_tier_2_spec_is_owed_from_design_or_at_ship(tmp_path: Path) -> None:
    folder = _change(tmp_path, 2, stage="plan")
    (folder / "spec.md").unlink()
    (folder / "plan.md").unlink()
    assert _gaps(folder, "sync") == []
    assert _gaps(folder, "ship") == [("spec", "no spec.md"), ("plan", "no plan.md")]
    _edit(folder, "intent.md", "stage: plan", "stage: design")
    assert _gaps(folder, "vet") == [("spec", "no spec.md")]


@pytest.mark.portable
def test_a_spec_left_as_the_template_is_a_gap(tmp_path: Path) -> None:
    folder = _change(tmp_path, 2)
    template = (ROOT / "templates" / "spec.md").read_text(encoding="utf-8")
    (folder / "spec.md").write_text(template, encoding="utf-8")
    assert _gaps(folder) == [("spec", "spec.md is still the template")]


@pytest.mark.portable
def test_a_spec_with_one_prompt_line_left_is_a_gap(tmp_path: Path) -> None:
    folder = _change(tmp_path, 2)
    left = (
        "<How it works. The pieces and how they connect, the data each one owns, what happens on "
        "the edge"
    )
    _edit(folder, "spec.md", "Local storage.", left)
    assert _gaps(folder) == [("spec", f"template text left: `{left[:60]}…`")]


@pytest.mark.portable
@pytest.mark.parametrize(
    ("name", "old", "line", "field"),
    [
        ("spec.md", "Local storage.\n",
         "<How it works. The pieces and how they connect, the data each one owns, what happens on "
         "the edge", "spec"),
        ("intent.md", "Drafts vanish when the tab closes.\n",
         "- **Contracts:** <any invariant in the repo's policy doc this comes near, or \"none\">",
         "intent scaffold"),
    ],
    ids=["spec", "intent"],
)  # fmt: skip
def test_a_fenced_prompt_line_is_no_gap(tmp_path: Path, name, old, line, field) -> None:
    """545 R24: a template's prompt line quoted word for word inside a code fence is an example, as
    `is_unfilled()` reads it; the same line outside the fence, after it included, is still a gap."""
    gap = [(field, f"template text left: `{line[:60]}…`")]
    folder = _change(tmp_path, 2)
    _edit(folder, name, old, f"{old}\n```markdown\n{line}\n```\n")
    assert _gaps(folder) == []
    _edit(folder, name, f"{line}\n```\n", f"{line}\n```\n\n{line}\n")
    assert _gaps(folder) == gap


@pytest.mark.portable
def test_a_spec_with_no_numbered_requirement_is_a_gap(tmp_path: Path) -> None:
    folder = _change(tmp_path, 2)
    _edit(folder, "spec.md", "R1. A reopened tab", "A reopened tab")
    assert _gaps(folder) == [("requirements", "`## Requirements` holds no numbered requirement")]


@pytest.mark.portable
def test_a_plan_left_as_the_template_is_a_gap(tmp_path: Path) -> None:
    folder = _change(tmp_path, 2)
    template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    (folder / "plan.md").write_text(template, encoding="utf-8")
    assert _gaps(folder) == [("plan", "plan.md is still the template")]


def _plan_repo(tmp_path: Path, stage: str, plan: str, by: str) -> tuple[Path, Path]:
    """A Tier 2 change at `stage` in a repo, its `plan.md` `written`, the `template` or `none`,
    built by `factory` (a builder session) or by `hand` (only a seed's spec records)."""
    root, folder = _repo(tmp_path, 2)
    _edit(folder, "intent.md", "stage: build", f"stage: {stage}")
    (folder / "runs").mkdir()
    (folder / sdlc.run_records.SPEC_SESSIONS).write_text("s0\n", "utf-8", newline="\n")
    if by == "factory":
        (folder / sdlc.run_records.BUILDER_SESSIONS).write_text("s1\n", "utf-8", newline="\n")
    if plan == "none":
        (folder / "plan.md").unlink()
    elif plan == "template":
        template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
        (folder / "plan.md").write_text(template, "utf-8", newline="\n")
    return root, folder


def _plan_problems(root: Path) -> list[tuple[str, str]]:
    """What `vet` reports of `plan.md`, as `(kind, detail)`."""
    found = sdlc.analyze(root)["problems"]
    return [(p["kind"], p["detail"]) for p in found if "plan.md" in p["detail"]]


@pytest.mark.parametrize("stage", ["build", "test", "ship"])
@pytest.mark.parametrize("plan", ["none", "template"])
def test_a_factory_build_owes_no_plan(tmp_path: Path, stage: str, plan: str) -> None:
    """597 R3: a Tier 2 the factory builds owes no plan at any stage or at ship's bar, with none
    written or the scaffold left, and `vet` reports none."""
    root, folder = _plan_repo(tmp_path, stage, plan, "factory")
    for at in ("sync", "ship", "vet"):
        assert [g for g in sdlc.artifact_gaps(folder, root, at) if g["field"] == "plan"] == [], at
    assert _plan_problems(root) == []


@pytest.mark.parametrize("stage", ["build", "test", "ship"])
@pytest.mark.parametrize("plan", ["none", "template"])
def test_a_hand_build_still_owes_its_plan(tmp_path: Path, stage: str, plan: str) -> None:
    """597 R4: a Tier 2 built by hand, a seed's spec records in its folder included, is refused
    its missing or scaffolded plan at every stage that owes it and at ship's bar, and `vet`
    reports it."""
    root, folder = _plan_repo(tmp_path, stage, plan, "hand")
    gap = "no plan.md" if plan == "none" else "plan.md is still the template"
    for at in ("sync", "ship", "vet"):
        assert [g["detail"] for g in sdlc.artifact_gaps(folder, root, at)] == [gap], at
    want = (
        ("missing artifact", f"tier 2 at stage: {stage} has no plan.md")
        if plan == "none"
        else ("unfilled artifact", f"plan.md is still the template at stage: {stage}")
    )
    assert _plan_problems(root) == [want]


def test_plan_owed_follows_the_table(tmp_path: Path, monkeypatch) -> None:
    """597 R2: who owes the plan is the table's `owes_plan_by`, read by `plan_owed()` alone: a
    factory build named there owes it again, in `artifact_gaps()` and in `vet`."""
    root, folder = _plan_repo(tmp_path, "test", "none", "factory")
    assert _gaps(folder, "vet") == [] and _plan_problems(root) == []
    table = sdlc.run_records.STAGE_LIFECYCLE
    monkeypatch.setitem(table, "owes_plan_by", (*table["owes_plan_by"], "factory"))
    assert _gaps(folder, "vet") == [("plan", "no plan.md")]
    assert _plan_problems(root) == [("missing artifact", "tier 2 at stage: test has no plan.md")]


def test_a_spec_the_spec_writer_drafted_passes(tmp_path: Path) -> None:
    """A spec the factory's spec-writer drafted (428's own, kept as a fixture) is a full spec."""
    folder = _change(tmp_path, 2)
    drafted = ROOT / "tests" / "fixtures" / "output-checks" / "spec-writer-spec.md"
    (folder / "spec.md").write_text(drafted.read_text(encoding="utf-8"), encoding="utf-8")
    assert _gaps(folder) == []


# ---------------------------------------------------------------- R9: each gap's step is real


@pytest.mark.portable
def test_every_gap_step_names_a_real_skill_step() -> None:
    for field, (skill, step, words) in sdlc.GAP_STEPS.items():
        path = ROOT / "skills" / skill / "SKILL.md"
        assert path.is_file(), f"{field}: no skill {skill}"
        text = path.read_text(encoding="utf-8")
        assert re.search(rf"^## {re.escape(step)}\s*$", text, re.M), f"{field}: no `## {step}`"
        assert words in text, f"{field}: {words!r} isn't in {skill}'s SKILL.md"


# ---------------------------------------------------------------- R3, R4, R7: sync, ship, vet


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True,
                          encoding="utf-8")  # fmt: skip
    return done.stdout


def _repo(tmp_path: Path, tier: int = 1) -> tuple[Path, Path]:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    folder = _change(root, tier)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "start")
    return root, folder


class _Tracker:
    def __init__(self) -> None:
        self.calls: list[str] = []

    def sync(self, change: dict) -> dict:
        self.calls.append(change["name"] if isinstance(change, dict) else str(change))
        return {"done": ["body"]}


def test_sync_refuses_an_intent_without_serves_and_tells_no_tracker(
    tmp_path, monkeypatch, capsys
) -> None:
    """The #236 incident: an intent written by hand, `serves:` left out while the repo has a
    product doc, never reaches the issue."""
    root, folder = _repo(tmp_path)
    _edit(folder, "intent.md", "serves: [O1]\n", "")
    fake = _Tracker()
    monkeypatch.setattr(sdlc, "archive_unavailable", lambda home, cfg: None)
    monkeypatch.setattr(sdlc, "tracker", lambda home, cfg: fake)
    capsys.readouterr()
    assert sdlc.cmd_sync(root, "042") == 1
    err = capsys.readouterr().err
    assert "serves: missing, and the repo has a product doc" in err
    assert "/sdlc:intent Step 1 — Interview (What it serves)" in err
    assert fake.calls == []


def test_sync_refuses_a_gap_with_no_tracker_either(tmp_path, capsys) -> None:
    root, folder = _repo(tmp_path)
    _edit(folder, "intent.md", "origin: self\n", "")
    assert sdlc.cmd_sync(root, "042") == 1
    assert "origin: missing" in capsys.readouterr().err


def test_sync_of_a_full_intent_goes_on(tmp_path, capsys) -> None:
    root, _ = _repo(tmp_path)
    assert sdlc.cmd_sync(root, "042") == 0, capsys.readouterr()


def test_ship_refuses_an_intent_without_origin_and_writes_nothing(tmp_path, capsys) -> None:
    root, folder = _repo(tmp_path)
    _edit(folder, "intent.md", "origin: self\n", "")
    before = (folder / "intent.md").read_bytes()
    capsys.readouterr()
    assert sdlc.cmd_ship(root, "042") == 1
    assert "origin: missing" in capsys.readouterr().err
    assert (folder / "intent.md").read_bytes() == before
    assert _git(root, "diff", "--cached", "--name-only") == ""


def _branch_change(tmp_path: Path, by: str, plan: str) -> tuple[Path, Path]:
    """A Tier 2 change at `stage: test` on its own branch, built by `factory` or `hand`, its
    `plan.md` `none` or `written`."""
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", "utf-8", newline="\n")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, "utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "042-keep-drafts")
    folder = _change(root, 2, "test")
    _edit(folder, "intent.md", "impact:\n", "impact: minor\n")
    findings = "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n"
    (folder / "findings.md").write_text(findings, "utf-8", newline="\n")
    if by == "factory":
        (folder / "runs").mkdir()
        (folder / sdlc.run_records.BUILDER_SESSIONS).write_text("s1\n", "utf-8", newline="\n")
    if plan == "none":
        (folder / "plan.md").unlink()
    return root, folder


@pytest.mark.parametrize("plan", ["none", "written"])
def test_ship_commits_a_factory_tier_2_with_no_plan(tmp_path, capsys, plan) -> None:
    """597 R5, R6: ship stages a Tier 2 the factory built with no plan, and a plan its builder
    wrote with the change; a hand-built one with no plan is refused, naming the plan."""
    root, folder = _branch_change(tmp_path, "factory", plan)
    assert sdlc.cmd_ship(root, "042") == 0, capsys.readouterr().err
    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
    staged = _git(root, "diff", "--cached", "--name-only").splitlines()
    rel = ".sdlc/work/042-keep-drafts"
    assert f"{rel}/spec.md" in staged
    assert (f"{rel}/plan.md" in staged) == (plan == "written"), staged
    if plan == "written":
        return
    hand_root, hand = _branch_change(tmp_path / "hand", "hand", "none")
    capsys.readouterr()
    assert sdlc.cmd_ship(hand_root, "042") == 1
    assert "042-keep-drafts/plan.md: no plan.md" in capsys.readouterr().err
    assert "stage: test" in (hand / "intent.md").read_text(encoding="utf-8")
    assert _git(hand_root, "diff", "--cached", "--name-only") == ""


def test_vet_reports_each_gap(tmp_path) -> None:
    root, folder = _repo(tmp_path)
    _edit(folder, "intent.md", "origin: self\n", "")
    found = [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "gap"]
    assert [p["detail"] for p in found] == [
        "intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) "
        "supplies it."
    ]


def test_vet_leaves_a_dropped_or_scaffold_change_alone(tmp_path) -> None:
    """A change still the intent's scaffold, and one dropped with no `origin:`, report no gap: a
    dropped change owes only its reason (502 R18)."""
    root, folder = _repo(tmp_path)
    template = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
    (folder / "intent.md").write_text(template, "utf-8")
    assert [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "gap"] == []
    dropped = INTENT.format(tier=1, stage="dropped")
    dropped = dropped.replace("origin: self\n", "dropped_at: build\n")
    (folder / "intent.md").write_text(dropped + "\n## Dropped\n\nNo longer needed.\n", "utf-8")
    assert [p for p in sdlc.analyze(root)["problems"] if p["dir"].endswith(folder.name)] == []
    (folder / "intent.md").write_text(dropped.replace("stage: dropped", "stage: build"), "utf-8")
    found = [p["detail"] for p in sdlc.analyze(root)["problems"] if p["kind"] == "gap"]
    assert any("origin: missing" in d for d in found), "the control: open, it is a gap"


# ---------------------------------------------------------------- R6: inbox-commit's entries

GOOD_BUG = "## [2026-10-02-1] [bug] It breaks\n\nWhat happens.\n\nSeverity: high\n"
GOOD_IDEA = "## [2026-10-03-1] [idea] Keep drafts longer\n\nA reopened tab shows them.\n"


def _register(tmp_path: Path, *entries: str) -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    _write_register(root, *entries)
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _write_register(root: Path, *entries: str) -> None:
    text = "# Inbox\n\n" + "\n".join(entries)
    (root / ".sdlc" / "work" / "inbox.md").write_text(text, "utf-8", newline="\n")


@both_forms
def test_inbox_commit_refuses_a_bug_without_severity(tmp_path, capsys, form) -> None:
    root = _register(tmp_path)
    _write_register(root, "## [2026-10-02-1] [bug] It breaks\n\nWhat happens.\n")
    head = _git(root, "rev-parse", "HEAD")
    code, out = record(sdlc, form, root, capsys)
    assert code == 1
    assert out["refusals"] == [
        "2026-10-02-1 has no `Severity:` line: /sdlc:bug Step 3 — Draft and show it (Severity:) "
        "writes it"
    ]
    assert _git(root, "rev-parse", "HEAD") == head


@both_forms
def test_inbox_commit_refuses_a_nit_without_raised_by(tmp_path, capsys, form) -> None:
    root = _register(tmp_path)
    nit = (
        "## [2026-10-04-1] [nit] Rename a helper\n\nIts name says less than it does.\n\n"
        "Theme: naming\nPaths: scripts/sdlc.py\nCost: S\nValue: low\n"
    )
    _write_register(root, nit)
    code, out = record(sdlc, form, root, capsys)
    assert code == 1
    assert out["refusals"] == [
        "2026-10-04-1 has no `Raised by: NNN-slug (pass)` line: /sdlc:ship Step 4 — Present "
        "findings and the draft commit (Raised by:) writes it"
    ]


@both_forms
def test_inbox_commit_refuses_an_entry_with_no_description(tmp_path, capsys, form) -> None:
    root = _register(tmp_path)
    _write_register(root, "## [2026-10-03-1] [idea] Keep drafts longer\n")
    code, out = record(sdlc, form, root, capsys)
    assert code == 1
    assert out["refusals"] == [
        "2026-10-03-1 has no line of description: /sdlc:idea Step 3 — Draft and show it ([idea]) "
        "writes it"
    ]


@both_forms
def test_an_older_broken_entry_never_blocks_filing_a_good_one(tmp_path, capsys, form) -> None:
    old = "## [2026-09-01-1] [bug] An old one\n\nIt broke long ago.\n"
    root = _register(tmp_path, old)
    _write_register(root, old, GOOD_IDEA)
    code, out = record(sdlc, form, root, capsys)
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s") == "File 2026-10-03-1\n"


@both_forms
def test_a_good_bug_files(tmp_path, capsys, form) -> None:
    root = _register(tmp_path)
    _write_register(root, GOOD_BUG)
    assert record(sdlc, form, root, capsys)[0] == 0


# ---------------------------------------------------------------- R8: what the factory writes


def _scaffold(tier: int) -> str:
    """The plugin's intent template as `new` stamps it."""
    text = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
    for old, new in (
        ("id: NNN", "id: 042"),
        ("slug: SLUG", "slug: keep-drafts"),
        ("tier: 1", f"tier: {tier}"),
        ("# NNN — TITLE", "# 042 — Keep drafts"),
    ):
        text = text.replace(old, new, 1)  # fmt: skip
    return text


def _writer_draft(tier: int) -> str:
    """A draft as the factory's intent-writer returns it: Problem, Outcome, a Tier 1's
    Approach (`plugins/factory/agents/intent-writer.md`)."""
    approach = "\n## Approach\n\nSave on each keystroke.\n" if tier == 1 else ""
    return (
        f"---\nslug: keep-drafts\ntier: {tier}\n---\n\n# NNN — Keep drafts\n\n"
        "## Problem\n\nDrafts vanish.\n\n## Outcome\n\nThey stay.\n" + approach
    )


@pytest.mark.parametrize("tier", [1, 2])
@pytest.mark.parametrize("product", [True, False])
def test_the_intents_autopilot_and_the_seed_path_write_have_no_gap(
    tmp_path: Path, tier: int, product: bool
) -> None:
    from factory_helpers import factory

    folder = _change(tmp_path, tier, stage="plan", product=product)
    serves = "[O1]" if product else None
    built = {
        "autopilot": factory.autopilot.opened_intent(
            _scaffold(tier), _writer_draft(tier), "2026-10-01-1", [], number="042",
            serves=serves, origin="self",
        ),
        "seed": factory.seeded_intent(
            _scaffold(tier), _writer_draft(tier),
            {"idea": "2026-10-01-1", "origin": "self", **({"serves": serves} if serves else {})},
            "042",
        ),
    }  # fmt: skip
    for name, text in built.items():
        (folder / "intent.md").write_text(text, "utf-8", newline="\n")
        assert _gaps(folder, "sync") == [], name
