"""`preflight`, everything ship's Step 0 looks up about a change in one read-only call, and its
`--question`, ship's WAIT question with each clause decided by code, not the skill's prose."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_preflight", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

NITS = """\
# Inbox

> The note.

## [2026-10-04-1] [nit] A registry that isn't UTF-8 crashes status

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 003-test-lifetimes (correctness)

## [2026-10-20-1] [nit] An idiom

Theme: style
Paths: docs/
Cost: M
Value: low
Raised by: 009-drift-message (cost)
"""

INTENT = """\
---
id: 001
slug: reopen-drafts
tier: 2
impact:
stage: build
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
closes: [12, 15]
---

# 001 — Reopen drafts
"""

CHECKS = """\
# Acceptance checks

> The note.

## The list reopens a draft

```sh
true
```
"""

FULL = (
    "Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, "
    "without the fresh review (<why>), "
    "with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, "
    "with how to recover it shown, "
    "with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, "
    "the bugs shown filed in .sdlc/work/inbox.md, "
    "closing #N and #M when it lands and splitting #K off as a seed, and "
    ".sdlc/work/NNN-<slug>/ stamped shipped, then update its issue? "
    "(yes / fix all 5 first / commit without fixing, recording F2 and F4 as nits / "
    "edit the message)"
)


def _finding(n: int, rank: str = "nit", disposition: str = "recorded") -> dict:
    return {"id": f"F{n}", "rank": rank, "disposition": disposition}


# F2 and F4 recommended, five that could be fixed (F2, F3, F4, F5, F10), and four that can't: one
# already fixed, one dismissed `wrong`, one `intentional`, one pre-existing.
FIVE = [
    _finding(1, "important", "fixed"),
    _finding(2, "nit", "fix"),
    _finding(3, "nit", "recorded"),
    _finding(4, "nit", "fix"),
    _finding(5, "nit", "minor"),
    _finding(6, "nit", "wrong"),
    _finding(7, "preexisting", "recorded"),
    _finding(9, "nit", "intentional"),
    _finding(10, "nit", "recorded"),
]


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


@pytest.fixture
def change(tmp_path: Path) -> tuple[Path, Path]:
    """A repo on a change's branch: notes with an undone item, a nit its diff touches, two issues
    on `closes:`, an acceptance check and a context doc above a changed path."""
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "scripts" / "AGENTS.md").write_text("the scripts\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (folder / "notes.md").write_text("# Notes\n\n- [ ] the empty list\n", encoding="utf-8")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    (root / "scripts" / "sdlc.py").write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    return root, folder


def _json(capsys, run) -> tuple[int, dict]:
    code = run()
    return code, json.loads(capsys.readouterr().out)


def test_preflight_parts_equal_the_single_commands(change, capsys) -> None:
    root, _ = change
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 0, out["problems"]
    assert (out["change"], out["tier"], out["stage"]) == ("001-reopen-drafts", 2, "build")
    assert out["folder"] == ".sdlc/work/001-reopen-drafts"
    singles = {
        "undone": lambda: sdlc.cmd_undone(root, "001"),
        "nits": lambda: sdlc.cmd_nits(root, None, "001"),
        "closes": lambda: sdlc.cmd_closes(root, "001"),
        "checks": lambda: sdlc.cmd_checks(root, "001"),
        "context": lambda: sdlc.cmd_context(root),
    }
    for part, run in singles.items():
        assert out[part] == _json(capsys, run)[1], part
    # The fixture puts something in every part, so equal is never equally empty.
    assert [i["text"] for i in out["undone"]["items"]] == ["the empty list"]
    assert [n["id"] for n in out["nits"]["nits"]] == ["2026-10-04-1"]
    assert [c["number"] for c in out["closes"]["closes"]] == [12, 15]
    assert [c["name"] for c in out["checks"]["checks"]] == ["The list reopens a draft"]
    assert "scripts/AGENTS.md" in [d["path"] for d in out["context"]["docs"]]


def test_preflight_from_a_worktree_asks_for_the_base_branch_once(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    """833: run from a change's worktree, `preflight` detects the base branch once for the repo,
    not once for each checkout, and the git processes it starts are held to a count."""
    home = tmp_path / "repo"
    (home / ".sdlc" / "work").mkdir(parents=True)
    (home / "README.md").write_text("a repo\n", encoding="utf-8")
    (home / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
    (home / ".sdlc" / "config.toml").write_text("", encoding="utf-8")
    _git(home, "init", "-q", "-b", "main")
    _git(home, "add", "-A")
    _git(home, "commit", "-q", "-m", "init")
    root = home / ".claude" / "worktrees" / "001-reopen-drafts"
    _git(home, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(root))
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (root / "code.py").write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    calls = _gits(monkeypatch)
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 0, out["problems"]
    probes = [c for c in calls if c[-1] == "refs/heads/main" and "--verify" in c]
    assert len(probes) == 1, probes
    assert len(calls) == PREFLIGHT_GITS, calls


# The git processes `preflight` starts from a change's worktree in the case above (833).
PREFLIGHT_GITS = 15


def test_preflight_writes_nothing(change, capsys) -> None:
    root, folder = change
    before = (_git(root, "status", "--porcelain"), sorted(p.name for p in folder.iterdir()))
    sdlc.cmd_preflight(root, "001")
    capsys.readouterr()
    after = (_git(root, "status", "--porcelain"), sorted(p.name for p in folder.iterdir()))
    assert before == after


def test_preflight_lists_untracked_paths_outside_the_change(change, capsys) -> None:
    """246 R5: `untracked` names each untracked path outside the change's folder and
    `STATE_FILES`, in `git status`'s order; the folder's own untracked file and `.sdlc/last-id`
    are never in it, and it adds no problem."""
    root, folder = change
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["untracked"] == []
    (root / "tool.lock").write_text("pid\n", encoding="utf-8")
    (root / "scripts" / "new.py").write_text("y = 2\n", encoding="utf-8")
    (folder / "entries.md").write_text("# entries\n", encoding="utf-8")
    (root / ".sdlc" / "last-id").write_text("1\n", encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["untracked"] == ["scripts/new.py", "tool.lock"]
    assert code == 0 and out["problems"] == [], out["problems"]


def test_preflight_exits_1_on_a_part_s_problems_and_prints_every_part(change, capsys) -> None:
    root, folder = change
    (folder / "checks.md").write_text("# Acceptance checks\n\n```sh\ntrue\n```\n")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 1
    assert out["problems"] and all(p.startswith("checks: ") for p in out["problems"])
    assert {"undone", "nits", "closes", "checks", "context"} <= out.keys()


def test_preflight_names_the_branches_that_apply(change, capsys) -> None:
    """The fixture has an undone item and two issues on `closes:`; a factory run's decision puts
    its file first."""
    root, folder = change
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["branches"] == ["undone.md", "closes.md", "docs.md"], "scripts/ is outside tests/"
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["branches"] == ["factory.md", "undone.md", "closes.md"]


# A plain change's parts: nothing undone, nothing to close, no risk, no cases.
PLAIN = {
    "undone": {"items": []},
    "closes": {"closes": []},
    "risk": {"sensitive": [], "irreversible": [], "deep": False},
    "cases": {"available": False},
    "decisions": {"assumed": [], "blocking": [], "problems": []},
    "passes": {name: {"applies": False, "why": "x"} for name in ("security", "behaviour", "ui")},
}


def _passes(*names: str) -> dict:
    """The `passes` part with `names` applying."""
    return {n: {"applies": n in names, "why": None} for n in ("security", "behaviour", "ui")}


@pytest.mark.parametrize(
    "part, value, expected",
    [
        (None, None, []),
        ("undone", {"items": [{"line": 3, "text": "x"}]}, ["undone.md"]),
        ("closes", {"closes": [{"number": 12}]}, ["closes.md"]),
        ("risk", {"sensitive": [], "irreversible": ["defaults/x.md"], "deep": False},
         ["recover.md"]),
        ("risk", {"sensitive": ["check.sh"], "irreversible": [], "deep": True}, ["fresh.md"]),
        ("risk", None, []),
        ("cases", {"available": True, "cases": {}, "scope": ["ship"]}, ["cases.md"]),
        ("cases", {"available": True, "cases": {}, "scope": []}, []),
        ("passes", _passes("security"), ["security.md"]),
        ("passes", _passes("behaviour"), ["behaviour.md"]),
        ("passes", _passes("ui"), ["ui.md"]),
        ("passes", _passes("ui", "security", "behaviour"),
         ["security.md", "behaviour.md", "ui.md"]),
        # 254 R2: an open default or blocking line, with or without a decision.md.
        ("decisions", {"assumed": [{"id": "D2"}], "blocking": [], "problems": []},
         ["assumed.md"]),
        ("decisions", {"assumed": [], "blocking": [{"id": "D3"}], "problems": []},
         ["assumed.md"]),
        ("decisions", {"assumed": [], "blocking": [], "problems": []}, []),
    ],
)  # fmt: skip
def test_ship_branches_condition(tmp_path: Path, part, value, expected) -> None:
    parts = {**PLAIN, **({part: value} if part else {})}
    assert sdlc.ship_branches(parts, tmp_path) == expected


def test_preflight_refuses_an_unknown_id(change, capsys) -> None:
    root, _ = change
    assert sdlc.cmd_preflight(root, "009") == 1
    assert capsys.readouterr().out == ""


def _ask(**kw) -> tuple[str | None, str | None]:
    args = {"folder": ".sdlc/work/001-reopen-drafts", "closes": [], "target": "github",
            "context": False, "nits": False, "closing": [], "split": [],
            "register": ".sdlc/work/inbox.md"}  # fmt: skip
    return sdlc.ship_question(**(args | kw))


def test_question_with_every_clause_matches_ship_s_example() -> None:
    """The skill's example sentence, every clause in, is what the script renders: N, M and K
    stand in for the numbers, and the folder for the change's."""
    question, why = _ask(folder=".sdlc/work/NNN-<slug>", closes=[1, 2, 3], context=True,
                         nits=True, bugs=True, closing=[1, 2], split=[3],
                         sensitive=["<a>", "<b>"], irreversible=True,
                         fresh={"ran": False, "why": "<why>"}, findings=FIVE,
                         assumed=["D2", "D3", "D4"], changed=["D4"])  # fmt: skip
    assert why is None
    assert question == FULL.replace("#N", "#1").replace("#M", "#2").replace("#K", "#3")
    skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    assert FULL in " ".join(skill.split()), "the skill shows the same sentence"


