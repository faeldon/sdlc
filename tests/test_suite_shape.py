"""The suite's own shape: what a test review kept raising as a nit, held by the gate instead
(201). A test that asks for a pytest fixture it never uses reads as though it writes a file,
prints or patches something, and a reviewer has to look to find it doesn't (nit 2026-11-20-34)."""

from __future__ import annotations

import ast
import os
import subprocess
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parent
# pytest's own fixtures, which a test asks for only to use: never for a side effect. Kept by hand,
# since a list taken from pytest would sweep in those asked for their effect (`recwarn`, `request`).
BUILT_IN = {"tmp_path", "tmp_path_factory", "capsys", "capfd", "caplog", "monkeypatch"}


def unused_fixtures(source: str) -> list[str]:
    """Each test function in `source` (a `test_` def, at any depth) with a `BUILT_IN` parameter
    its body, nested functions included, never names: `<name>: <fixture>`."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        if not node.name.startswith("test_"):
            continue
        named = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
        found += [
            f"{node.name}: {a.arg}"
            for a in (*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs)
            if a.arg in BUILT_IN and a.arg not in named
        ]
    return found


@pytest.mark.portable
def test_the_check_finds_a_fixture_never_used() -> None:
    source = (
        "def test_one(tmp_path, capsys):\n    print(tmp_path)\n\n"
        "def test_two(monkeypatch):\n    def inner():\n        monkeypatch.setenv('A', '1')\n"
        "    inner()\n\n"
        "def helper(tmp_path):\n    pass\n\n"
        "def test_three(*, capsys):\n    pass\n"
    )
    assert unused_fixtures(source) == ["test_one: capsys", "test_three: capsys"]


@pytest.mark.portable
def test_no_test_takes_a_fixture_it_never_uses() -> None:
    found = [
        f"{path.name}: {each}"
        for path in sorted(TESTS.glob("test_*.py"))
        for each in unused_fixtures(path.read_text(encoding="utf-8"))
    ]
    assert found == [], "drop the argument:\n" + "\n".join(found)


def _commit_in_scratch(root: Path) -> subprocess.CompletedProcess[str]:
    """`git init` and one commit in `root`, with whatever config the environment gives git."""
    root.mkdir()
    for args in (["init", "-q"], ["commit", "-q", "--allow-empty", "-m", "init"]):
        done = subprocess.run(
            ["git", *args], cwd=root, capture_output=True, encoding="utf-8", errors="replace"
        )
        if done.returncode:
            return done
    return done


@pytest.mark.portable
def test_no_test_reads_the_persons_global_or_system_git_config(tmp_path: Path, monkeypatch) -> None:
    """A person's `commit.gpgsign` (here with a `gpg.program` that doesn't exist, in a stand-in
    home, never the real one) can't fail a test's commit (353): `conftest.py` points
    `GIT_CONFIG_GLOBAL` at an empty file and sets `GIT_CONFIG_NOSYSTEM` for every test, and each
    child a test starts inherits both. The same config does bite once they are taken away, so the
    stand-in is a real one."""
    hostile = "[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n"
    home = tmp_path / "home"
    (home / ".config" / "git").mkdir(parents=True)
    (home / ".gitconfig").write_text(hostile, encoding="utf-8", newline="\n")
    (home / ".config" / "git" / "config").write_text(hostile, encoding="utf-8", newline="\n")
    system = tmp_path / "system-gitconfig"
    system.write_text(hostile, encoding="utf-8", newline="\n")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    monkeypatch.setenv("GIT_CONFIG_SYSTEM", str(system))

    done = _commit_in_scratch(tmp_path / "isolated")
    assert done.returncode == 0, done.stderr

    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    signed = _commit_in_scratch(tmp_path / "global")
    assert signed.returncode != 0, "the stand-in global config never asked to sign"
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    signed = _commit_in_scratch(tmp_path / "system")
    assert signed.returncode != 0, "the stand-in system config never asked to sign"


def _git_out(root: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, encoding="utf-8")
    assert done.returncode == 0, done.stderr
    return done.stdout


@pytest.mark.portable
def test_a_global_ignore_never_reaches_a_test(tmp_path: Path, monkeypatch) -> None:
    """413: git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and
    `attributes`), which it reads whatever `GIT_CONFIG_GLOBAL` names, never reach a test:
    `conftest.py`'s config points `core.excludesFile` and `core.attributesFile` at empty files.
    The stand-ins do bite once that config is taken away."""
    home = tmp_path / "home"
    (home / ".config" / "git").mkdir(parents=True)
    (home / ".config" / "git" / "ignore").write_text("*.hidden\n", encoding="utf-8", newline="\n")
    (home / ".config" / "git" / "attributes").write_text(
        "*.txt marked\n", encoding="utf-8", newline="\n"
    )
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    root = tmp_path / "repo"
    root.mkdir()
    _git_out(root, "init", "-q")
    (root / "x.hidden").write_text("x\n", encoding="utf-8", newline="\n")
    (root / "y.txt").write_text("y\n", encoding="utf-8", newline="\n")

    assert "x.hidden" in _git_out(root, "status", "--porcelain")
    assert "unspecified" in _git_out(root, "check-attr", "marked", "y.txt")

    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    assert "x.hidden" not in _git_out(root, "status", "--porcelain"), "the stand-in never bit"
    assert "set" in _git_out(root, "check-attr", "marked", "y.txt"), "the stand-in never bit"


@pytest.mark.portable
def test_a_tests_own_undo_keeps_git_from_the_persons_config(monkeypatch) -> None:
    """A test that calls `monkeypatch.undo()` part way (to run on with its stand-ins gone) still
    keeps git from the person's global and system config, and keeps the author the suite gives
    (353): both sit beneath the test's own patches, where its `undo()` can't take them away."""
    monkeypatch.setenv("SDLC_ANY", "1")
    monkeypatch.undo()
    assert os.environ.get("GIT_CONFIG_GLOBAL")
    assert os.environ.get("GIT_CONFIG_NOSYSTEM") == "1"
    assert os.environ.get("GIT_AUTHOR_NAME") and os.environ.get("GIT_COMMITTER_EMAIL")


@pytest.mark.portable
def test_a_tests_own_undo_keeps_the_memory_reading_off(monkeypatch) -> None:
    """458: a test that calls `monkeypatch.undo()` part way still never reads this machine's
    memory, so a gate it runs after can't wait in `machine_slots()` on a machine short of memory:
    the suite's switch, `SDLC_NO_MEMORY_READING=1`, sits beneath the test's own patches, and each
    script's `memory_pressure()` reads it in-process."""
    from factory_helpers import factory, sdlc

    monkeypatch.setenv("SDLC_ANY", "1")
    monkeypatch.undo()
    assert os.environ.get("SDLC_NO_MEMORY_READING") == "1"
    assert factory.machine_pool.memory_pressure() is None and sdlc.memory_pressure() is None
