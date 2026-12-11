"""This repo's round check (321): `.sdlc/round-tests.py`, which picks the test files a build round's
diff can affect, `round-check.sh`, which runs them, and the config that names both.

The selector's rules are each tried on a scratch repo holding a small script and its tests; the
script is run with a fake `uv` and `claude` on `PATH`, which log their argv.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import stat
import subprocess
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SELECTOR = ROOT / ".sdlc" / "round-tests.py"
ROUND_CHECK = ROOT / "round-check.sh"
_spec = importlib.util.spec_from_file_location("sdlc_round_tests_test", SELECTOR)
rounds = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rounds)

APP = """\
import os

LIMIT = 3


# The helper's own comment.
def helper():
    return LIMIT


def caller():
    return helper()


def other():
    return os.sep
"""

TESTS = {
    "tests/test_helper.py": "def test_it():\n    assert helper\n",
    "tests/test_caller.py": "def test_it():\n    assert caller\n",
    "tests/test_other.py": "def test_it():\n    assert other\n",
    "tests/test_by_file.py": 'SCRIPT = "scripts/app.py"\n',
    "tests/test_whole.py": (
        "import subprocess\n\n\ndef test_it():\n"
        '    subprocess.run(["uv", "run", "--script", "x.py"])\n'
    ),
    "tests/test_guide.py": 'DOC = "guide.md"\n',
    "tests/test_skills.py": "def test_it():\n    pass\n",
}


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return done.stdout.strip()


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A repo whose base holds `scripts/app.py`, its tests and a doc, on a change branch."""
    root = tmp_path / "repo"
    root.mkdir()
    for rel, text in {"scripts/app.py": APP, "docs/guide.md": "# Guide\n", **TESTS}.items():
        _write(root, rel, text)
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "change")
    return root


def _picked(root: Path, *changed: str) -> list[str]:
    fork = _git(root, "merge-base", "main", "HEAD")
    return rounds.select(root, list(changed), fork)


def _edit(root: Path, old: str, new: str) -> None:
    path = root / "scripts" / "app.py"
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


@pytest.mark.parametrize(
    "path",
    ["pyproject.toml", "uv.lock", "check.sh", "round-check.sh", ".sdlc/round-tests.py",
     "tests/conftest.py", "tests/factory_helpers.py", "tests/fixtures/a.txt", "hooks/run.py"],
)  # fmt: skip
def test_an_unmapped_path_runs_everything(repo, path) -> None:
    """R11a: a path no rule maps selects the whole suite."""
    _write(repo, path, "changed\n")
    assert _picked(repo, path) == ["tests/"]


def test_a_missing_input_runs_everything(repo, capsys, monkeypatch) -> None:
    """R11 step 1: either input unset (or a fork git doesn't know) prints `tests/`."""
    monkeypatch.chdir(repo)
    monkeypatch.delenv("SDLC_CHANGED", raising=False)
    monkeypatch.setenv("SDLC_FORK", _git(repo, "rev-parse", "HEAD"))
    assert rounds.main() == 0 and capsys.readouterr().out == "tests/\n"
    monkeypatch.setenv("SDLC_CHANGED", "docs/guide.md")
    monkeypatch.delenv("SDLC_FORK")
    assert rounds.main() == 0 and capsys.readouterr().out == "tests/\n"
    monkeypatch.setenv("SDLC_FORK", "0" * 40)
    assert rounds.main() == 0 and capsys.readouterr().out == "tests/\n"


def test_a_changed_function_selects_its_tests_and_its_callers_tests(repo) -> None:
    """R11b: a changed definition selects the tests naming it, and those naming a definition
    that calls it, to a fixed point; a comment above it is its own; never an unrelated test."""
    _edit(repo, "# The helper's own comment.", "# The helper, said again.")
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    picked = _picked(repo, "scripts/app.py")
    assert {"tests/test_helper.py", "tests/test_caller.py"} <= set(picked)
    assert "tests/test_other.py" not in picked and "tests/test_by_file.py" not in picked
    _git(repo, "checkout", "-q", "--", "scripts/app.py")
    _edit(repo, "LIMIT = 3", "LIMIT = 4")
    picked = _picked(repo, "scripts/app.py")
    assert {"tests/test_helper.py", "tests/test_caller.py"} <= set(picked), "a constant's readers"
    assert "tests/test_other.py" not in picked