SHIPPED = ".sdlc/work/001-reopen-drafts/ stamped shipped"


@pytest.mark.parametrize(
    "kw, expected",
    [
        ({}, f"Commit this, with {SHIPPED}, then update its issue?"),
        ({"target": "none"}, f"Commit this, with {SHIPPED}? (yes"),
        ({"context": True}, f"Commit this, with the context update shown, and {SHIPPED}, then"),
        ({"nits": True}, "Commit this, the nits shown recorded in .sdlc/work/inbox.md, and .sdlc"),
        ({"bugs": True}, "Commit this, the bugs shown filed in .sdlc/work/inbox.md, and .sdlc"),
        ({"closes": [4], "closing": [4]}, "Commit this, closing #4 when it lands, and .sdlc"),
        ({"closes": [4, 5], "closing": [5, 4]}, "closing #4 and #5 when it lands, and"),
        ({"closes": [4, 5, 6], "closing": [4, 5, 6]}, "closing #4, #5 and #6 when it lands, and"),
        ({"closes": [4], "split": [4]}, "Commit this, splitting #4 off as a seed, and"),
        ({"closes": [4, 5], "split": [4, 5]}, "splitting #4 and #5 off as seeds, and"),
        (
            {"closes": [4, 5], "closing": [4], "split": [5]},
            "closing #4 when it lands and splitting #5 off as a seed, and",
        ),
    ],
)
def test_question_clause(kw, expected) -> None:
    question, why = _ask(**kw)
    assert why is None and question.startswith("Commit this") and expected in question
    if "context" not in kw:
        assert "context update" not in question
    if "nits" not in kw:
        assert "nits shown" not in question
    if "bugs" not in kw:
        assert "bugs shown" not in question
    if not kw.get("closing"):
        assert "closing" not in question
    if not kw.get("split"):
        assert "splitting" not in question
    assert question.endswith("? (yes / edit the message)")


