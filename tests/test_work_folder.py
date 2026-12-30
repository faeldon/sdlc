"""The change folder is `.sdlc/work/`, whatever an old repo still holds: `work_rel()` is the
constant `WORK`, and the old `work/` (`HISTORY_WORK`) is read only from history, for good, by
`CHANGE_FOLDERS`, `next_entry_ids()` and `checkout_of()`. No string the core modules run (`CORE`:
`sdlc.py` and the modules split out of it) names a literal `work/`.

Read against `scripts/sdlc.py`, `scripts/metrics.py` and `plugins/factory/scripts/factory.py`
by 339."""

from __future__ import annotations

import ast
import importlib.util
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_work_folder", ROOT / "scripts" / "sdlc.py")
metrics = _load("metrics_work_folder", ROOT / "scripts" / "metrics.py")
factory = _load("factory_work_folder", ROOT / "plugins" / "factory" / "scripts" / "factory.py")


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _write(root: Path, rel: str, text: str = "x\n") -> None:
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


# R1. One resolver.


def test_a_new_repo_keeps_its_changes_under_sdlc(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    assert sdlc.work_rel(root) == ".sdlc/work"
    assert sdlc.work_dir(root) == root / ".sdlc" / "work"


def test_the_old_folder_is_never_the_change_folder(tmp_path: Path) -> None:
    """An old `work/` on disk is not where changes live: a repo that hasn't moved it moves it by
    hand. `work_rel()` reads nothing of the repo, so a folder in history or in a worktree reaches
    no more code than this one does."""
    root = _repo(tmp_path)
    _write(root, "work/001-reopen-drafts/intent.md")
    assert sdlc.work_rel(root) == ".sdlc/work"
    assert sdlc.work_dir(root) == root / ".sdlc" / "work"


@pytest.mark.parametrize("command", [["move-work"], ["answers", "process"]])
def test_the_shims_commands_are_gone(command: list[str], monkeypatch) -> None:
    monkeypatch.setattr("sys.argv", ["sdlc.py", *command])
    with pytest.raises(SystemExit) as raised:
        sdlc.main()
    assert raised.value.code != 0


CORE = [
    ROOT / "scripts" / "sdlc.py",
    ROOT / "scripts" / "retro.py",
    ROOT / "scripts" / "closing.py",
    ROOT / "scripts" / "updates.py",
    ROOT / "scripts" / "land_change.py",
    ROOT / "scripts" / "land_release.py",
    ROOT / "scripts" / "land_record.py",
    ROOT / "scripts" / "ci_reading.py",
    ROOT / "scripts" / "pr_reading.py",
    ROOT / "scripts" / "upstream.py",
    ROOT / "scripts" / "pull_review.py",
    ROOT / "scripts" / "register_file.py",
]


@pytest.mark.parametrize("script", CORE, ids=lambda p: p.name)
def test_no_literal_work_path_in_the_script(script: Path) -> None:
    """Every path to the change folder comes from `work_rel()`: a literal `work/` in a string the
    code runs is one a moved repo would read in the wrong place. Docstrings describe, and aren't
    read."""
    found = _work_paths(script.read_text(encoding="utf-8"))
    assert found == [], "\n".join(found)


def test_the_work_path_guard_reaches_retro_py() -> None:
    retro = CORE[1].read_text(encoding="utf-8")
    assert _work_paths(retro + '\nPATH = "work/x"\n')


def test_the_work_path_guard_reaches_closing_py() -> None:
    """153 R8: the guard reads `closing.py`, where close builds its paths now."""
    closing = CORE[2].read_text(encoding="utf-8")
    assert CORE[2].name == "closing.py"
    assert _work_paths(closing + '\nPATH = "work/x"\n')


def _work_paths(source: str) -> list[str]:
    tree = ast.parse(source)
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docstrings.add(id(first.value))
    # Kept for good: what reads history, which never migrates. Uninstall's search for the plugin's
    # mentions in a host's docs, and the pointer older intent headings carry.
    kept = {sdlc.MENTIONS_RE.pattern, " → work/"}
    return [
        f"line {node.lineno}: {node.value!r}"
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
        and node.value not in kept
        and re.search(r"(?<![\w./])work/", node.value)
    ]


# R2. A change's checkout is read from its folder's path.


@pytest.mark.parametrize("rel", [".sdlc/work", "work"])
def test_checkout_of_reads_the_checkout_from_either_folder(tmp_path: Path, rel: str) -> None:
    assert sdlc.checkout_of(tmp_path / rel / "001-reopen-drafts") == tmp_path


# R3. Metrics and the factory follow it.


@pytest.mark.parametrize("rel", [".sdlc/work", "work"])
def test_metrics_reads_a_change_s_own_files_under_either_folder(rel: str) -> None:
    assert metrics.artifact(f"{rel}/001-reopen-drafts/intent.md", "001-reopen-drafts") == "intent"
    absolute = f"/repo/{rel}/001-reopen-drafts/spec.md"
    assert metrics.artifact(absolute, "001-reopen-drafts") == "spec"


def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path) -> None:
    """The factory's copy of `work_rel()`, kept since it never imports `sdlc.py`, says the same
    folder. Both are constants, so no layout on disk changes either."""
    assert factory.work_rel(tmp_path) == sdlc.work_rel(tmp_path) == ".sdlc/work"


# R7. Register ids never repeat across the move.


def test_an_id_deleted_before_the_move_is_never_handed_out_after_it(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _write(root, "work/inbox.md", "# Inbox\n\n## [2026-10-26-4] [idea] Keep drafts\n\nx\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "File 2026-10-26-4")
    _write(root, "work/inbox.md", "# Inbox\n")
    _git(root, "commit", "-q", "-am", "Retire 2026-10-26-4")
    (root / ".sdlc").mkdir()
    _git(root, "mv", "work", ".sdlc/work")
    _git(root, "commit", "-q", "-m", "Move work to .sdlc/work")
    assert sdlc.work_rel(root) == ".sdlc/work"
    assert sdlc.next_entry_ids(root, "2026-10-26") == ["2026-10-26-5"]


# R8. Texts name where the folder is.

TEXTS = sorted(
    {
        *ROOT.glob("skills/*/*.md"),
        *ROOT.glob("plugins/factory/skills/*/*.md"),
        *ROOT.glob("plugins/factory/agents/*.md"),
        *ROOT.glob("defaults/*.md"),
        *ROOT.glob("templates/*.md"),
        ROOT / "README.md",
    }
)
# A line about the move names the old folder on purpose.
MOVE = re.compile(r"old `?work/|`work/` to `\.sdlc/work/`|Move work|before 1\.4\.0")


@pytest.mark.parametrize("path", TEXTS, ids=lambda p: str(p.relative_to(ROOT)))
def test_no_text_names_the_old_folder(path: Path) -> None:
    bare = [
        f"{n}: {line.strip()}"
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if re.search(r"(?<![\w./-])work/", line) and not MOVE.search(line)
    ]
    assert bare == [], "\n".join(bare)


# R10. The base branch is resolved once.


def test_the_base_branch_is_resolved_once_per_checkout(tmp_path: Path, monkeypatch) -> None:
    root = _repo(tmp_path)
    calls = []
    real = sdlc._git

    def counting(where, *args):
        if args[:2] == ("rev-parse", "--verify"):
            calls.append(args)
        return real(where, *args)

    monkeypatch.setattr(sdlc, "_git", counting)
    for _ in range(5):
        assert sdlc.load_config(root)[0]["git"]["base"] == "main"
    assert len(calls) == 1
