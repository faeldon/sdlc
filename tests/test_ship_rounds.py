"""Ship's review rounds (251): `findings --shipping` records each review round in the change's ship
marker, `preflight --fixes` scopes the next fresh review to what changed since the last round, and
ship's question winds down to filing the nits once a round raises only Nits, or at the round
limit."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_ship_rounds", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

# What /sdlc:intent writes, so the output checks (428) pass: `intents.written()`.
INTENT = intents.written(
    """\
---
id: 001
slug: reopen-drafts
tier: 1
impact: patch
stage: build
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
---

# 001 — Reopen drafts

## Problem

Written.
"""
)

NOTE = (
    "# Findings\n\n> The note.\n> Security review: skipped, a test\n"
    "> Docs review: skipped, a test\n"
)


def _findings(*found: tuple[int, str, str]) -> str:
    """findings.md holding each `(n, rank, disposition)`, every one well formed."""
    parts = [NOTE]
    for n, rank, disposition in found:
        extra = ""
        if disposition == "fix":
            extra = "Fix: change the line\n"
        elif disposition in sdlc.DISMISSALS:
            extra = "Reason: a test\n"
        parts.append(
            f"\n## F{n}. [{rank}] [correctness] finding {n}\n\nEvidence: src/app.py:1\n"
            f"Class: a test\nDisposition: {disposition}\n{extra}"
        )
    return "".join(parts)


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _make(tmp_path: Path, sensitive: str) -> tuple[Path, Path, Path]:
    """A repo on `main` whose `[review] sensitive` names `sensitive`, and a change in a worktree of
    its own that changes `src/app.py`, its folder committed on its branch."""
    root = tmp_path / sensitive.strip("/") / "repo"
    _write(root / "README.md", "a repo\n")
    _write(root / ".gitignore", ".claude/worktrees/\n")
    _write(root / ".sdlc" / "config.toml", f'[review]\nsensitive = ["{sensitive}"]\n')
    _write(root / "src" / "app.py", "value = 1\n")
    _write(root / "lib" / "util.py", "helper = 1\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    tree = root / ".claude" / "worktrees" / "001-reopen-drafts"
    _git(root, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(tree), "main")
    folder = tree / ".sdlc" / "work" / "001-reopen-drafts"
    _write(folder / "intent.md", INTENT)
    _write(folder / "findings.md", _findings())
    _write(tree / "src" / "app.py", "value = 2\nfirst = 'the change'\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "001-reopen-drafts: the change")
    return root, tree, folder


@pytest.fixture
def deep(tmp_path: Path) -> tuple[Path, Path, Path]:
    return _make(tmp_path, "src/")


@pytest.fixture
def shallow(tmp_path: Path) -> tuple[Path, Path, Path]:
    return _make(tmp_path, "nowhere/")


def _marker(root: Path) -> Path:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    return common / "sdlc-ship.001-reopen-drafts.json"


def _rounds(root: Path) -> list[dict]:
    marker = _marker(root)
    return json.loads(marker.read_text(encoding="utf-8")).get("reviews") if marker.exists() else []


def _run(monkeypatch, capsys, cwd: Path, argv: list[str]) -> tuple[int, str, str]:
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", *argv])
    code = sdlc.main()
    out = capsys.readouterr()
    return code, out.out, out.err


def _review(monkeypatch, capsys, tree: Path) -> None:
    _run(monkeypatch, capsys, tree, ["findings", "001", "--shipping"])


def _fixes(monkeypatch, capsys, tree: Path, *more: str) -> dict:
    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", *more])
    assert code == 0, err
    return json.loads(out)


# R1


def test_findings_shipping_records_a_round_and_a_reread_is_the_same_round(
    deep, monkeypatch, capsys
) -> None:
    root, tree, folder = deep
    _write(folder / "findings.md", _findings((1, "important", "fix")))
    _review(monkeypatch, capsys, tree)
    rounds = _rounds(root)
    assert len(rounds) == 1
    first = rounds[0]
    assert first["round"] == 1 and first["through"] == 1 and first["answered"] == ["F1"]
    assert first["head"] == _git(tree, "rev-parse", "HEAD")
    assert datetime.strptime(first["at"], "%Y-%m-%dT%H:%M:%SZ")
    assert "src/app.py" in first["read"]
    # An edit to findings.md alone is the same round, read again.
    _write(folder / "findings.md", _findings((1, "important", "fix"), (2, "nit", "fix")))
    _review(monkeypatch, capsys, tree)
    rounds = _rounds(root)
    assert len(rounds) == 1, "a reread counted a second round"
    assert rounds[0]["through"] == 2 and rounds[0]["answered"] == ["F1", "F2"]
    # A changed source file is a new round.
    _write(tree / "src" / "app.py", "value = 2\nfirst = 'the change'\nfixed = True\n")
    _review(monkeypatch, capsys, tree)
    rounds = _rounds(root)
    assert [r["round"] for r in rounds] == [1, 2]


# R2


def test_only_a_deep_diff_snapshots_its_paths(deep, shallow, monkeypatch, capsys) -> None:
    root, tree, _ = shallow
    _review(monkeypatch, capsys, tree)
    assert "blobs" not in _rounds(root)[0]
    root, tree, folder = deep
    _review(monkeypatch, capsys, tree)
    blobs = _rounds(root)[0]["blobs"]
    assert "src/app.py" in blobs and ".sdlc/work/001-reopen-drafts/intent.md" in blobs
    assert ".sdlc/work/001-reopen-drafts/findings.md" not in blobs
    assert _git(tree, "cat-file", "blob", blobs["src/app.py"]) == "value = 2\nfirst = 'the change'"


# R3


def test_findings_without_shipping_records_no_round(deep, monkeypatch, capsys) -> None:
    root, tree, _ = deep
    _run(monkeypatch, capsys, tree, ["findings", "001"])
    assert not _marker(root).exists()


def test_other_shipping_steps_keep_the_review_rounds(deep, monkeypatch, capsys) -> None:
    root, tree, _ = deep
    _review(monkeypatch, capsys, tree)
    before = _rounds(root)
    for argv, step in (
        (["preflight", "001"], "gate"),
        (["accept", "001"], "gate"),
        (["base", "001"], "rebase"),
        (["preflight", "001", "--question"], "asking"),
    ):
        _run(monkeypatch, capsys, tree, [*argv, "--shipping"])
        data = json.loads(_marker(root).read_text(encoding="utf-8"))
        assert data["step"] == step and data["reviews"] == before, argv
        assert sdlc.shipping_of(root, "001-reopen-drafts", "build", time.time()) == {
            "step": step, "since": data["since"],
        }  # fmt: skip


# R4


def test_a_stale_review_round_starts_over_at_round_one(deep, monkeypatch, capsys) -> None:
    root, tree, _ = deep
    _review(monkeypatch, capsys, tree)
    data = json.loads(_marker(root).read_text(encoding="utf-8"))
    old = datetime.fromtimestamp(time.time() - sdlc.SHIP_STALE - 60, UTC)
    data["reviews"][0]["at"] = old.strftime("%Y-%m-%dT%H:%M:%SZ")
    _marker(root).write_text(json.dumps(data), encoding="utf-8", newline="\n")
    _write(tree / "src" / "app.py", "value = 3\n")
    assert _fixes(monkeypatch, capsys, tree)["scope"] == "full"
    _review(monkeypatch, capsys, tree)
    assert [r["round"] for r in _rounds(root)] == [1]


# R5


def test_a_fix_inside_read_paths_gets_the_fix_diff_and_the_findings_it_answers(
    deep, monkeypatch, capsys
) -> None:
    root, tree, folder = deep
    _write(folder / "findings.md", _findings((1, "important", "fix"), (2, "nit", "recorded")))
    _review(monkeypatch, capsys, tree)
    _write(tree / "src" / "app.py", "value = 2\nfirst = 'the change'\nfixed = True\n")
    out = _fixes(monkeypatch, capsys, tree)
    assert out["round"] == 2 and out["since"] == 1 and out["scope"] == "fixes", out
    assert out["paths"] == ["src/app.py"] and out["new_paths"] == []
    assert out["answers"] == ["F1"]
    assert "+fixed = True" in out["diff"]
    assert "+value = 2" not in out["diff"] and "-value = 1" not in out["diff"]


# R6


@pytest.mark.parametrize("path", ["lib/new.py", "lib/util.py"], ids=["untracked", "tracked"])
def test_a_fix_touching_an_unread_path_gets_a_full_review(deep, monkeypatch, capsys, path) -> None:
    root, tree, _ = deep
    _review(monkeypatch, capsys, tree)
    _write(tree / "src" / "app.py", "value = 4\n")
    _write(tree / path, "touched = 1\n")
    out = _fixes(monkeypatch, capsys, tree)
    assert out["scope"] == "full" and out["new_paths"] == [path], out
    assert path in out["why"]
    # The full round reads every path, so the next fix there is scoped to the fixes.
    _review(monkeypatch, capsys, tree)
    assert path in _rounds(root)[-1]["read"]
    _write(tree / path, "touched = 2\n")
    out = _fixes(monkeypatch, capsys, tree)
    assert out["scope"] == "fixes" and out["paths"] == [path], out
    # A fixes round reads its own paths.
    _review(monkeypatch, capsys, tree)
    assert _rounds(root)[-1]["read"] == [path]


# R7


def _no_round(root, tree, monkeypatch, capsys) -> None:
    _write(tree / "src" / "app.py", "value = 5\n")


def _moved_head(root, tree, monkeypatch, capsys) -> None:
    _review(monkeypatch, capsys, tree)
    _write(tree / "src" / "app.py", "value = 5\n")
    _git(tree, "commit", "-qam", "more")


def _gone_blob(root, tree, monkeypatch, capsys) -> None:
    _review(monkeypatch, capsys, tree)
    data = json.loads(_marker(root).read_text(encoding="utf-8"))
    data["reviews"][-1]["blobs"]["src/app.py"] = "0" * 40
    _marker(root).write_text(json.dumps(data), encoding="utf-8", newline="\n")
    _write(tree / "src" / "app.py", "value = 5\n")


@pytest.mark.parametrize(
    "case, fixture, why",
    [
        (_no_round, "deep", "no review round"),
        (_no_round, "shallow-reviewed", "wasn't deep"),
        (_moved_head, "deep", "HEAD"),
        (_gone_blob, "deep", "gone"),
    ],
    ids=["no-round", "not-deep", "head-moved", "blob-gone"],
)
def test_the_fix_scope_is_full_without_a_usable_last_round(
    tmp_path, monkeypatch, capsys, case, fixture, why
) -> None:
    root, tree, _ = _make(tmp_path, "nowhere/" if fixture.startswith("shallow") else "src/")
    if fixture == "shallow-reviewed":
        _review(monkeypatch, capsys, tree)
    case(root, tree, monkeypatch, capsys)
    out = _fixes(monkeypatch, capsys, tree)
    assert out["scope"] == "full" and why in out["why"], out


# R8


@pytest.mark.portable
def test_preflight_fixes_writes_nothing(deep, monkeypatch, capsys) -> None:
    root, tree, _ = deep
    _review(monkeypatch, capsys, tree)
    _write(tree / "src" / "app.py", "value = 6\n")

    def count() -> str:
        return next(
            line for line in _git(tree, "count-objects", "-v").splitlines()
            if line.startswith("count:")
        )  # fmt: skip

    status, objects = _git(tree, "status", "--porcelain"), count()
    assert _fixes(monkeypatch, capsys, tree, "--shipping")["scope"] == "fixes"
    assert _git(tree, "status", "--porcelain") == status and count() == objects
    assert json.loads(_marker(root).read_text(encoding="utf-8"))["step"] == "review"


# R9


@pytest.mark.parametrize("other", ["--question", "--preview", "--nits"])
def test_preflight_fixes_is_refused_with_question_or_preview(
    deep, monkeypatch, capsys, other
) -> None:
    _, tree, _ = deep
    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", other])
    assert code == 1 and out == "" and err


# R10–R13


def _f(n: int, rank: str = "nit", disposition: str = "recorded") -> dict:
    return {"id": f"F{n}", "rank": rank, "disposition": disposition}


def _ask(findings: list[dict], rounds: dict | None) -> str:
    question, why = sdlc.ship_question(
        ".sdlc/work/001-reopen-drafts", [], "none", False, True, [], [], ".sdlc/work/inbox.md",
        findings=findings, rounds=rounds,
    )  # fmt: skip
    assert why is None
    return question


def test_a_round_raising_only_nits_recommends_filing_them() -> None:
    findings = [_f(1, "important", "fixed"), _f(2, "nit", "fix"), _f(3, "nit", "fix")]
    question = _ask(findings, {"round": 2, "no_important": True})
    assert question.startswith("Commit this after review round 2, filing F2 and F3 as nits, ")
    assert question.endswith("? (yes / fix F2 and F3 first / edit the message)")
    assert "nits shown recorded in .sdlc/work/inbox.md" in question
    question = _ask([*findings, _f(4, "nit", "recorded")], {"round": 2, "no_important": True})
    assert question.endswith("(yes / fix F2 and F3 first / fix all 3 first / edit the message)")
    question = _ask([_f(2, "nit", "fix")], {"round": 2, "no_important": True})
    assert question.startswith("Commit this after review round 2, filing F2 as a nit, ")


def test_the_round_limit_recommends_filing_the_nits() -> None:
    findings = [_f(1, "nit", "fix"), _f(2, "important", "wrong")]
    below = _ask(findings, {"round": sdlc.SHIP_ROUNDS - 1, "no_important": False})
    assert below.startswith("Fix F1, then commit this")
    at = _ask(findings, {"round": sdlc.SHIP_ROUNDS, "no_important": False})
    assert at.startswith(f"Commit this after review round {sdlc.SHIP_ROUNDS}, filing F1 as a nit")
    assert sdlc.SHIP_ROUNDS == 3


@pytest.mark.parametrize(
    "findings, rounds",
    [
        ([_f(1, "important", "open"), _f(2, "nit", "fix")], {"round": 3, "no_important": True}),
        ([_f(1, "important", "fix"), _f(2, "nit", "fix")], {"round": 3, "no_important": True}),
        ([_f(1, "nit", "fix")], {"round": 1, "no_important": True}),
        ([_f(1, "nit", "fix")], None),
        ([_f(1, "nit", "recorded")], {"round": 3, "no_important": True}),
    ],
    ids=["open", "important-fix", "round-one", "no-rounds", "nothing-to-fix"],
)
def test_question_never_winds_down_past_an_important_or_without_rounds(findings, rounds) -> None:
    assert _ask(findings, rounds) == _ask(findings, None)
    assert "after review round" not in _ask(findings, rounds)


@pytest.mark.parametrize(
    "findings, rounds",
    [
        ([], None),
        ([_f(1, "nit", "recorded"), _f(2, "nit", "minor")], None),
        ([_f(1, "nit", "fix")], None),
        ([_f(1, "important", "open"), _f(2, "nit", "fix"), _f(3, "nit", "minor")], None),
        ([_f(1, "nit", "fix")], {"round": 2, "no_important": True}),
        ([_f(1, "nit", "fix"), _f(2, "nit", "minor")], {"round": 3, "no_important": False}),
    ],
    ids=["commit", "fix-all", "fix-then-commit", "review-again", "wound-down", "wound-down-all"],
)
def test_every_question_head_offers_two_to_four_options_yes_first(findings, rounds) -> None:
    _, options, _ = sdlc._question_head(findings, rounds)
    assert 2 <= len(options) <= 4 and options[0] == "yes", options
    assert all(o.endswith(" first") for o in options if o.startswith("fix ")), options


# R14


def test_the_question_command_reads_the_review_rounds_from_the_marker(
    deep, monkeypatch, capsys
) -> None:
    root, tree, folder = deep
    _write(folder / "findings.md", _findings((1, "important", "fix")))
    _review(monkeypatch, capsys, tree)
    _write(folder / "findings.md", _findings((1, "important", "fixed"), (2, "nit", "fix")))
    _write(tree / "src" / "app.py", "value = 2\nfirst = 'the change'\nfixed = True\n")
    _review(monkeypatch, capsys, tree)
    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--question", "--nits"])
    assert code == 0, err
    assert out.startswith("Commit this after review round 2, filing F2 as a nit, "), out
    _marker(root).unlink()
    code, out, _ = _run(monkeypatch, capsys, tree, ["preflight", "001", "--question", "--nits"])
    assert out.startswith("Fix F2, then commit this"), out


# R16


def test_a_fixes_round_note_counts_as_the_fresh_review_ran(deep, monkeypatch, capsys) -> None:
    line = "> Fresh review: ran, on the fixes since round 2\n"
    assert sdlc.findings_fresh(f"# Findings\n\n{line}") == {
        "ran": True, "said": "on the fixes since round 2",
    }  # fmt: skip
    root, tree, folder = deep
    _write(folder / "findings.md", NOTE + line)
    code, _, err = _run(monkeypatch, capsys, tree, ["ship", "001"])
    assert code == 0, err
    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