@pytest.mark.parametrize(
    "findings, lead, options",
    [
        ([], "Commit this, with", "(yes / edit the message)"),
        ([_finding(1, "nit", "fixed")], "Commit this, with", "(yes / edit the message)"),
        (
            [_finding(1, "nit", "recorded"), _finding(2, "nit", "minor")],
            "Commit this, with",
            "(yes / fix all 2 first / edit the message)",
        ),
        (
            [_finding(1, "nit", "fix")],
            "Fix F1, then commit this, with",
            "(yes / commit without fixing, recording F1 as a nit / edit the message)",
        ),
        (
            [_finding(1, "important", "fix"), _finding(2, "nit", "fix")],
            "Fix F1 and F2, then commit this, with",
            "(yes / edit the message)",
        ),
        (
            [_finding(1, "important", "fix"), _finding(2, "nit", "recorded")],
            "Fix F1, then commit this, with",
            "(yes / fix all 2 first / edit the message)",
        ),
        (FIVE, "Fix F2 and F4, then commit this, with", "(yes / fix all 5 first / commit"),
    ],
    ids=[
        "none",
        "all-fixed",
        "fixable-only",
        "one-nit",
        "important-in-fix",
        "more-fixable",
        "five",
    ],  # fmt: skip
)
def test_question_leads_with_what_ship_recommends(findings, lead, options) -> None:
    question, why = _ask(findings=findings)
    assert why is None and question.startswith(lead) and options in question


def test_an_open_finding_asks_to_fix_and_review_again_never_to_commit() -> None:
    findings = [
        _finding(1, "important", "open"),
        _finding(2, "nit", "fix"),
        _finding(3, "nit", "recorded"),
    ]
    question, why = _ask(findings=findings, context=True, closes=[4], closing=[4])
    assert why is None
    assert (
        question == "Fix F1 and F2, then review again? (yes / fix all 3 first / edit the findings)"
    )
    question, why = _ask(findings=findings, closes=[4])
    assert question is None and "#4 on closes: but given to neither" in why


def test_a_repeated_issue_number_reads_once() -> None:
    question, _ = _ask(closes=[4], closing=[4, 4])
    assert "closing #4 when it lands" in question and "#4 and #4" not in question


def test_the_old_option_is_gone_everywhere() -> None:
    for folder in ("scripts", "skills"):
        for path in (ROOT / folder).rglob("*"):
            if path.is_file() and path.suffix in (".py", ".md"):
                assert "fix a finding first" not in path.read_text(encoding="utf-8"), path


@pytest.mark.parametrize(
    "kw, why",
    [
        ({"closes": [4], "closing": [4, 9]}, "#9 not on the change's closes: line"),
        ({"closes": [4], "closing": [4], "split": [4]}, "#4 given to both"),
        ({"closes": [4, 5], "closing": [4]}, "#5 on closes: but given to neither"),
    ],
    ids=["not-on-closes", "given-to-both", "left-out"],
)
def test_question_refuses_issues_that_don_t_partition_closes(kw, why) -> None:
    question, said = _ask(**kw)
    assert question is None and why in said


def test_the_question_s_flags_without_question_are_refused_not_dropped(
    change, capsys, monkeypatch
) -> None:
    root, _ = change
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "preflight", "001", "--closing", "12", "--nits"])
    assert sdlc.main() == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "--nits, --closing only word ship's question; add --question" in captured.err


def test_question_through_the_command(change, capsys) -> None:
    root, _ = change
    assert sdlc.cmd_ship_question(root, "001", True, False, [12], [15]) == 0
    printed = capsys.readouterr().out.strip()
    assert printed == (
        "Commit this, with the context update shown, closing #12 when it lands and splitting "
        "#15 off as a seed, and .sdlc/work/001-reopen-drafts/ stamped shipped? "
        "(yes / edit the message)"
    ), "no tracker configured, so no issue update"
    assert sdlc.cmd_ship_question(root, "001", False, False, [12], []) == 1
    captured = capsys.readouterr()
    assert captured.out == "" and "#15 on closes: but given to neither" in captured.err


def test_the_command_reads_findings_md_for_the_recommendation_and_the_fresh_review(
    change, capsys
) -> None:
    root, folder = change
    (folder / "findings.md").write_text(
        "# Findings\n\n> The note.\n> Fresh review: skipped, no Agent tool here\n\n"
        "## F1. [nit] [cost] A helper with one caller\n\nEvidence: a.py:1\nClass: c\n"
        "Disposition: fix\nFix: inline it\n",
        encoding="utf-8",
    )
    assert sdlc.cmd_ship_question(root, "001", False, False, [12], [15]) == 0
    printed = capsys.readouterr().out.strip()
    assert printed.startswith("Fix F1, then commit this, without the fresh review (no Agent tool")
    assert printed.endswith(
        "(yes / commit without fixing, recording F1 as a nit / edit the message)"
    )
    (folder / "findings.md").write_text(
        "# Findings\n\n## F1. [nit] [cost] A helper\n\n"
        "Evidence: a.py:1\nClass: c\nDisposition: fix\n",
        encoding="utf-8",
    )
    assert sdlc.cmd_ship_question(root, "001", False, False, [12], [15]) == 1
    captured = capsys.readouterr()
    assert captured.out == "" and "`fix` with no `Fix:`" in captured.err


def test_preflight_and_nits_are_allowed_without_a_prompt() -> None:
    assert {"preflight", "nits", "findings"} <= set(sdlc.READ_ONLY)


# ---------------------------------------------------------------- ship's passes (143)