def _commit(repo: Path, files: dict[str, str]) -> None:
    for rel, text in files.items():
        _write(repo, rel, text)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "more")


def test_a_caller_through_a_chain_is_found_within_caller_depth(repo) -> None:
    """R11b, bounded by 336's R2: a caller reaching the changed function through a binding
    (`pkg.app.helper`) is a caller, and a caller of that caller defined above it is found within
    `CALLER_DEPTH`."""
    outer = (
        "import pkg\n\n\ndef outermost():\n    return middle()\n\n\n"
        "def middle():\n    return pkg.app.helper()\n"
    )
    test = "def test_it():\n    assert outermost\n"
    _commit(repo, {"scripts/outer.py": outer, "tests/test_outermost.py": test})
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_outermost.py" in _picked(repo, "scripts/app.py")


def _readers(prefix: str, of: str, count: int) -> str:
    """`count` definitions, `<prefix>_0` onwards, each reading `of`."""
    return "".join(f"\n\ndef {prefix}_{i}():\n    return {of}()\n" for i in range(count))


def test_a_caller_past_caller_depth_is_not_followed(repo) -> None:
    """R1: readers are followed `CALLER_DEPTH` hops from the changed definition, no further."""
    hops = "".join(
        f"\n\ndef hop{i}():\n    return {'helper' if i == 1 else f'hop{i - 1}'}()\n"
        for i in range(1, rounds.CALLER_DEPTH + 2)
    )
    past = rounds.CALLER_DEPTH + 1
    _commit(repo, {
        "scripts/chain.py": hops,
        "tests/test_within.py": f"def test_it():\n    assert hop{rounds.CALLER_DEPTH}\n",
        "tests/test_past.py": f"def test_it():\n    assert hop{past}\n",
    })  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_within.py" in picked and "tests/test_past.py" not in picked


def test_a_hub_reached_is_taken_but_not_followed(repo) -> None:
    """R1: a reached definition read by more than `HUB_READERS` definitions is taken, and its
    readers are not followed."""
    hub = "\n\ndef hub():\n    return helper()\n" + _readers("past", "hub", rounds.HUB_READERS + 1)
    _commit(repo, {
        "scripts/hub.py": hub,
        "tests/test_hub.py": "def test_it():\n    assert hub\n",
        "tests/test_past_hub.py": "def test_it():\n    assert past_0\n",
    })  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_hub.py" in picked and "tests/test_past_hub.py" not in picked


def test_a_definition_read_by_exactly_hub_readers_is_followed(repo) -> None:
    """R1's boundary: a reached definition with exactly `HUB_READERS` readers is no hub, so its
    readers are followed."""
    busy = "\n\ndef busy():\n    return helper()\n" + _readers("near", "busy", rounds.HUB_READERS)
    _commit(repo, {
        "scripts/busy.py": busy,
        "tests/test_near.py": "def test_it():\n    assert near_0\n",
    })  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_near.py" in _picked(repo, "scripts/app.py")


def test_a_changed_hub_still_takes_its_direct_callers(repo) -> None:
    """R1: a changed definition that is itself a hub still takes its direct readers."""
    _commit(repo, {
        "scripts/many.py": _readers("reader", "helper", rounds.HUB_READERS + 1),
        "tests/test_reader.py": "def test_it():\n    assert reader_0\n",
    })  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_reader.py" in _picked(repo, "scripts/app.py")


def test_a_command_run_through_main_is_found_by_its_name(repo) -> None:
    """R11b: `main()` dispatches by argv, so a caller registered `@command("<name>")` runs the
    tests holding its name quoted, which reach it only through `main()`."""
    cli = (
        "import app\n\n\ndef command(name):\n    return lambda f: f\n\n\n"
        '@command("tidy")\ndef cli_tidy(args):\n    return app.helper()\n'
    )
    _commit(repo, {"scripts/cli.py": cli,
                   "tests/test_cli.py": 'def test_it():\n    main(["tidy"])\n'})  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_cli.py" in _picked(repo, "scripts/app.py")


