"""335: a host's ignore rule that matches part of a change's folder (`runs/`, `build/`, a record
file) is named, by its file, line and pattern, before a change opens and whenever the setup is
reported, and ship refuses to stage a folder git would commit with a part missing."""

from __future__ import annotations

import importlib.util
import json
import subprocess
from datetime import date
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_folder_ignores", ROOT / "scripts" / "sdlc.py")
# The fix's sentence, which every report of a hit carries and a clean repo never sees.
FIX = "`git add` skips an ignored file"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, rules: str = "") -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / ".gitignore").write_text(f".claude/worktrees/\n{rules}", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _ignore(root: Path, rules: str) -> None:
    """`rules` on the first lines of the checkout's `.gitignore`, the worktrees' line after."""
    path = root / ".gitignore"
    path.write_text(rules + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")


def _opened(root: Path, slug: str = "thing") -> tuple[Path, Path]:
    """A change opened in its worktree with its impact set, as ship's WAIT leaves it."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").iterdir())
    folder = tree / ".sdlc" / "work" / tree.name
    intent = folder / "intent.md"
    intent.write_text(
        intents.written(intent.read_text(encoding="utf-8")).replace(
            "impact:\n", "impact: none\n", 1
        )
    )
    return tree, folder


# R1, R14.


@pytest.mark.portable
def test_folder_ignores_names_the_rule(tmp_path: Path) -> None:
    root = _repo(tmp_path, "runs/\n")
    hits = sdlc.folder_ignores(root)
    probe = f"{sdlc.work_rel(root)}/000-probe/runs/builder.sessions"
    assert {"path": probe, "source": ".gitignore", "line": "2", "pattern": "runs/"} in hits, hits
    assert {h["pattern"] for h in hits} == {"runs/"}
    clean = _repo(tmp_path / "clean")
    assert sdlc.folder_ignores(clean) == []
    errors: list[str] = []
    assert sdlc.folder_ignores(tmp_path / "nowhere", errors=errors) is None
    assert errors and errors[0], "git's words, for ship's refusal (R11)"


# R2.


def test_folder_ignores_skips_negated_and_tracked(tmp_path: Path) -> None:
    root = _repo(tmp_path, "*.md\n!intent.md\n")
    hits = sdlc.folder_ignores(root)
    paths = {Path(h["path"]).name for h in hits}
    assert "intent.md" not in paths and "spec.md" in paths, hits
    assert not any(h["pattern"].startswith("!") for h in hits)
    folder = root / ".sdlc" / "work" / "001-thing"
    folder.mkdir(parents=True)
    (folder / "spec.md").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-f", ".sdlc/work/001-thing/spec.md")
    shown = {h["path"] for h in sdlc.folder_ignores(root, folder)}
    assert ".sdlc/work/001-thing/spec.md" not in shown, "tracked: staged whatever the rules"
    assert ".sdlc/work/001-thing/plan.md" in shown


# R3.


@pytest.mark.portable
def test_probe_paths_cover_every_part_of_a_folder() -> None:
    probes = sdlc.PROBE_PATHS
    for part in ("runs", "build", "reviews"):
        assert any(p.split("/")[0] == part and "/" in p for p in probes), part
    assert set(sdlc.TIER_ARTIFACTS[2]) <= set(probes)
    core = {"notes.md", sdlc.FINDINGS, sdlc.ENTRIES, sdlc.CHECKS}
    assert core | set(sdlc.run_records.RECORD_PROBES) <= set(probes)
    assert all("\\" not in p for p in probes)


# R4.


def test_new_refuses_while_part_of_the_folder_is_ignored(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _ignore(root, "runs/\n")
    last = root / ".sdlc" / "last-id"
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 1
    err = capsys.readouterr().err
    assert ".gitignore:1" in err and "`runs/`" in err and "runs/builder.sessions" in err, err
    assert err.count(".gitignore:1") == 1, "each rule named once"
    assert "001-thing" not in _git(root, "branch", "--list")
    assert not last.exists() and not (root / ".claude" / "worktrees").exists()


def test_an_ignored_folder_is_named_alone(tmp_path: Path, capsys) -> None:
    """R4: a repo ignoring `.sdlc/work/` itself gets today's message, not this one beside it."""
    root = _repo(tmp_path, ".sdlc/work/\n")
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 1
    err = capsys.readouterr().err
    assert "is gitignored: remove the line" in err and FIX not in err


# R5.


def _config(root: Path, capsys) -> dict:
    capsys.readouterr()
    assert sdlc.cmd_config(root) == 0
    return json.loads(capsys.readouterr().out)


def test_config_lists_ignored_parts_of_the_folder(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, "runs/\n")
    out = _config(root, capsys)
    assert out["work"]["ignored"] is False
    assert out["work"]["ignores"] and out["work"]["ignores"][0]["pattern"] == "runs/"
    assert any(".gitignore:2" in w and FIX in w for w in out["warnings"]), out["warnings"]
    clean = _config(_repo(tmp_path / "clean"), capsys)
    assert clean["work"]["ignores"] == [] and not any(FIX in w for w in clean["warnings"])


# R6.


def test_check_flags_an_ignored_part_of_the_folder(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    assert sdlc.analyze(root)["problems"] == []
    _ignore(root, "runs/\n")
    problems = sdlc.analyze(root)["problems"]
    assert [p["kind"] for p in problems] == ["ignored"], problems
    assert "`runs/`" in problems[0]["detail"]


# R7.


def test_an_ignored_part_of_the_folder_is_not_ready(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, "build/\n")
    capsys.readouterr()
    assert sdlc.cmd_readiness(root) == 0
    out = json.loads(capsys.readouterr().out)
    work = next(i for i in out["items"] if i["name"] == "work")
    assert out["ready"] is False and work["status"] == "missing" and work["required"]
    assert "`build/`" in work["detail"]


# R8.


def test_next_up_sends_an_ignored_part_to_setup(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Ideas\n\n> Seeds.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe idea.\n",
        encoding="utf-8",
    )
    cfg = sdlc.load_config(root)[0]
    shown = sdlc.next_up(root, cfg, [], date(2026, 10, 2))["items"]
    assert shown and sdlc.SETUP_COMMAND not in {i["command"] for i in shown}, shown
    _ignore(root, "*.jsonl\n")
    items = sdlc.next_up(root, cfg, [], date(2026, 10, 2))["items"]
    assert {i["command"] for i in items} == {sdlc.SETUP_COMMAND}, items


# R9.


def test_ship_refuses_a_folder_with_an_ignored_file(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    tree, folder = _opened(root)
    _ignore(tree, "runs/\n")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s1\n", encoding="utf-8")
    capsys.readouterr()
    assert sdlc.cmd_ship(tree, "001") == 1
    err = capsys.readouterr().err
    rel = f".sdlc/work/{folder.name}/runs/builder.sessions"
    assert rel in err and ".gitignore:1 `runs/`" in err and "Not stamping." in err, err
    assert "stage: plan" in (folder / "intent.md").read_text(encoding="utf-8")
    assert _git(tree, "diff", "--cached", "--name-only") == ""


def test_ship_refuses_a_rule_on_a_record_not_yet_written(tmp_path: Path, capsys) -> None:
    """R9: a rule matching only a record the landing amends in later is caught by the probes."""
    root = _repo(tmp_path)
    tree, folder = _opened(root)
    _ignore(tree, "costs.jsonl\n")
    assert sdlc.cmd_ship(tree, "001") == 1
    assert "costs.jsonl" in capsys.readouterr().err
    assert _git(tree, "diff", "--cached", "--name-only") == ""


def test_ship_refuses_an_ignored_plugin_file_no_probe_names(tmp_path: Path, capsys) -> None:
    """R9: the files in the folder are asked about too, so a later round's record, which no
    probe names, is caught."""
    root = _repo(tmp_path)
    tree, folder = _opened(root)
    _ignore(tree, "round-2.md\n")
    (folder / "build").mkdir(exist_ok=True)
    (folder / "build" / "round-2.md").write_text("Built.\n", encoding="utf-8")
    assert sdlc.cmd_ship(tree, "001") == 1
    err = capsys.readouterr().err
    rel = f".sdlc/work/{folder.name}/build/round-2.md"
    assert rel in err and ".gitignore:1 `round-2.md`" in err and "Not stamping." in err, err
    assert _git(tree, "diff", "--cached", "--name-only") == ""


# R10.


def test_ship_ignores_a_hidden_ignored_file(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    tree, folder = _opened(root)
    _ignore(tree, ".DS_Store\n*.swp\nThumbs.db\n")
    (folder / "runs").mkdir(exist_ok=True)
    for rel in (".DS_Store", "runs/.DS_Store", ".intent.md.swp", "Thumbs.db"):
        (folder / rel).write_text("x\n", encoding="utf-8")
    assert sdlc.cmd_ship(tree, "001") == 0, capsys.readouterr().err
    staged = _git(tree, "diff", "--cached", "--name-only").splitlines()
    assert f".sdlc/work/{folder.name}/intent.md" in staged
    assert not any("DS_Store" in p or p.endswith((".swp", "Thumbs.db")) for p in staged)


# R11.


def test_ship_refuses_when_git_cant_read_ignores(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    tree, folder = _opened(root)

    def unread(home, folder=None, errors=None):
        if errors is not None:
            errors.append("fatal: bad excludes file")
        return None

    monkeypatch.setattr(sdlc, "folder_ignores", unread)
    assert sdlc.cmd_ship(tree, "001") == 1
    err = capsys.readouterr().err
    assert "fatal: bad excludes file" in err and "Not stamping." in err, err
    assert "stage: plan" in (folder / "intent.md").read_text(encoding="utf-8")
    # The reports say nothing on None, the whole folder's answer included.
    monkeypatch.setattr(sdlc, "ignore_reading", lambda home, errors=None: (None, None))
    assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "ignored"]


# R13.


def test_a_clean_repo_sees_nothing_new(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    assert sdlc.analyze(root)["problems"] == []
    assert _config(root, capsys)["work"]["ignores"] == []
    tree, _ = _opened(root)
    assert sdlc.cmd_ship(tree, "001") == 0
    said = capsys.readouterr()
    assert FIX not in said.out + said.err and "check-ignore" not in said.out + said.err
    assert not [p for p in sdlc.analyze(tree)["problems"] if p["kind"] == "ignored"]