SPEC = """\
---
id: 001
slug: reopen-drafts
kind: spec
created: 2026-10-01
updated: 2026-10-01
---

# 001 — Reopen drafts · spec

## Requirements

R1. A saved draft reopens with its text, and `test_reopen` fails if it doesn't.

## Verification

```bash
python -c "import drafts"
```
"""

UI = """\
[ui]
serve = "python -m http.server {port}"
shoot = "shoot {url} {out}"
paths = ["web/"]
pages = ["/", "/drafts"]
widths = [[1280, 800]]
"""


def _on_main(root: Path, files: dict[str, str | None]) -> None:
    """Commit `files` (None: remove one) on `main`, then rebase the change's branch onto it, as
    `sdlc.py base` would: `[review]` is read from the checkout's copy of the base branch."""
    _git(root, "checkout", "-q", "main")
    for rel, text in files.items():
        if text is None:
            _git(root, "rm", "-q", "--ignore-unmatch", rel)
            continue
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
        _git(root, "add", rel)
    _git(root, "commit", "-q", "--allow-empty", "-m", "base")
    _git(root, "checkout", "-q", "001-reopen-drafts")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "rebase", "-q", "main")


def _passes_of(capsys, root: Path) -> dict:
    sdlc.cmd_preflight(root, "001")
    return json.loads(capsys.readouterr().out)


def test_preflight_passes_security(change, capsys) -> None:
    """R2: a deep diff with no decision.md gets the security pass; shallow, or a factory run,
    doesn't."""
    root, folder = change
    out = _passes_of(capsys, root)
    assert out["passes"]["security"]["applies"] is False and "security.md" not in out["branches"]
    _on_main(root, {".sdlc/config.toml": '[review]\nsensitive = ["scripts/"]\n'})
    out = _passes_of(capsys, root)
    assert out["risk"]["deep"] and out["passes"]["security"] == {"applies": True, "why": None}
    assert "security.md" in out["branches"]
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    out = _passes_of(capsys, root)
    assert out["passes"]["security"]["applies"] is False
    assert "factory" in out["passes"]["security"]["why"]


def test_preflight_passes_behaviour(change, capsys) -> None:
    """R3: Tier 2 with a filled spec and no decision.md; never Tier 1, an unfilled spec or a
    factory run."""
    root, folder = change
    out = _passes_of(capsys, root)
    assert out["passes"]["behaviour"]["applies"] is False, "no spec.md"
    (folder / "spec.md").write_text(
        "# Spec\n\n## Requirements\n\n<one>\n\n<two>\n\n<three>\n\n<four>\n", encoding="utf-8"
    )
    assert sdlc.is_unfilled(folder / "spec.md")
    assert _passes_of(capsys, root)["passes"]["behaviour"]["applies"] is False, "unfilled"
    (folder / "spec.md").write_text(SPEC, encoding="utf-8")
    out = _passes_of(capsys, root)
    assert out["passes"]["behaviour"] == {"applies": True, "why": None}
    assert "behaviour.md" in out["branches"]
    intent = folder / "intent.md"
    intent.write_text(INTENT.replace("tier: 2", "tier: 1"), encoding="utf-8")
    assert _passes_of(capsys, root)["passes"]["behaviour"]["applies"] is False, "Tier 1"
    intent.write_text(INTENT, encoding="utf-8")
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    assert _passes_of(capsys, root)["passes"]["behaviour"]["applies"] is False, "factory"


def test_preflight_names_none_of_the_passes_on_a_factory_run(change, capsys) -> None:
    """R19: a deep, Tier 2, [ui]-touching factory run reads factory.md, never a new branch."""
    root, folder = change
    _on_main(root, {".sdlc/config.toml": '[review]\nsensitive = ["web/"]\n',
                    ".sdlc/factory.toml": UI})  # fmt: skip
    (root / "web").mkdir()
    (root / "web" / "drafts.css").write_text("a {}\n", encoding="utf-8")
    (folder / "spec.md").write_text(SPEC, encoding="utf-8")
    out = _passes_of(capsys, root)
    assert {"security.md", "behaviour.md", "ui.md"} <= set(out["branches"])
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    out = _passes_of(capsys, root)
    assert not {"security.md", "behaviour.md", "ui.md"} & set(out["branches"])
    assert not any(p["applies"] for p in out["passes"].values())


def _web(root: Path) -> Path:
    (root / "web").mkdir(exist_ok=True)
    css = root / "web" / "drafts.css"
    css.write_text("a {}\n", encoding="utf-8")
    return css


def test_preflight_passes_ui(change, capsys) -> None:
    """R4: only a complete [ui] on the base branch, a diff touching its paths, and no
    decision.md."""
    root, folder = change
    _web(root)
    assert _passes_of(capsys, root)["passes"]["ui"]["applies"] is False, "no factory.toml"
    _on_main(root, {".sdlc/factory.toml": UI.replace('shoot = "shoot {url} {out}"\n', "")})
    assert _passes_of(capsys, root)["passes"]["ui"]["applies"] is False, "no shoot"
    _on_main(root, {".sdlc/factory.toml": UI.replace('["web/"]', '["app/"]')})
    out = _passes_of(capsys, root)["passes"]["ui"]
    assert out["applies"] is False and "no [ui] path" in out["why"], "untouched"
    _on_main(root, {".sdlc/factory.toml": UI})
    out = _passes_of(capsys, root)
    assert out["passes"]["ui"]["applies"] is True and "ui.md" in out["branches"]
    assert out["passes"]["ui"]["shots"] == []
    assert out["passes"]["ui"]["why"].startswith("no screenshots of this change")
    # With the factory enabled, the why points at the command that takes them (seed
    # 2026-11-18-57); ship never runs it.
    settings = root / ".claude" / "settings.local.json"
    settings.parent.mkdir(exist_ok=True)
    for on, why in ((False, "sdlc-factory isn't enabled, so none can be taken"),
                    (True, "take them with factory.py shots 001 --round 1 --role ui")):  # fmt: skip
        enabled = {"enabledPlugins": {"sdlc-factory@sdlc": on}}
        settings.write_text(json.dumps(enabled), encoding="utf-8")
        out = _passes_of(capsys, root)["passes"]["ui"]
        assert out["why"] == f"no screenshots of this change: {why}", out
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    assert _passes_of(capsys, root)["passes"]["ui"]["applies"] is False, "factory"