CLI = (
    "import app\n\n\ndef command(name):\n    return lambda f: f\n\n\n"
    '@command("tidy")\ndef cli_tidy(args):\n    return app.helper()\n'
)
ARGV = {
    # Each holds the command's name where an argv is built: it runs.
    "tests/test_positional.py": 'def test_it(root):\n    run_script(root, "tidy")\n',
    "tests/test_assigned.py": 'def test_it():\n    argv = ["tidy"]\n    go(argv)\n',
    "tests/test_args_kw.py": 'def test_it():\n    go(args=["tidy"])\n',
}
NOT_ARGV = {
    # Each holds the name quoted, but never in an argv: it doesn't run for it.
    "tests/test_dict.py": 'def test_it():\n    go({"place": "tidy"})\n',
    "tests/test_compare.py": 'def test_it(x):\n    return x == "tidy"\n',
    "tests/test_assert.py": 'def test_it(y):\n    assert y == "tidy"\n',
    "tests/test_for.py": 'def test_it():\n    for c in ("tidy",):\n        go(c)\n',
}


def test_a_quoted_command_counts_only_in_an_argv_position(repo) -> None:
    """R3: a reached command's name picks a test only as a call's positional argument, an
    element of a list or tuple passed to a call, or one assigned to a name."""
    _commit(repo, {"scripts/cli.py": CLI, **ARGV, **NOT_ARGV})
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    picked = set(_picked(repo, "scripts/app.py"))
    assert set(ARGV) <= picked, set(ARGV) - picked
    assert not set(NOT_ARGV) & picked, set(NOT_ARGV) & picked


def test_a_test_reaching_a_change_through_its_helpers_runs(repo) -> None:
    """R11b: the tests' own helpers are in the name graph, so a test calling only a helper that
    calls the changed function runs."""
    _commit(repo, {
        "tests/helpers.py": "import app\n\n\ndef run_it():\n    return app.caller()\n",
        "tests/test_via_helper.py": (
            "from helpers import run_it\n\n\ndef test_it():\n    run_it()\n"
        ),
    })  # fmt: skip
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_via_helper.py" in _picked(repo, "scripts/app.py")


