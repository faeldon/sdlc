"""Ship's marker (245 R3–R5): each script step `/sdlc:ship` runs writes the change's marker in the
git common dir when it passes `--shipping`, and only then, so the board can tell a ship under way
from a change waiting on the person. The marker dirties no checkout and changes no output, and
`ship` removes it once it stamps the folder."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_ship_marker", ROOT / "scripts" / "sdlc.py")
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

CHECKS = "# Checks\n\n> The note.\n\n## The list reopens a draft\n\n```sh\ntrue\n```\n"
FINDINGS = "# Findings\n\n> The note.\n"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


@pytest.fixture
def change(tmp_path: Path) -> tuple[Path, Path]:
    """A repo on `main` and a change in a worktree of its own, its folder committed on its branch
    with an acceptance check and a findings file."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    tree = root / ".claude" / "worktrees" / "001-reopen-drafts"
    _git(root, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(tree), "main")
    folder = tree / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir(parents=True)
    for name, text in (("intent.md", INTENT), ("checks.md", CHECKS), ("findings.md", FINDINGS)):
        (folder / name).write_text(text, encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "001-reopen-drafts: the change")
    return root, tree


def _marker(root: Path) -> Path:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    return common / "sdlc-ship.001-reopen-drafts.json"


def _run(monkeypatch, capsys, cwd: Path, argv: list[str]) -> tuple[int, str]:
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", *argv])
    code = sdlc.main()
    return code, capsys.readouterr().out


# Each command and mode ship runs, and the step its marker says.
STEPS = [
    (["base", "001"], "rebase"),
    (["resolve", "001"], "rebase"),
    (["resolve", "001", "--continue"], "rebase"),
    (["resolve", "001", "--abort"], "rebase"),
    (["preflight", "001"], "gate"),
    (["accept", "001"], "gate"),
    (["findings", "001"], "review"),
    (["preflight", "001", "--question"], "asking"),
    (["preflight", "001", "--preview"], "asking"),
    (["preflight", "001", "--fixes"], "review"),
]


@pytest.mark.parametrize(
    "argv, step", STEPS, ids=lambda v: " ".join(v) if isinstance(v, list) else v
)
def test_ship_steps_write_their_marker_only_when_shipping(
    change, monkeypatch, capsys, argv, step
) -> None:
    """245 R3: without `--shipping` no step writes a marker, so the factory's calls to the same
    commands write none; with it, the marker names the change, the step and when."""
    root, tree = change
    marker = _marker(root)
    _run(monkeypatch, capsys, tree, argv)
    assert not marker.exists(), "written without --shipping"
    _run(monkeypatch, capsys, tree, [*argv, "--shipping"])
    data = json.loads(marker.read_text(encoding="utf-8"))
    # `findings --shipping` also records the review round (251 R1).
    rounds = {"reviews"} if argv[0] == "findings" else set()
    assert set(data) == {"change", "step", "since"} | rounds
    assert (data["change"], data["step"]) == ("001-reopen-drafts", step)
    assert sdlc.shipping_of(root, "001-reopen-drafts", "build", sdlc.time.time()) == {
        "step": step, "since": data["since"],
    }  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    "argv, step", STEPS, ids=lambda v: " ".join(v) if isinstance(v, list) else v
)
def test_the_ship_marker_dirties_nothing_and_changes_no_output(
    change, monkeypatch, capsys, argv, step
) -> None:
    """245 R4: the marker is state in the git common dir: no checkout gains a change, and each
    command prints and exits the same with `--shipping` as without."""
    root, tree = change
    plain = _run(monkeypatch, capsys, tree, argv)
    marked = _run(monkeypatch, capsys, tree, [*argv, "--shipping"])
    assert _marker(root).is_file()
    for checkout in (root, tree):
        assert _git(checkout, "status", "--porcelain") == "", checkout.name

    def same(out: tuple[int, str]) -> tuple:
        # An acceptance check's own time is the one figure two runs needn't share.
        try:
            data = json.loads(out[1])
        except ValueError:
            return out
        for check in data.get("checks") or []:
            if isinstance(check, dict):
                check.pop("seconds", None)
        return out[0], data

    assert same(marked) == same(plain)


def test_ship_removes_the_ship_marker(change, monkeypatch, capsys) -> None:
    """245 R5: once `ship` stamps the folder shipped, the marker is gone."""
    root, tree = change
    _run(monkeypatch, capsys, tree, ["preflight", "001", "--question", "--shipping"])
    assert _marker(root).is_file()
    code, _ = _run(monkeypatch, capsys, tree, ["ship", "001"])
    assert code == 0
    assert "stage: shipped" in (
        tree / ".sdlc" / "work" / "001-reopen-drafts" / "intent.md"
    ).read_text(encoding="utf-8")
    assert not _marker(root).exists()