def test_ui_is_read_from_the_base_branch(change, capsys) -> None:
    """R4: a change that removes or narrows [ui] in its own checkout keeps its UI review."""
    root, _ = change
    _on_main(root, {".sdlc/factory.toml": UI})
    _web(root)
    toml = root / ".sdlc" / "factory.toml"
    toml.write_text(UI.replace('["web/"]', '["app/"]'), encoding="utf-8")
    assert _passes_of(capsys, root)["passes"]["ui"]["applies"] is True, "narrowed"
    toml.unlink()
    assert _passes_of(capsys, root)["passes"]["ui"]["applies"] is True, "removed"


def _shoot(root: Path, label: str, role: str = "ui", problem: str | None = None,
           skip: str | None = None, when: float = 2_000_000_000.0) -> Path:  # fmt: skip
    """A screenshot set as `factory.py shots` leaves one, its record stamped `when`."""
    import os

    where = root / ".sdlc" / "reports" / "shots" / "001-reopen-drafts" / label / role
    where.mkdir(parents=True)
    for name in ("index-1280x800.png", "drafts-1280x800.png"):
        if name != skip:
            (where / name).write_bytes(b"\x89PNG\r\n\x1a\n")
    record = where / "shots.json"
    record.write_text(json.dumps({"problem": problem, "shots": []}), encoding="utf-8")
    os.utime(record, (when, when))
    return record


def test_current_shots_are_listed_newest_first(change, capsys) -> None:
    """R6: the newest set that finished, with every PNG, newer than every changed [ui] path."""
    import os

    root, _ = change
    _on_main(root, {".sdlc/factory.toml": UI})
    css = _web(root)
    os.utime(css, (1_000_000_000, 1_000_000_000))
    _shoot(root, "round-1", when=1_500_000_000)
    _shoot(root, "round-2", "ux", when=1_600_000_000)
    out = _passes_of(capsys, root)["passes"]["ui"]
    shots = ".sdlc/reports/shots/001-reopen-drafts/round-2/ux"
    assert out["shots"] == [f"{shots}/index-1280x800.png", f"{shots}/drafts-1280x800.png"]
    assert out["why"] is None


def test_a_base_set_is_never_read_as_the_change_s_shots(change, capsys) -> None:
    """651 R15: the factory's base set, `shots/<change>/base/`, newer than a round's set, never
    stands in for it: the round's set is listed; with the base set alone, none is."""
    import os

    root, _ = change
    _on_main(root, {".sdlc/factory.toml": UI})
    os.utime(_web(root), (1_000_000_000, 1_000_000_000))
    base = root / ".sdlc" / "reports" / "shots" / "001-reopen-drafts" / "base"
    base.mkdir(parents=True)
    for name in ("index-1280x800.png", "drafts-1280x800.png"):
        (base / name).write_bytes(b"\x89PNG\r\n\x1a\n")
    (base / "shots.json").write_text(json.dumps({"problem": None, "shots": []}), "utf-8")
    os.utime(base / "shots.json", (1_900_000_000, 1_900_000_000))
    out = _passes_of(capsys, root)["passes"]["ui"]
    assert out["shots"] == [], out
    _shoot(root, "round-1", when=1_500_000_000)
    out = _passes_of(capsys, root)["passes"]["ui"]
    shots = ".sdlc/reports/shots/001-reopen-drafts/round-1/ui"
    assert out["shots"] == [f"{shots}/index-1280x800.png", f"{shots}/drafts-1280x800.png"], out


@pytest.mark.parametrize(
    "kw, why",
    [
        ({"problem": "the dev server came up on none of 3 ports"}, "didn't finish: the dev server"),
        ({"skip": "drafts-1280x800.png"}, "screenshots missing drafts-1280x800.png"),
    ],
    ids=["problem", "missing-png"],
)
def test_a_set_that_didn_t_finish_is_never_listed(change, capsys, kw, why) -> None:
    import os

    root, _ = change
    _on_main(root, {".sdlc/factory.toml": UI})
    os.utime(_web(root), (1_000_000_000, 1_000_000_000))
    _shoot(root, "round-1", **kw)
    out = _passes_of(capsys, root)["passes"]["ui"]
    assert out["shots"] == [] and why in out["why"]


def test_stale_shots_are_not_current(change, capsys) -> None:
    """R6: a changed [ui] path touched after the shots leaves them unlisted, saying which."""
    import os

    root, _ = change
    _on_main(root, {".sdlc/factory.toml": UI})
    css = _web(root)
    os.utime(css, (1_000_000_000, 1_000_000_000))
    _shoot(root, "round-1", when=1_500_000_000)
    assert _passes_of(capsys, root)["passes"]["ui"]["shots"], "current before the edit"
    os.utime(css, (1_700_000_000, 1_700_000_000))
    out = _passes_of(capsys, root)["passes"]["ui"]
    assert out["shots"] == [] and out["why"] == "screenshots older than web/drafts.css"


# ---------------------------------------------------------------- ship's preview (210)

TWO_FINDINGS = (
    "# Findings\n\n> The note.\n\n"
    "## F1. [nit] [cost] A helper with one caller\n\nEvidence: a.py:1\nClass: c\n"
    "Disposition: fix\nFix: inline it\n\n"
    "## F2. [important] [correctness] The empty list crashes\n\nEvidence: b.py:2\nClass: c\n"
    "Disposition: fixed\n"
)