def test_a_local_sharing_a_name_is_no_reference(repo) -> None:
    """R11b, as built: a caller reads the changed name as a module-level name or an attribute of
    one, so a local that shares it is no caller; and a test runs for a caller it reads in code,
    never for the word in a string or a local of its own."""
    _write(repo, "scripts/local.py", "def unrelated(helper):\n    return helper\n")
    _write(repo, "tests/test_unrelated.py", "def test_it():\n    assert unrelated\n")
    _write(repo, "tests/test_word.py", 'def test_it():\n    caller = "caller"\n    assert caller\n')
    _write(repo, "tests/test_fixture.py", "def test_it(caller):\n    pass\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "more")
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_caller.py" in picked and "tests/test_fixture.py" in picked
    assert "tests/test_unrelated.py" not in picked and "tests/test_word.py" not in picked


def test_a_deleted_function_counts_as_changed(repo) -> None:
    """R11b: a definition the diff removed is read on the old side."""
    _edit(repo, "\n\ndef other():\n    return os.sep\n", "\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_other.py" in picked and "tests/test_helper.py" not in picked


def test_a_module_level_change_selects_by_file(repo) -> None:
    """R11c: a changed line outside every definition selects the tests naming the script."""
    _edit(repo, "import os\n", "import os\nimport sys\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_by_file.py" in picked and "tests/test_other.py" not in picked


def test_a_changed_test_runs(repo) -> None:
    """R11d: a changed or added test file is selected; a removed one can't be."""
    _write(repo, "tests/test_new.py", "def test_it():\n    pass\n")
    (repo / "tests" / "test_guide.py").unlink()
    picked = _picked(repo, "tests/test_new.py", "tests/test_guide.py")
    assert "tests/test_new.py" in picked and "tests/test_guide.py" not in picked


def test_a_test_that_runs_a_script_whole_follows_every_script(repo) -> None:
    """R11e: a test that runs a script as a process is selected on any script change, and not on
    a doc's."""
    _commit(repo, {"tests/test_uv.py": "from uv_run import uv_script\n"})
    _edit(repo, "    return os.sep\n", "    return os.linesep\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_whole.py" in picked and "tests/test_uv.py" in picked
    _write(repo, "docs/guide.md", "# Guide, again\n")
    assert "tests/test_whole.py" not in _picked(repo, "docs/guide.md")


ENTRY = """\
def command(name):
    return lambda f: f


def reached():
    return 1


def unreached():
    return 2


def deep():
    return 4


def deeper():
    return deep()


def deepest():
    return deeper()


@command("go")
def cli_go(args):
    return reached() + deepest()


def main():
    return 0
"""


def test_a_process_starting_test_waits_for_an_entry_point(repo) -> None:
    """R4, bounded by D1: in a script with a top-level `main()` and no module-level change, the
    tests that start a script run only when `main` or a `@command` definition is in the change's
    bounded reach, within `CALLER_DEPTH`."""
    _commit(repo, {"scripts/entry.py": ENTRY})
    _git(repo, "branch", "-f", "main")
    path = repo / "scripts" / "entry.py"
    path.write_text(ENTRY.replace("return 2", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" not in _picked(repo, "scripts/entry.py")
    path.write_text(ENTRY.replace("return 4", "return 3"), encoding="utf-8", newline="\n")
    assert rounds.CALLER_DEPTH < 3, "a command three hops up is past the reach"
    assert "tests/test_whole.py" not in _picked(repo, "scripts/entry.py")
    path.write_text(ENTRY.replace("return 1", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" in _picked(repo, "scripts/entry.py")
    path.write_text(ENTRY.replace("return 0", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" in _picked(repo, "scripts/entry.py")
    path.write_text("import os\n" + ENTRY, encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" in _picked(repo, "scripts/entry.py"), "a module-level change"
    command = '@command("go")\ndef cli_go(args):\n    return reached() + deepest()\n'
    gone = ENTRY.replace(command, "")
    assert gone != ENTRY
    path.write_text(gone, encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" in _picked(repo, "scripts/entry.py"), "a deleted command"


RUNNERS = {
    # Each starts a script as a process, so each runs on any script change.
    "tests/test_imports_uv.py": "import uv_run\n",
    "tests/test_from_uv.py": "from uv_run import uv_script as run\n",
    "tests/test_popen.py": (
        "from subprocess import Popen\n\n\ndef test_it():\n"
        '    Popen(args=("uv", "run", "--quiet", "--script", "x.py"))\n'
    ),
    "tests/test_by_path.py": (
        "import subprocess\nimport sys\nfrom pathlib import Path\n\n"
        'ROOT = Path(__file__).parents[1]\nSCRIPT = ROOT / "scripts" / "app.py"\n\n\n'
        'def test_it():\n    subprocess.check_output([sys.executable, str(SCRIPT), "go"])\n'
    ),
    "tests/test_fstring.py": (
        "import subprocess\n\n\ndef test_it(root):\n"
        '    subprocess.run(["sh", "-c", f"python {root}/scripts/app.py go"])\n'
    ),
    "tests/test_via_runner.py": ("import runners\n\n\ndef test_it():\n    runners.start_app()\n"),
    "tests/test_helper_path.py": (
        "import subprocess\nimport sys\n\nfrom runners import APP\n\n\ndef test_it():\n"
        "    subprocess.run([sys.executable, APP])\n"
    ),
    "tests/test_broken.py": "def test_it(:\n    pass\n",
    "tests/test_check_call.py": (
        "import subprocess\n\n\ndef test_it():\n"
        '    subprocess.check_call(["uv", "run", "--script", "x.py"])\n'
    ),
    "tests/test_call.py": (
        "import sys\nfrom subprocess import call\n\n\ndef test_it():\n"
        '    call([sys.executable, "scripts/app.py"])\n'
    ),
    "tests/test_as_posix.py": (
        "import subprocess\nimport sys\nfrom pathlib import Path\n\n"
        'SCRIPT = Path("scripts") / "app.py"\n\n\n'
        "def test_it():\n    subprocess.run([sys.executable, SCRIPT.as_posix()])\n"
    ),
    "tests/test_sdlc_tool.py": (
        "import subprocess\nimport sys\n\n\ndef test_it():\n"
        '    subprocess.run([sys.executable, ".sdlc/tool.py"])\n'
    ),
    "tests/test_path_args.py": (
        "import subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef test_it():\n"
        '    subprocess.run([sys.executable, str(Path("root", "scripts", "app.py"))])\n'
    ),
    "tests/test_joinpath.py": (
        "import subprocess\nimport sys\nfrom pathlib import Path\n\n\ndef test_it():\n"
        '    subprocess.run([sys.executable, Path("root").joinpath("scripts", "app.py")])\n'
    ),
    "tests/test_module_file.py": (
        "import subprocess\nimport sys\n\ntool = load()\n\n\ndef test_it():\n"
        "    subprocess.Popen([sys.executable, tool.__file__])\n"
    ),
    "tests/test_module_self.py": (
        "import subprocess\n\ntool = load()\n\n\ndef test_it():\n"
        '    subprocess.run([tool.sys.executable, str(tool.TOOL_SCRIPT), "go"])\n'
    ),
    "tests/test_as_fixture.py": "def test_it(start_app):\n    pass\n",
    "tests/test_loop.py": (
        "import subprocess\nimport sys\n\napp = load()\n\n\ndef test_it():\n"
        '    writers = [(app.__file__, "a")]\n'
        "    kids = [subprocess.Popen([sys.executable, str(path), mark])\n"
        "            for path, mark in writers]\n"
    ),
}
QUIET = {
    # Each says `--script` or names a script, but never starts one as a process.
    "tests/test_docstring.py": (
        '"""Runs nothing: the skills call `uv run --script scripts/app.py`."""\n\n\n'
        "def test_it():\n"
        '    """`uv run --script` is what the rule says."""\n'
        '    rule = "Bash(uv run --quiet --script scripts/app.py *)"\n'
        '    assert rule == "Bash(uv run --quiet --script scripts/app.py *)"  # --script\n'
    ),
    "tests/test_git_only.py": (
        "import subprocess\n\n\ndef test_it():\n"
        '    subprocess.run(["git", "log", "--", "scripts/"])\n'
    ),
    "tests/test_other_scope.py": (
        "import subprocess\n\n\ndef test_reads():\n"
        '    path = "scripts/app.py"\n    assert path\n\n\n'
        "def test_git(path):\n"
        '    subprocess.run(["git", "-C", path, "status"])\n'
    ),
    "tests/test_loaded.py": (
        "import subprocess\n\n"
        'app = load("scripts/app.py")\n\n\ndef test_it():\n'
        '    subprocess.run(["git", "-C", str(app.where()), "status"])\n'
    ),
    "tests/test_quiet_helper.py": ("import runners\n\n\ndef test_it():\n    runners.list_tags()\n"),
    "tests/test_module_dir.py": (
        "import subprocess\n\ntool = load()\n\n\ndef test_it():\n"
        '    subprocess.run(["git", "-C", str(tool.TOOL_DIR), "status"])\n'
    ),
}
TOOL = """\
from pathlib import Path

TOOL_SCRIPT = Path(__file__).resolve()
TOOL_DIR = Path(__file__).resolve().parent
"""
HELPER = """\
import subprocess
import sys

APP = "scripts/app.py"


def _start(*args):
    return subprocess.run([sys.executable, APP, *args])


def start_app():
    return _start("go")


def list_tags():
    return subprocess.run(["git", "tag"])
"""


def test_only_a_test_starting_a_script_follows_every_script(repo) -> None:
    """R11e, as 327 reads it: a test file runs on any script change only when its code starts a
    script as a process (imports `uv_run`, or calls a subprocess whose argv names `--script` or a
    script's path, itself or through a `tests/` helper it calls, takes as a fixture, or a path a
    helper assigns, joined by `/`, `Path(...)` or `joinpath()`, a loop's name, or a loaded
    script's `__file__` or own-path constant); a file that won't parse counts. `--script` in a
    docstring, a comment or an asserted string, a subprocess that starts no script, a script's
    path assigned only in another function's scope, or a script's folder held on its module
    (`TOOL_DIR`), selects nothing."""
    _commit(repo, {**RUNNERS, **QUIET, "tests/runners.py": HELPER, "scripts/tool.py": TOOL})
    _edit(repo, "    return os.sep\n", "    return os.linesep\n")
    picked = set(_picked(repo, "scripts/app.py"))
    assert set(RUNNERS) <= picked, set(RUNNERS) - picked
    assert not set(QUIET) & picked, set(QUIET) & picked


def test_a_text_path_selects_the_tests_naming_it(repo) -> None:
    """R11f: a doc selects the tests naming its path, its file name or a parent folder's name."""
    _write(repo, "docs/guide.md", "# Guide, again\n")
    picked = _picked(repo, "docs/guide.md")
    assert "tests/test_guide.py" in picked and "tests/test_helper.py" not in picked
    _write(repo, "docs/other.md", "# Other\n")
    _write(repo, "tests/test_folder.py", 'WHERE = "docs"\n')
    assert "tests/test_folder.py" in _picked(repo, "docs/other.md")


def test_the_always_run_set_always_runs(repo) -> None:
    """R11g: the always-run set is selected with no change at all; only its files that exist."""
    assert rounds.ALWAYS == [
        "tests/test_skills.py", "tests/test_nothing_local.py", "tests/test_defaults.py",
        "tests/test_modules.py", "tests/test_windows.py", "tests/test_suite_shape.py",
    ]  # fmt: skip
    assert _picked(repo) == ["tests/test_skills.py"]
    assert all((ROOT / p).is_file() for p in rounds.ALWAYS)


def test_an_untracked_script_counts_whole(repo) -> None:
    """R11h: an untracked script counts as changed in all its lines."""
    _write(repo, "scripts/fresh.py", "def brand_new():\n    return 1\n")
    _write(repo, "tests/test_fresh.py", "def test_it():\n    assert brand_new\n")
    _git(repo, "add", "tests/test_fresh.py")
    _git(repo, "commit", "-q", "-m", "its test")
    picked = _picked(repo, "scripts/fresh.py")
    assert "tests/test_fresh.py" in picked and "tests/test_helper.py" not in picked


def test_a_script_that_wont_parse_runs_the_tests_naming_it(repo) -> None:
    """Design, widening on doubt: a changed script that won't parse is a module-level change."""
    _edit(repo, "def other():", "def other(:")
    assert "tests/test_by_file.py" in _picked(repo, "scripts/app.py")


def test_main_prints_the_selection_one_a_line(repo, capsys, monkeypatch) -> None:
    """R11: `main()` reads both values and prints the files, sorted, one a line; no changed path
    at all prints the always-run set, never `tests/`; a selector that raises prints `tests/`."""
    monkeypatch.chdir(repo)
    monkeypatch.setenv("SDLC_FORK", _git(repo, "merge-base", "main", "HEAD"))
    _write(repo, "docs/guide.md", "# Guide, again\n")
    _write(repo, "tests/test_other.py", "def test_it():\n    assert other is not None\n")
    monkeypatch.setenv("SDLC_CHANGED", "tests/test_other.py\ndocs/guide.md")
    assert rounds.main() == 0
    assert capsys.readouterr().out == (
        "tests/test_guide.py\ntests/test_other.py\ntests/test_skills.py\n"
    )
    monkeypatch.setenv("SDLC_CHANGED", "")
    assert rounds.main() == 0 and capsys.readouterr().out == "tests/test_skills.py\n"

    def broken(*_):
        raise ValueError("no reading")

    monkeypatch.setattr(rounds, "select", broken)
    monkeypatch.setenv("SDLC_CHANGED", "docs/guide.md")
    assert rounds.main() == 0 and capsys.readouterr().out == "tests/\n"


# ---------------------------------------------------------------- this repo's selection (336)


# The window's real failures: every round or land gate attempt with `Verdict: FAIL` in changes
# 321–335 whose tail names a failing `tests/test_*.py`, one case a failing file, as
# `(change, definitions, file)`. Drawn once by git reads of each `Close` commit's first parent
# (`build/*.gate.md`, one attempt each), the definitions by `_touched()` on both sides of the
# change's landed commit against its parent, kept only where they still exist (322's `_stayed`
# is gone). Two attempts qualify, both at a land gate; 324's landed diff touched no script
# definition.
CORPUS = [
    ("322", {"CITED_REFUSED", "CWD_RESET", "MEND_CAUSE_NAMES", "MEND_MARKERS",
             "REFUSED_BEFORE_RUN", "_home_calls", "_refused", "_refused_why",
             "evidence_problems"}, "tests/test_modules.py"),
    ("322", {"CITED_REFUSED", "CWD_RESET", "MEND_CAUSE_NAMES", "MEND_MARKERS",
             "REFUSED_BEFORE_RUN", "_home_calls", "_refused", "_refused_why",
             "evidence_problems"}, "tests/test_windows.py"),
    ("324", set(), "tests/test_modules.py"),
]  # fmt: skip
# The cases the narrowed selector misses, by `(change, file)`, each with its reason.
KNOWN_MISSES: dict[tuple[str, str], str] = {}


@pytest.mark.parametrize("case", CORPUS, ids=lambda c: f"{c[0]}-{Path(c[2]).stem}")
def test_a_window_failure_is_picked(case) -> None:
    """R6: each of the window's real gate failures is picked from its change's definitions, but
    for a known miss, which is not. The landed diff stands in for the round's tree, which history
    doesn't hold: it is a superset of any round's, so this errs toward picking."""
    change, names, file = case
    picked = file in rounds.select_names(ROOT, names)
    assert picked != ((change, file) in KNOWN_MISSES), (change, file)


def test_the_known_misses_are_bounded() -> None:
    """R6: the corpus isn't empty, every known miss is one of its cases, and they are at most a
    fifth of it."""
    cases = {(change, file) for change, _, file in CORPUS}
    assert CORPUS and set(KNOWN_MISSES) <= cases
    assert len(KNOWN_MISSES) * 5 <= len(CORPUS)


@pytest.mark.parametrize(
    ("name", "cap"),
    [("evidence_problems", 21), ("queue_order", 13), ("cmd_ready", 24), ("render_issue", 8),
     ("folder_ignores", 61), ("_resolve_trunk", 38)],
)  # fmt: skip
def test_the_selection_on_this_repo_is_bounded(name, cap) -> None:
    """R5, its caps D1's: one changed definition in a shared script picks at most its measured
    count on this checkout, `ALWAYS` included (the intent's before: 42, 57, 24, 29, 63, 68). This
    file names each one as this test's own data, so it picks itself, and isn't counted."""
    picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
    assert len(picked) <= cap, sorted(picked)


def test_select_names_runs_no_process(monkeypatch) -> None:
    """R8: picking for a set of names runs no process, git included."""

    def refuse(*_, **__):
        raise AssertionError("select_names ran a process")

    monkeypatch.setattr(rounds.subprocess, "run", refuse)
    assert rounds.select_names(ROOT, {"queue_order"})


def test_the_docstring_states_the_bounded_rules() -> None:
    """R9: the module docstring names the bounds and the narrowed rules; the bounds are ints of
    at least 1."""
    doc = rounds.__doc__
    assert all(word in doc for word in ("CALLER_DEPTH", "HUB_READERS", "argv", "main()"))
    for bound in (rounds.CALLER_DEPTH, rounds.HUB_READERS):
        assert type(bound) is int and bound >= 1


# ---------------------------------------------------------------- round-check.sh (R10)


LOGGER = """#!/bin/sh
printf '%s\\n' "$(basename "$0") $*" >> "$ROUND_LOG"
case "$*" in
  *round-tests.py*) printf '%s\\n' tests/test_a.py tests/test_b.py ;;
esac
# Fails, with FAKE_EXIT, only on a call whose argv holds FAIL_ON (set empty, every call).
case "$*" in
  *"${FAIL_ON-<none>}"*) exit "${FAKE_EXIT:-1}" ;;
esac
exit 0
"""


def _scratch(tmp_path: Path) -> tuple[Path, dict]:
    """A folder holding `round-check.sh` and a `check.sh` that logs, with fake `uv` and `claude`
    on `PATH` that log their argv."""
    here = tmp_path / "here"
    bin_dir = tmp_path / "bin"
    for folder in (here, bin_dir):
        folder.mkdir()
    shutil.copy(ROUND_CHECK, here / "round-check.sh")
    for path in (bin_dir / "uv", bin_dir / "claude", here / "check.sh"):
        path.write_text(LOGGER, encoding="utf-8", newline="\n")
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
    (here / "round-check.sh").chmod(0o755)
    env = {k: v for k, v in os.environ.items() if k not in ("SDLC_CHANGED", "SDLC_FORK")}
    env.update(PATH=f"{bin_dir}{os.pathsep}{env['PATH']}", ROUND_LOG=str(tmp_path / "log"))
    return here, env


def _run(here: Path, env: dict) -> tuple[int, list[str]]:
    done = subprocess.run(
        ["bash", str(here / "round-check.sh")], cwd=here, env=env, capture_output=True,
        encoding="utf-8",
    )  # fmt: skip
    log = Path(env["ROUND_LOG"])
    return done.returncode, log.read_text(encoding="utf-8").splitlines() if log.exists() else []


def test_round_check_delegates_without_its_inputs(tmp_path) -> None:
    """R10: with `SDLC_CHANGED` or `SDLC_FORK` unset it runs `./check.sh`, with its exit code."""
    here, env = _scratch(tmp_path)
    assert _run(here, {**env, "SDLC_FORK": "abc"}) == (0, ["check.sh "])
    Path(env["ROUND_LOG"]).unlink()
    failing = {**env, "SDLC_CHANGED": "a.py", "FAIL_ON": "", "FAKE_EXIT": "3"}
    assert _run(here, failing) == (3, ["check.sh "])


def test_round_check_runs_its_steps_in_order(tmp_path) -> None:
    """R10: ruff and the formatter on the changed `.py` files that exist, pytest on what the
    selector prints, then the two validates; fail-fast on a step's exit."""
    here, env = _scratch(tmp_path)
    (here / "kept.py").write_text("x = 1\n", encoding="utf-8")
    (here / "sub dir").mkdir()
    (here / "sub dir" / "spaced.py").write_text("x = 1\n", encoding="utf-8")
    env = {**env, "SDLC_CHANGED": "kept.py\ngone.py\nREADME.md\nsub dir/spaced.py",
           "SDLC_FORK": "abc", "SDLC_CPUS": "3"}  # fmt: skip
    code, log = _run(here, env)
    assert code == 0, log
    assert log == [
        "uv run --quiet --group dev ruff check --force-exclude kept.py sub dir/spaced.py",
        "uv run --quiet --group dev ruff format --check --force-exclude kept.py sub dir/spaced.py",
        "uv run --quiet --script .sdlc/round-tests.py",
        "uv run --quiet --group dev pytest -q -n 3 tests/test_a.py tests/test_b.py",
        "claude plugin validate --strict .",
        "claude plugin validate --strict plugins/factory",
    ]
    Path(env["ROUND_LOG"]).unlink()
    code, log = _run(here, {**env, "SDLC_CHANGED": "README.md", "FAIL_ON": "round-tests",
                            "FAKE_EXIT": "5"})  # fmt: skip
    assert code == 5 and log == ["uv run --quiet --script .sdlc/round-tests.py"], log


def test_round_check_has_no_tolerance_for_pytests_exit_5(tmp_path) -> None:
    """R10: pytest's exit 5 (nothing collected) is the script's exit, and the validates never
    run after it."""
    here, env = _scratch(tmp_path)
    env = {**env, "SDLC_CHANGED": "README.md", "SDLC_FORK": "abc", "FAIL_ON": "pytest",
           "FAKE_EXIT": "5"}  # fmt: skip
    code, log = _run(here, env)
    assert code == 5 and log[-1].startswith("uv run --quiet --group dev pytest "), log
    assert not [line for line in log if line.startswith("claude ")], log


def test_round_check_with_no_changed_path_runs_the_always_set_and_validates(tmp_path) -> None:
    """Design, edge cases: `SDLC_CHANGED` set but empty is a round with nothing changed: the
    selector, pytest and both validates run, with no ruff and no `check.sh`."""
    here, env = _scratch(tmp_path)
    code, log = _run(here, {**env, "SDLC_CHANGED": "", "SDLC_FORK": "abc", "SDLC_CPUS": "2"})
    assert code == 0 and log == [
        "uv run --quiet --script .sdlc/round-tests.py",
        "uv run --quiet --group dev pytest -q -n 2 tests/test_a.py tests/test_b.py",
        "claude plugin validate --strict .",
        "claude plugin validate --strict plugins/factory",
    ], log


# ---------------------------------------------------------------- this repo's config (R9)


def test_this_repo_sets_and_guards_its_round_check() -> None:
    """R9: the config names the round check, and both its files are reviewed as sensitive."""
    config = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
    assert config["commands"]["round_check"] == "./round-check.sh"
    sensitive = config["review"]["sensitive"]
    assert {"check.sh", "round-check.sh", ".sdlc/round-tests.py"} <= set(sensitive)