def _preview(root: Path, capsys, *flags: str) -> tuple[int, str, str]:
    import os

    here = os.getcwd()
    os.chdir(root)
    try:
        with pytest.MonkeyPatch.context() as mp:
            mp.setattr("sys.argv", ["sdlc.py", "preflight", "001", *flags])
            code = sdlc.main()
    finally:
        os.chdir(here)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_preflight_preview_lists_findings_paths_and_stamp(change, capsys) -> None:
    """210 R7: what ship's yes commits, by the script: each finding with its id, rank and
    disposition, every path the diff touches against the merge base (a rename by both), and the
    stamp line, plain text. A clause flag with it is refused (235 R6)."""
    root, folder = change
    (folder / "findings.md").write_text(TWO_FINDINGS, encoding="utf-8")
    _git(root, "mv", "README.md", "READ.md")
    code, out, err = _preview(root, capsys, "--preview")
    assert code == 0, err
    assert out.splitlines() == [
        "Findings:",
        "F1 nit → fix: A helper with one caller",
        "F2 important → fixed: The empty list crashes",
        "Paths:",
        "A .sdlc/work/001-reopen-drafts/checks.md",
        "A .sdlc/work/001-reopen-drafts/intent.md",
        "A .sdlc/work/001-reopen-drafts/notes.md",
        "R README.md → READ.md",
        "A scripts/sdlc.py",
        "A .sdlc/work/001-reopen-drafts/findings.md",
        ".sdlc/work/001-reopen-drafts/ stamped shipped",
    ]


def test_preflight_preview_without_findings_says_none(change, capsys) -> None:
    root, _ = change
    code, out, _ = _preview(root, capsys, "--preview")
    assert code == 0 and out.splitlines()[0] == "Findings: none"


def test_preflight_preview_is_cut_past_forty_lines(change, capsys) -> None:
    """210 R4, R7: a diff of many files keeps the first 40 lines; ship shows the rest above."""
    root, _ = change
    for n in range(50):
        (root / f"f{n:02}.txt").write_text("x\n", encoding="utf-8")
    code, out, _ = _preview(root, capsys, "--preview")
    lines = out.splitlines()
    assert code == 0 and len(lines) == sdlc.PREVIEW_LINES + 1
    assert lines[-1].startswith("… ") and lines[-1].endswith(" more lines, shown above")


def test_preflight_preview_writes_nothing(change, capsys) -> None:
    """210 R12."""
    root, folder = change
    (folder / "findings.md").write_text(TWO_FINDINGS, encoding="utf-8")
    before = _git(root, "status", "--porcelain")
    assert _preview(root, capsys, "--preview")[0] == 0
    assert _git(root, "status", "--porcelain") == before


def test_preflight_preview_refuses_a_bad_findings_md_as_the_question_does(change, capsys) -> None:
    root, folder = change
    (folder / "findings.md").write_text(
        "# Findings\n\n## F1. [nit] [cost] A helper\n\nEvidence: a.py:1\nClass: c\n"
        "Disposition: fix\n",
        encoding="utf-8",
    )
    code, out, err = _preview(root, capsys, "--preview")
    question = _preview(root, capsys, "--question", "--closing", "12", "--split", "15")
    assert (code, out) == (1, "") and err == question[2]
    assert "`fix` with no `Fix:`" in err


def test_preflight_preview_and_question_are_refused_together(change, capsys) -> None:
    root, _ = change
    code, out, err = _preview(root, capsys, "--preview", "--question")
    assert (code, out) == (1, "") and "--question and --preview" in err


def test_preflight_reports_ci_and_never_refuses_on_it(change, capsys, gh) -> None:
    """R7: the base's CI is a part of its own, read through the tracker with `CI_FRESH`; a red one
    is never a problem and never changes the exit code."""
    root, _ = change
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["ci"]["state"] == "unknown" and out["ci"]["why"], "no tracker, no tracking ref"
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[git]\npush = []\n', encoding="utf-8"
    )
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    _git(root, "update-ref", "refs/remotes/origin/main", "main")
    sha = _git(root, "rev-parse", "main")
    state = Path(os.environ["FAKE_GH_STATE"])
    runs = [{"workflowName": "check", "status": "completed", "conclusion": "failure",
             "url": "https://ci/1", "headSha": sha}]  # fmt: skip
    state.write_text(json.dumps({"issues": [], "calls": [], "runs": runs}), encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["ci"] == {"state": "red", "branch": "main", "sha": sha,
                         "runs": [{"name": "check", "status": "completed",
                                   "conclusion": "failure", "url": "https://ci/1"}],
                         "failed": ["check"], "url": "https://ci/1", "why": None}  # fmt: skip
    assert code == 0 and out["problems"] == [], "red CI never refuses"


# ---------------------------------------------------------------- the docs pass (227)


def _only(tmp_path: Path, path: str, docs: dict[str, str] | None = None) -> Path:
    """A repo on change 001's branch whose diff touches `path` alone, with `docs` on the base
    branch."""
    root = tmp_path / "only"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    for rel, text in (docs or {}).items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    return root


def test_preflight_passes_docs_on_a_path_outside_tests(tmp_path, capsys) -> None:
    """R9: a diff touching `src/a.py` gets the docs pass and its side file."""
    out = _passes_of(capsys, _only(tmp_path, "src/a.py"))
    assert out["passes"]["docs"] == {"applies": True, "why": None}
    assert "docs.md" in out["branches"]


def test_preflight_skips_docs_on_a_test_no_doc_names(tmp_path, capsys) -> None:
    """R9: `tests/test_a.py` alone, which no doc names and no CLAUDE.md sits above, doesn't."""
    out = _passes_of(capsys, _only(tmp_path, "tests/test_a.py"))
    assert out["passes"]["docs"]["applies"] is False and "docs.md" not in out["branches"]
    assert "no doc" in out["passes"]["docs"]["why"]


def test_preflight_passes_docs_on_a_test_a_doc_names(tmp_path, capsys) -> None:
    """R9 (b), over the base branch's list: a reviewed doc naming the test calls it in."""
    docs = {
        ".sdlc/config.toml": '[docs]\nreviewed = ["site/"]\n',
        "site/a.md": "Run tests/test_a.py first.\n",
    }
    out = _passes_of(capsys, _only(tmp_path, "tests/test_a.py", docs))
    assert out["passes"]["docs"]["applies"] is True


def test_preflight_names_no_docs_pass_on_a_factory_run(tmp_path, capsys) -> None:
    root = _only(tmp_path, "src/a.py")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    out = _passes_of(capsys, root)
    assert out["passes"]["docs"]["applies"] is False and "docs.md" not in out["branches"]


def test_preview_refuses_the_question_s_flags_rather_than_ignoring_them(
    change, capsys, monkeypatch
) -> None:
    """235 R6: `--preview` asks no question, so a clause flag given with it is refused."""
    root, _ = change
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "preflight", "001", "--preview", "--nits"])
    assert sdlc.main() == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "--nits only word ship's question, which --preview doesn't ask" in captured.err


# ---------------------------------------------------------------- a stopped run's ledger (254)

# A ledger with one of each line ship must tell apart: an open default with its alternatives, a
# superseded one, a settled one, an open look, a confirmed one, an open default with no options,
# and one autopilot answered.
LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder, default): Page the list at 50?\n"
    "  - OPTION: 50 — one screen's worth\n"
    "  - OPTION: 100 — fewer pages\n"
    "  - WHY: the spec's list view shows 50\n"
    "- [x] D2 (builder, default): Keep the badge? → superseded by D6\n"
    "- [x] D3 (builder, default): Sort by date? → settled by the approver: spec R4\n"
    "- [ ] D4 (approver round 2, look): The drawer's spacing\n"
    "- [x] D5 (code, default): Name it drafts? → decided: the assumed default, confirmed when "
    "landing\n"
    "- [ ] D6 (code, default): Drop the badge on a shipped card?\n"
    "- [x] D7 (builder, blocking): Keep 30 days? → decided by autopilot: 30 days\n"
)
BLOCKING = "- [ ] D8 (builder, blocking): Keep drafts forever?\n"


def test_preflight_reads_the_ledger_s_open_lines(change, capsys) -> None:
    """254 R1: `decisions` lists each open default with its options and why, and nothing that is
    a look, superseded, settled, decided or autopilot's."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    part = out["decisions"]
    assert [(d["id"], d["by"], d["text"]) for d in part["assumed"]] == [
        ("D1", "builder", "Page the list at 50?"),
        ("D6", "code", "Drop the badge on a shipped card?"),
    ]
    assert part["assumed"][0]["options"] == [
        {"option": "50", "notes": "one screen's worth"},
        {"option": "100", "notes": "fewer pages"},
    ]
    assert part["assumed"][0]["why"] == "the spec's list view shows 50"
    assert part["assumed"][1]["options"] == [] and part["assumed"][1]["why"] is None
    assert part["blocking"] == [] and part["problems"] == []
    assert out["problems"] == []


def test_preflight_s_decisions_part_is_empty_without_a_ledger(change, capsys) -> None:
    """254 R1: no `decisions.md`, nothing listed."""
    root, _ = change
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["decisions"] == {"assumed": [], "blocking": [], "problems": []}


def test_preflight_refuses_an_open_blocking_line(change, capsys) -> None:
    """254 R3: an open blocking line, or an open box that won't read, is a problem naming it."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER + BLOCKING, encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 1
    assert [d["id"] for d in out["decisions"]["blocking"]] == ["D8"]
    said = [p for p in out["problems"] if p.startswith("decisions: ")]
    assert len(said) == 1 and "D8" in said[0], out["problems"]
    (folder / "decisions.md").write_text(LEDGER + "- [ ] Keep drafts?\n", encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 1 and out["problems"] == [f"decisions: {sdlc.run_records.GARBLED_LEDGER}"]


def test_preflight_names_assumed_md_for_a_stopped_run(change, capsys) -> None:
    """254 R2: an open default with no `decision.md` names `assumed.md`; with one, both."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["branches"][0] == "assumed.md"
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert out["branches"][:2] == ["factory.md", "assumed.md"]


ASK = ("--question", "--closing", "12", "--split", "15")


def test_ship_question_confirms_each_open_default(change, capsys) -> None:
    """254 R4: the script reads the ledger itself, and the question confirms every open default,
    one or several, and none without a ledger."""
    root, folder = change
    code, out, _ = _preview(root, capsys, *ASK)
    assert code == 0 and "assumed decision" not in out
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    code, out, err = _preview(root, capsys, *ASK)
    assert code == 0, err
    assert "Commit this, with assumed decisions D1 and D6 confirmed as shown, closing #12" in out
    one = LEDGER.replace("- [ ] D6", "- [x] D6").replace("card?\n", "card? → decided: no\n")
    (folder / "decisions.md").write_text(one, encoding="utf-8")
    code, out, _ = _preview(root, capsys, *ASK)
    assert code == 0 and "with assumed decision D1 confirmed as shown, closing" in out


@pytest.mark.parametrize(
    "changed, clause",
    [
        (["D6"], "with assumed decision D1 confirmed as shown and D6 changed as shown, closing"),
        (["D1", "D6"], "with assumed decisions D1 and D6 changed as shown, closing"),
        (["D6", "D6"], "with assumed decision D1 confirmed as shown and D6 changed as shown,"),
    ],
)
def test_ship_question_names_a_changed_default(change, capsys, changed, clause) -> None:
    """254 R4: `--changed D<n>` says that one changed; the rest are confirmed, never both."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    flags = [f for d in changed for f in ("--changed", d)]
    code, out, err = _preview(root, capsys, *ASK, *flags)
    assert code == 0, err
    assert clause in out
    assert not any(f"{d} confirmed" in out for d in changed)


@pytest.mark.parametrize("given", ["D4", "D5", "D8", "D9", "x"])
def test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default(
    change, capsys, given
) -> None:
    """254 R5: a look, a ticked default, a blocking line, an unknown id or a word: refused."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER + BLOCKING, encoding="utf-8")
    code, out, err = _preview(root, capsys, *ASK, "--changed", given)
    assert (code, out) == (1, "")
    assert f"--changed {given}: not an open default" in err and "Not asking." in err


def test_ship_preview_lists_each_assumed_decision(change, capsys) -> None:
    """254 R6: after `Findings:`, before `Paths:`, each open default, confirmed with its first
    option or changed, as `--changed` says."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    code, out, err = _preview(root, capsys, "--preview")
    assert code == 0, err
    lines = out.splitlines()
    at = lines.index("Assumed decisions:")
    assert lines[at - 1] == "Findings: none" and lines[at + 3] == "Paths:"
    assert lines[at + 1 : at + 3] == [
        "D1 confirmed: Page the list at 50? — assumed: 50",
        "D6 confirmed: Drop the badge on a shipped card?",
    ]
    code, out, err = _preview(root, capsys, "--preview", "--changed", "D1")
    assert code == 0, err
    assert "D1 changed: Page the list at 50?" in out.splitlines()
    assert "D1 confirmed" not in out
    code, out, err = _preview(root, capsys, "--preview", "--changed", "D4")
    assert (code, out) == (1, "") and "--changed D4: not an open default" in err


def test_preview_refuses_question_only_flags_but_changed(change, capsys) -> None:
    """254 R6: `--changed` words the preview too, so only it rides with `--preview`."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    assert _preview(root, capsys, "--preview", "--changed", "D6")[0] == 0
    code, out, err = _preview(root, capsys, "--preview", "--changed", "D6", "--nits")
    assert (code, out) == (1, "") and "--nits only word ship's question" in err
    code, out, err = _preview(root, capsys, "--changed", "D6")
    assert (code, out) == (1, "") and "--changed only word" in err


def test_a_change_without_a_ledger_ships_as_before(change, capsys) -> None:
    """254 R10: no ledger, no new clause, no new block: the question and preview read as before."""
    root, _ = change
    code, out, _ = _preview(root, capsys, *ASK)
    assert code == 0 and out.strip() == (
        "Commit this, closing #12 when it lands and splitting #15 off as a seed, and "
        ".sdlc/work/001-reopen-drafts/ stamped shipped? (yes / edit the message)"
    )
    code, out, _ = _preview(root, capsys, "--preview")
    assert code == 0 and out.splitlines()[:2] == ["Findings: none", "Paths:"]


def test_preflight_with_no_merge_base_keeps_each_part_none(tmp_path, capsys) -> None:
    """671 R4: on a change whose checkout has no merge base with the base branch, `nits`, `risk`
    and `context` are null, each named in `problems`, and `passes` says "no merge base" for
    `security` and `docs`, as each part's own read said before the diff was read once."""
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "--orphan", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    assert code == 1
    for part in ("nits", "risk", "context"):
        assert out[part] is None, part
        assert f"{part}: no merge base with 'main'" in out["problems"], out["problems"]
    for name in ("security", "docs"):
        assert out["passes"][name] == {"applies": False, "why": "no merge base with 'main'"}


def _docs_config(context: list[str], reviewed: list[str]) -> str:
    return f"[docs]\ncontext = {json.dumps(context)}\nreviewed = {json.dumps(reviewed)}\n"


@pytest.mark.parametrize(
    ("ours", "docs", "reviewed"),
    [
        # The change cuts both lists: the base branch's still stand.
        (([], []), ["GUIDE.md"], ["site/**"]),
        # The change adds to them: the base's first, then its own, each once.
        (
            (["NEW.md", "GUIDE.md"], ["extra/**", "site/**"]),
            ["GUIDE.md", "NEW.md"],
            ["site/**", "extra/**"],
        ),
    ],
)
def test_ship_s_docs_review_keeps_the_base_branch_s_lists(
    tmp_path: Path, ours, docs, reviewed
) -> None:
    """741 (bug 2026-12-30-65): `preflight`'s `context` reads `[docs] context` and `[docs]
    reviewed` from the base branch, adding the checkout's, so a change can't take its own docs out
    of the review."""
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".sdlc" / "config.toml").write_text(
        _docs_config(["GUIDE.md"], ["site/**"]), encoding="utf-8"
    )
    for name in ("GUIDE.md", "NEW.md", "code.py"):
        (root / name).write_text(f"{name}\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    (root / ".sdlc" / "config.toml").write_text(_docs_config(*ours), encoding="utf-8")
    (root / "code.py").write_text("changed\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "work")
    out = sdlc._context_report(root, "main")
    assert [d["path"] for d in out["docs"]] == docs, out
    assert out["reviewed"] == reviewed, out
    # With no base branch to read, the checkout's lists alone.
    alone = sdlc._context_report(root, None, sdlc.changed_paths(root, "main"))
    assert [d["path"] for d in alone["docs"]] == list(dict.fromkeys(ours[0]))
    assert alone["reviewed"] == ours[1]
    assert sdlc._docs_lists_at(root, "gone") is None


def _gits(monkeypatch) -> list[tuple[str, ...]]:
    """Every git process started from now on, as its argv after `git`, each still run."""
    calls: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *args, **kwargs):
        if isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
            calls.append(tuple(str(a) for a in argv[1:]))
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    return calls


@pytest.mark.parametrize(
    ("config", "lists", "gits"),
    [
        # A config the branch holds is read in one show, never a probe first.
        (
            _docs_config(["GUIDE.md"], ["site/**"]),
            {"context": ["GUIDE.md"], "reviewed": ["site/**"]},
            1,
        ),
        # No config on the branch: the defaults, the branch probed once the show fails.
        (None, None, 2),
        # A config that won't parse: the defaults.
        ("[docs\n", None, 1),
    ],
)
def test_the_base_branch_s_docs_lists_are_read_in_one_show(
    tmp_path: Path, monkeypatch, config, lists, gits
) -> None:
    """833: `_docs_lists_at()` reads the base branch's config first, and asks whether the branch
    is there only when that read fails, as `_config_at()` does: a missing branch is None, one
    holding no config or one that won't parse the defaults."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    if config is not None:
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    defaults = {k: list(sdlc.CONFIG_KEYS["docs"][k]) for k in sdlc.DOCS_LISTS}
    calls = _gits(monkeypatch)
    assert sdlc._docs_lists_at(root, "main") == (lists or defaults)
    assert len(calls) == gits, calls
    assert sdlc._docs_lists_at(root, "gone") is None
    assert sdlc._docs_lists_at(root, None) is None
