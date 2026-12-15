"""This repo's round check (321): `.sdlc/round-tests.py`, which picks the test files a build round's
diff can affect, `round-check.sh`, which runs them, and the config that names both.

The selector's rules are each tried on a scratch repo holding a small script and its tests; the
script is run with a fake `uv` and `claude` on `PATH`, which log their argv.
"""

from __future__ import annotations

import ast
import importlib.util
import json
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
     "tests/conftest.py", "tests/factory_helpers.py", "tests/fixtures/a.py", "tests/data.txt",
     "hooks/run.py"],
)  # fmt: skip
def test_an_unmapped_path_runs_everything(repo, path) -> None:
    """R11a: a path no rule maps selects the whole suite: Python under `tests/` that isn't a
    test, and a file at `tests/`'s top level, among them (373, the person's R1)."""
    _write(repo, path, "changed\n")
    assert _picked(repo, path) == ["tests/"]


def test_a_test_fixture_is_read_as_a_text_path(repo) -> None:
    """373, the person's R1: a file in a folder under `tests/` that isn't Python (a fixture, a
    recorded prompt) is read as any other text path: the tests naming it, its file name or its
    folder, or listing it, run; not every test."""
    _commit(repo, {
        "tests/fixtures/close.json": "{}\n",
        "tests/test_reads_fixture.py": (
            "from pathlib import Path\n\nHERE = Path(__file__).parent\n\n\n"
            'def test_it():\n    assert (HERE / "fixtures" / "close.json").read_text()\n'
        ),
        "tests/test_lists_fixtures.py": (
            "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
            'def test_it():\n    assert list((ROOT / "tests").rglob("*.json"))\n'
        ),
    })  # fmt: skip
    _write(repo, "tests/fixtures/close.json", '{"changed": 1}\n')
    picked = set(_picked(repo, "tests/fixtures/close.json"))
    assert {"tests/test_reads_fixture.py", "tests/test_lists_fixtures.py"} <= picked, picked
    assert "tests/" not in picked and "tests/test_helper.py" not in picked, picked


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


def test_a_docstring_edit_skips_the_callers(repo) -> None:
    """348 R8: a definition whose code is the same but for its docstring, its comments or its
    formatting is prose-only: it runs the tests naming it, never its callers' tests, and starts
    no script's tests by itself."""
    for old, new in [
        ("def helper():\n", 'def helper():\n    """The limit."""\n'),
        ("    return LIMIT\n", "    # the limit\n    return LIMIT\n"),
        ("# The helper's own comment.", "# The helper, said again."),
        ("    return LIMIT\n", "    return (\n        LIMIT\n    )\n"),
    ]:
        _git(repo, "checkout", "-q", "--", "scripts/app.py")
        _edit(repo, old, new)
        picked = _picked(repo, "scripts/app.py")
        assert "tests/test_helper.py" in picked, new
        assert "tests/test_caller.py" not in picked and "tests/test_whole.py" not in picked, new


SHAPES = """\
class Shape:
    def area(self):
        \"\"\"The area.\"\"\"
        return 1


def outer():
    def inner():
        \"\"\"Inside.\"\"\"
        return 2

    return inner()


def use_shape():
    return Shape().area() + outer()
"""


def test_a_nested_docstring_edit_skips_the_callers(repo) -> None:
    """348 R8: a method's or a nested function's docstring is removed too, so editing one is
    prose-only, and the caller's test doesn't run."""
    test = "def test_it():\n    assert use_shape\n"
    _commit(repo, {"scripts/shapes.py": SHAPES, "tests/test_use_shape.py": test})
    _git(repo, "branch", "-f", "main")
    path = repo / "scripts" / "shapes.py"
    for old, new in [("The area.", "The shape's area."), ("Inside.", "The inner one.")]:
        path.write_text(SHAPES.replace(old, new), encoding="utf-8", newline="\n")
        assert "tests/test_use_shape.py" not in _picked(repo, "scripts/shapes.py"), new
    path.write_text(SHAPES.replace("return 2", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_use_shape.py" in _picked(repo, "scripts/shapes.py"), "a code edit"


def test_a_docstring_and_code_edit_is_code(repo) -> None:
    """348 R8: a docstring edit beside a code edit in the same definition is a code change."""
    _edit(repo, "def helper():\n    return LIMIT\n", 'def helper():\n    """X."""\n    return 4\n')
    assert "tests/test_caller.py" in _picked(repo, "scripts/app.py")


DOC_READERS = {
    # Each reads a docstring or the changed script's source: it runs on a prose-only edit.
    "tests/test_doc_attr.py": (
        'import app\n\n\ndef test_it():\n    assert "x" in app.helper.__doc__\n'
    ),
    "tests/test_getdoc.py": (
        "import inspect\n\nimport app\n\n\ndef test_it():\n"
        "    assert all(inspect.getdoc(f) for f in vars(app).values() if callable(f))\n"
    ),
    "tests/test_source.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert "x" in (ROOT / "scripts" / "app.py").read_text()\n'
    ),
    "tests/test_module_source.py": (
        "import app\n\n\ndef test_it():\n    with open(app.__file__) as f:\n        assert f\n"
    ),
    "tests/test_getsource.py": (
        "import inspect\n\nimport app\n\n\ndef test_it():\n    assert inspect.getsource(app)\n"
    ),
    "tests/test_getsourcelines.py": (
        "import inspect\n\nimport app\n\n\ndef test_it():\n    assert inspect.getsourcelines(app)\n"
    ),
    "tests/test_getcomments.py": (
        "import inspect\n\nimport app\n\n\ndef test_it():\n    assert inspect.getcomments(app)\n"
    ),
    "tests/test_get_docstring.py": (
        "import ast\n\n\ndef test_it(tree):\n    assert ast.get_docstring(tree)\n"
    ),
    "tests/test_read_bytes.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert (ROOT / "scripts" / "app.py").read_bytes()\n'
    ),
    "tests/test_scan.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    for p in (ROOT / "scripts").glob("*.py"):\n'
        '        assert "x" not in p.read_text()\n'
    ),
}
NOT_DOC_READERS = {
    "tests/test_says_doc.py": (
        '"""Reads `x.__doc__`, and calls `inspect.getsource()`."""\n\n\n'
        "def test_it():\n    # inspect.getsource(x) and y.__doc__, read_text()\n    pass\n"
    ),
    "tests/test_lists_only.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert list((ROOT / "scripts").glob("*.py"))\n'
    ),
    "tests/test_reads_doc.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert (ROOT / "docs" / "guide.md").read_text()\n'
    ),
}


def test_a_docstring_reader_still_runs(repo) -> None:
    """348 R9: a test whose code reads a docstring (`__doc__`, `getdoc`, `getsource`, …) or reads
    the changed script's file runs on a prose-only edit; one reading another file doesn't."""
    _commit(repo, {**DOC_READERS, **NOT_DOC_READERS})
    _edit(repo, "def caller():\n", 'def caller():\n    """Calls."""\n')
    picked = set(_picked(repo, "scripts/app.py"))
    assert set(DOC_READERS) <= picked, set(DOC_READERS) - picked
    assert not set(NOT_DOC_READERS) & picked


SCANNERS = {
    # Each reads the changed script as a file: it runs on any change to it.
    "tests/test_scan.py": DOC_READERS["tests/test_scan.py"],
    "tests/test_source.py": DOC_READERS["tests/test_source.py"],
}


def test_a_script_reader_runs_on_any_change_to_it(repo) -> None:
    """Round 1: a test reading the changed script as a file, by its path or through a listing
    holding it, runs on a code edit and a loose comment too; a test listing the scripts without
    reading them doesn't; a module's `__file__` read runs on a comment edit."""
    readers = {
        **SCANNERS,
        "tests/test_module_source.py": DOC_READERS["tests/test_module_source.py"],
    }
    _commit(repo, {**readers, **NOT_DOC_READERS})
    _edit(repo, "    return os.sep\n", "    return os.linesep\n")
    picked = set(_picked(repo, "scripts/app.py"))
    assert set(SCANNERS) <= picked and not set(NOT_DOC_READERS) & picked, picked
    _git(repo, "checkout", "-q", "--", "scripts/app.py")
    gap = "    return LIMIT\n\n\ndef caller"
    _edit(repo, gap, gap.replace("\n\n\n", "\n\n\n# A loose note.\n\n\n"))
    picked = set(_picked(repo, "scripts/app.py"))
    assert set(readers) <= picked and not set(NOT_DOC_READERS) & picked, picked


@pytest.mark.parametrize(
    "show",
    ["import app\n\n\ndef show():\n    return app.helper.__doc__\n",
     "import inspect\n\nimport app\n\n\ndef show():\n    return inspect.getdoc(app.helper)\n"],
    ids=["__doc__", "getdoc"],
)  # fmt: skip
def test_a_live_docstring_read_disables_prose(repo, show) -> None:
    """348 R11: while a script's code reads a live docstring (`__doc__`, `inspect.getdoc`), no
    edit is prose-only."""
    _commit(repo, {"scripts/show.py": show})
    assert rounds.reads_live_doc(repo)
    _edit(repo, "def helper():\n", 'def helper():\n    """The limit."""\n')
    assert "tests/test_caller.py" in _picked(repo, "scripts/app.py")


def test_a_loose_comment_is_no_module_change(repo) -> None:
    """348 R10: a comment line outside every definition is no module-level change, so it runs
    neither the tests naming the script nor those that start one; a line of the PEP 723 block or
    the `#!` line still is, as they change how the script runs. (A module docstring was one too,
    until 373 R1: `test_a_module_docstring_edit_is_prose`.)"""
    gap = "    return LIMIT\n\n\ndef caller"
    _edit(repo, gap, gap.replace("\n\n\n", "\n\n\n# A loose note.\n\n\n"))
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_by_file.py" not in picked and "tests/test_whole.py" not in picked, picked
    header = "#!/usr/bin/env python3\n# /// script\n# dependencies = []\n# ///\n"
    _commit(repo, {"scripts/app.py": header + APP})
    _git(repo, "branch", "-f", "main")
    for old, new in [("# dependencies = []", '# dependencies = ["x"]'), ("python3", "python")]:
        _git(repo, "checkout", "-q", "--", "scripts/app.py")
        _edit(repo, old, new)
        assert "tests/test_by_file.py" in _picked(repo, "scripts/app.py"), new


DOCUMENTED = '"""The app.\n\n# Not a comment.\n"""\n\n' + APP


def test_a_module_docstring_edit_is_prose(repo) -> None:
    """373 R1: a line of a script's module docstring, while the module's own code is the same on
    both sides, is prose: it runs the tests reading a docstring or the script's source, and
    neither those naming the script nor those starting one; added, edited or a `#` line inside
    it. With an import beside it, the module changed, and both run again."""
    reader = {"tests/test_doc_attr.py": DOC_READERS["tests/test_doc_attr.py"]}
    _commit(repo, reader)
    _edit(repo, "import os\n", '"""The app."""\n\nimport os\n')
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_doc_attr.py" in picked, "a docstring added"
    assert "tests/test_by_file.py" not in picked and "tests/test_whole.py" not in picked, picked
    _commit(repo, {"scripts/app.py": DOCUMENTED})
    _git(repo, "branch", "-f", "main")
    for old, new in [("The app.", "The app, said again."), ("# Not a comment.", "# Nor this.")]:
        _git(repo, "checkout", "-q", "--", "scripts/app.py")
        _edit(repo, old, new)
        picked = _picked(repo, "scripts/app.py")
        assert "tests/test_doc_attr.py" in picked, new
        assert "tests/test_by_file.py" not in picked, new
        assert "tests/test_whole.py" not in picked, new
    _edit(repo, "import os\n", "import os\nimport sys\n")
    picked = _picked(repo, "scripts/app.py")
    assert "tests/test_by_file.py" in picked and "tests/test_whole.py" in picked, "an import"
    _git(repo, "checkout", "-q", "--", "scripts/app.py")
    _commit(repo, {"scripts/show.py": "import app\n\n\ndef show():\n    return app.__doc__\n"})
    _git(repo, "branch", "-f", "main")
    _edit(repo, "The app.", "The app, said again.")
    assert "tests/test_by_file.py" in _picked(repo, "scripts/app.py"), "a live docstring read"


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


LOADER = """\
from pathlib import Path


def command(name):
    return lambda f: f


def _load_lib():
    return load(Path(__file__).with_name("lib.py"))


lib = _load_lib()


@command("go")
def cli_go(args):
    return lib.used()


def main():
    return 0
"""
LIB = """\
def leaf():
    return 1


def used():
    return 2
"""


def _bound(repo: Path) -> Path:
    """`scripts/lib.py`, bound by `scripts/cli.py`'s loader, committed on `main` too."""
    _commit(repo, {"scripts/cli.py": LOADER, "scripts/lib.py": LIB})
    _git(repo, "branch", "-f", "main")
    return repo / "scripts" / "lib.py"


def test_a_bound_module_waits_for_its_reach(repo) -> None:
    """348 R5: a module with no `main()` that a loader binds to a name is judged by its reach, as
    a script with `main()` is: a leaf starts nothing, a definition a command reads does."""
    lib = _bound(repo)
    assert "scripts/lib.py" in rounds.bound_modules(repo)
    assert "scripts/app.py" not in rounds.bound_modules(repo), "no loader names it"
    lib.write_text(LIB.replace("return 1", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" not in _picked(repo, "scripts/lib.py")
    lib.write_text(LIB.replace("return 2", "return 3"), encoding="utf-8", newline="\n")
    assert "tests/test_whole.py" in _picked(repo, "scripts/lib.py")
    block = 'def go():\n    return 1\n\n\nif __name__ == "__main__":\n    go()\n'
    loader = 'def _load_run():\n    return load("run.py")\n\n\nrun = _load_run()\n'
    _write(repo, "scripts/runner.py", loader)
    _write(repo, "scripts/run.py", block)
    assert "scripts/run.py" not in rounds.bound_modules(repo), "an `if __name__` block"
    _write(repo, "scripts/run.py", block.split("\n\n\nif")[0] + "\n")
    assert "scripts/run.py" in rounds.bound_modules(repo), "the same loader binds it without"


def test_a_bound_module_still_widens_on_doubt(repo) -> None:
    """348 R7: a deleted definition, a module-level change or a bound module that won't parse
    still runs the tests that start a script."""
    lib = _bound(repo)
    for text, why in [
        (LIB.replace("def leaf():\n    return 1\n\n\n", ""), "a deleted definition"),
        ("import os\n" + LIB, "a module-level change"),
        (LIB.replace("def leaf():", "def leaf(:"), "won't parse"),
    ]:
        lib.write_text(text, encoding="utf-8", newline="\n")
        assert "tests/test_whole.py" in _picked(repo, "scripts/lib.py"), why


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


GO = (
    "import subprocess\nimport sys\n\n\ndef _go(path):\n"
    "    subprocess.run([sys.executable, path])\n\n\n"
    'def test_it():\n    _go("scripts/tool.py")\n'
)


def test_a_starting_parameter_is_read_from_its_callers(repo) -> None:
    """373 R6: rule (e) reads a test file's own function's parameter as what the file's calls pass
    it, so `_go("scripts/tool.py")` starts a script, and runs on a module-level change."""
    _commit(repo, {"tests/test_go.py": GO})
    assert rounds.starts_script(GO, rounds.runners(repo))
    _edit(repo, "import os\n", "import os\nimport sys\n")
    assert "tests/test_go.py" in _picked(repo, "scripts/app.py")


def test_a_text_path_selects_the_tests_naming_it(repo) -> None:
    """R11f, as 348 narrows it: a doc selects the tests naming its path or its file name, and
    never an unrelated one."""
    _write(repo, "docs/guide.md", "# Guide, again\n")
    picked = _picked(repo, "docs/guide.md")
    assert "tests/test_guide.py" in picked and "tests/test_helper.py" not in picked
    _write(repo, "tests/test_full.py", 'DOC = "docs/guide.md"\n')
    assert "tests/test_full.py" in _picked(repo, "docs/guide.md")


def test_a_top_level_folder_name_selects_nothing(repo) -> None:
    """348 R1: the top-level folder is never a word, and under `plugins/factory/` the folder
    after it is the top level, so a test saying `docs` or `factory` runs for neither."""
    _write(repo, "docs/other.md", "# Other\n")
    _write(repo, "plugins/factory/README.md", "# Factory\n")
    _write(repo, "tests/test_folder.py", 'WHERE = "docs"\n')
    _write(repo, "tests/test_comment.py", "# the docs reviewer\n")
    _write(repo, "tests/test_factory_word.py", 'NAME = "factory"\n')
    picked = set(_picked(repo, "docs/other.md", "plugins/factory/README.md"))
    named = {"tests/test_folder.py", "tests/test_comment.py", "tests/test_factory_word.py"}
    assert not picked & named, picked & named


def test_a_skill_folder_name_still_selects(repo) -> None:
    """348 R2: a folder below the top level still names what a test is about."""
    _write(repo, "skills/ship/SKILL.md", "# Ship\n")
    _write(repo, "tests/test_ship.py", 'def test_it():\n    skill("ship")\n')
    assert "tests/test_ship.py" in _picked(repo, "skills/ship/SKILL.md")


# A test file's head: `ROOT`, the checkout's root, from its own `__file__`.
HEAD = "import os\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
# A function of the module reading a parameter it is passed.
MD = 'def _md(root):\n    return list((root / "docs").glob("*.md"))\n\n\n'
LISTERS = {
    # Each lists a folder in the checkout holding `docs/other.md`: it runs.
    "tests/test_list_rglob_root.py": HEAD + 'def test_it():\n    assert list(ROOT.rglob("*.md"))\n',
    "tests/test_list_iterdir.py": (
        HEAD + 'def test_it():\n    assert list((ROOT / "docs").iterdir())\n'
    ),
    "tests/test_list_listdir.py": HEAD + 'def test_it():\n    assert os.listdir(ROOT / "docs")\n',
    "tests/test_list_scandir.py": HEAD + 'def test_it():\n    assert os.scandir(ROOT / "docs")\n',
    "tests/test_list_path.py": (
        HEAD + 'def test_it():\n    assert list(Path(ROOT, "docs").glob("*.md"))\n'
    ),
    "tests/test_list_joinpath.py": (
        HEAD + 'def test_it():\n    assert list(ROOT.joinpath("docs").glob("*.md"))\n'
    ),
    "tests/test_list_helper_root.py": (
        "from paths import ROOT\n\n\n"
        'def test_it():\n    assert list((ROOT / "docs").glob("*.md"))\n'
    ),
    "tests/test_list_passed.py": HEAD + MD + "def test_it():\n    assert _md(ROOT)\n",
    "tests/test_list_md.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert list((ROOT / "docs").glob("*.md"))\n'
    ),
    "tests/test_list_walk.py": (
        "import os\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        "def test_it():\n    for top in ('docs', 'skills'):\n"
        "        assert list(os.walk(ROOT / top))\n"
    ),
    "tests/test_list_unread.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it(kind):\n    assert list((ROOT / "docs").glob(f"*.{kind}"))\n'
    ),
}
NOT_LISTERS = {
    # Each lists a folder, but not one holding `docs/other.md` by its pattern or its root.
    "tests/test_list_root_only.py": HEAD + 'def test_it():\n    assert list(ROOT.glob("*.md"))\n',
    "tests/test_list_passed_scratch.py": (
        HEAD + MD + "def test_it(tmp_path):\n    assert not _md(tmp_path)\n"
    ),
    "tests/test_list_html.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert not list((ROOT / "docs").glob("*.html"))\n'
    ),
    "tests/test_list_scratch.py": (
        'def test_it(tmp_path):\n    assert not list(tmp_path.rglob("*.md"))\n'
    ),
    "tests/test_list_other.py": (
        "from pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\n\n\n"
        'def test_it():\n    assert list((ROOT / "skills").rglob("*.md"))\n'
    ),
}


def test_a_folder_listing_selects_the_files_it_lists(repo) -> None:
    """348 R3: a test listing a checkout folder (`glob`, `rglob`, `iterdir`, `os.walk`, …) runs
    for a changed file its listing returns, a pattern it can't read matching every file; a
    pattern that misses, another folder, or a scratch folder (`tmp_path`) selects nothing."""
    for rel, text in {**LISTERS, **NOT_LISTERS}.items():
        _write(repo, rel, text)
    _write(repo, "tests/paths.py", HEAD)
    _write(repo, "docs/other.md", "# Other\n")
    picked = set(_picked(repo, "docs/other.md"))
    assert set(LISTERS) <= picked, set(LISTERS) - picked
    assert not set(NOT_LISTERS) & picked, set(NOT_LISTERS) & picked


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


# The real gate failures since the round check began (373 R10): every round or land gate attempt
# with `Verdict: FAIL` whose tail names a `tests/test_*.py`, read from each `Close` commit's first
# parent by `.sdlc/round-corpus.py` and saved as `.sdlc/round-corpus.json`, one case a failing
# file, as `(change, definitions, file)`. Regenerate it with
# `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json`.
CORPUS_FILE = ROOT / ".sdlc" / "round-corpus.json"
CORPUS = [
    (change, set(names), file)
    for change, names, file in json.loads(CORPUS_FILE.read_text(encoding="utf-8"))["cases"]
]
# The cases the selector's names alone miss, by `(change, file)`, each with its reason.
KNOWN_MISSES: dict[tuple[str, str], str] = {
    ("343", "tests/test_adoption.py"): (
        "a round's whole select() at 343's landed commit picks it (replayed, 34 files); its "
        "definitions alone, on this checkout, don't reach it"
    ),
    ("349", "tests/test_land.py"): (
        "the tail names test_land.py as test_windows.py's parameter, the test that failed; and "
        "349 changed pyproject.toml, which runs every test"
    ),
    ("366", "tests/test_feature_map.py"): (
        "366 changed pyproject.toml and tests/conftest.py, which run every test"
    ),
}


@pytest.mark.parametrize("case", CORPUS, ids=lambda c: f"{c[0]}-{Path(c[2]).stem}")
def test_a_window_failure_is_picked(case) -> None:
    """R6, over 373 R10's corpus: each real gate failure is picked from its change's definitions,
    but for a known miss, which is not. The landed diff stands in for the round's tree, which
    history doesn't hold: it is a superset of any round's, so this errs toward picking."""
    change, names, file = case
    picked = file in rounds.select_names(ROOT, names)
    assert picked != ((change, file) in KNOWN_MISSES), (change, file)


def test_the_known_misses_are_bounded() -> None:
    """R6, over 373 R10's corpus: the corpus isn't empty, every known miss is one of its cases with
    its reason, and they are at most a fifth of it."""
    cases = {(change, file) for change, _, file in CORPUS}
    assert CORPUS and set(KNOWN_MISSES) <= cases
    assert all(reason.strip() for reason in KNOWN_MISSES.values())
    assert len(KNOWN_MISSES) * 5 <= len(CORPUS)


@pytest.mark.parametrize(
    ("name", "cap"),
    [("evidence_problems", 22), ("queue_order", 13), ("cmd_ready", 25), ("render_issue", 8),
     ("folder_ignores", 62), ("_resolve_trunk", 40), ("command_parts", 8)],
)  # fmt: skip
def test_the_selection_on_this_repo_is_bounded(name, cap) -> None:
    """R5, its caps D1's: one changed definition in a shared script picks at most its measured
    count on this checkout, `ALWAYS` included (the intent's before: 42, 57, 24, 29, 63, 68). This
    file names each one as this test's own data, so it picks itself, and isn't counted.
    `_resolve_trunk`'s rose by one with 355's `tests/test_machine.py`, which calls the factory's
    `cmd_gate` and `cmd_accept`, names `sdlc.py` defines too. 373 R3 added `command_parts`,
    `evidence.py`'s leaf, measured as built, below `evidence_problems`' cap. `cmd_ready`'s and
    `folder_ignores`' rose by one with 377's `tests/test_guard.py`, which starts `guard.py` as a
    process and names `status` and `vet` in the commands it hands the guard. `evidence_problems`'
    and `_resolve_trunk`'s rose by one with 388's `tests/test_git_reads.py`, which calls
    `cmd_verdicts` directly, a caller of both."""
    picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
    assert len(picked) <= cap, sorted(picked)


# A module function listing the folder it is passed (373 R7).
F_MD = 'def _f(d):\n    return list(d.glob("*.md"))\n\n\n'
WIDE_LISTERS = {
    # Each lists `skills/ship/SKILL.md` through a part, a tuple or a listing it can't fully read.
    "tests/test_list_part.py": (
        HEAD + 'def test_it(name):\n    assert list((ROOT / "skills" / name).glob("*.md"))\n'
    ),
    "tests/test_list_tuple.py": (
        HEAD + 'def test_it():\n    for d in (ROOT / "skills", ROOT / "docs"):\n'
        '        assert list(d.rglob("*.md"))\n'
    ),
    "tests/test_list_listed.py": (
        HEAD + 'def test_it():\n    for d in (ROOT / "skills").iterdir():\n'
        '        assert list(d.glob("*.md"))\n'
    ),
    "tests/test_list_sorted.py": (
        HEAD + 'def test_it():\n    for d in sorted((ROOT / "skills").iterdir()):\n'
        '        assert list(d.glob("*.md"))\n'
    ),
    # Round 2: a function's parameter passed a local, a loop's name or an alias of `ROOT`.
    "tests/test_list_passed_local.py": (
        HEAD + 'def _all(d):\n    return list(d.rglob("*.md"))\n\n\n'
        'def test_it():\n    d = ROOT / "skills"\n    assert _all(d)\n'
    ),
    "tests/test_list_passed_loop.py": (
        HEAD + 'def _md(d):\n    return list(d.glob("*.md"))\n\n\n'
        'def test_it():\n    for d in (ROOT / "skills").iterdir():\n        assert _md(d)\n'
    ),
    "tests/test_list_passed_alias.py": (
        HEAD + 'def _all(r):\n    return list(r.rglob("*.md"))\n\n\n'
        "def test_it():\n    r = ROOT\n    assert _all(r)\n"
    ),
    # 373 R7: a passed value whose names only the caller can read.
    "tests/test_list_passed_local_loop.py": (
        HEAD + F_MD + 'def test_it():\n    base = ROOT / "skills"\n'
        "    for d in base.iterdir():\n        assert _f(d)\n"
    ),
    "tests/test_list_passed_joined_local.py": (
        HEAD + F_MD + 'def test_it():\n    base = ROOT / "skills"\n    d = base / "ship"\n'
        "    assert _f(d)\n"
    ),
    "tests/test_list_passed_expression.py": (
        HEAD + F_MD + 'def test_it():\n    base = ROOT / "skills"\n    assert _f(base / "ship")\n'
    ),
    "tests/test_list_passed_alias_joined.py": (
        HEAD + F_MD + 'def test_it():\n    r = ROOT\n    assert _f(r / "skills" / "ship")\n'
    ),
    # Round 1's review: a name the passed value reads that is also the callee's parameter.
    "tests/test_list_passed_same_name.py": (
        HEAD + F_MD + 'def test_it():\n    d = ROOT / "skills"\n    assert _f(d / "ship")\n'
    ),
    "tests/test_list_passed_same_keyword.py": (
        HEAD + F_MD + 'def test_it():\n    d = ROOT / "skills"\n    assert _f(d=d / "ship")\n'
    ),
    "tests/test_list_passed_through.py": (
        HEAD + F_MD + 'def _g(d):\n    return _f(d / "ship")\n\n\n'
        'def test_it():\n    assert _g(ROOT / "skills")\n'
    ),
}


def test_a_listing_it_cant_read_fully_widens(repo) -> None:
    """Round 1: a folder part it can't read is any folders under the ones before it, a tuple of
    folders is each of them, and a name a listing binds is any folder under the listed one. 373
    R7: a value passed to a module function is read with the caller's names, so each passed
    shape lists the file, whatever names its folder."""
    for rel, text in WIDE_LISTERS.items():
        _write(repo, rel, text)
    _write(repo, "skills/ship/SKILL.md", "# Ship\n")
    picked = set(_picked(repo, "skills/ship/SKILL.md"))
    assert set(WIDE_LISTERS) <= picked, set(WIDE_LISTERS) - picked
    # 373 R7: each passed shape is read as a listing, not only by the folder's name `ship`.
    shared = rounds.shared_assigned(repo)
    passed = [rel for rel in WIDE_LISTERS if rel.startswith("tests/test_list_passed_")]
    unread = [rel for rel in passed
              if not rounds.lists(WIDE_LISTERS[rel], "skills/ship/SKILL.md", shared)]  # fmt: skip
    assert not unread, unread


HELPED = {
    "tests/list_help.py": 'def md(d):\n    return list(d.glob("*.md"))\n',
    "tests/start_help.py": (
        "import subprocess\nimport sys\n\n\ndef go(script):\n"
        "    subprocess.run([sys.executable, script])\n"
    ),
    "tests/test_md_helper.py": (
        HEAD + "from list_help import md\n\n\n"
        'def test_it():\n    assert md(ROOT / "skills" / "ship")\n'
    ),
    "tests/test_md_docs.py": (
        HEAD + 'from list_help import md\n\n\ndef test_it():\n    assert md(ROOT / "docs")\n'
    ),
    "tests/test_go_helper.py": (
        'import start_help\n\n\ndef test_it():\n    start_help.go("scripts/app.py")\n'
    ),
}


def test_a_helper_parameter_is_read_from_its_callers(repo) -> None:
    """373 R5: a tests' helper's function reads its parameters as what the test files' calls pass
    it, imported by name or through its module: `md(ROOT / "skills" / "ship")` lists the skill's
    files, and `start_help.go("scripts/app.py")` starts a script."""
    _commit(repo, HELPED)
    _write(repo, "skills/ship/SKILL.md", "# Ship\n")
    assert "md" in rounds.helper_listers(repo, "skills/ship/SKILL.md")
    assert "tests/test_md_helper.py" in _picked(repo, "skills/ship/SKILL.md")
    _write(repo, "docs/guide.md", "# Guide, again\n")
    assert "tests/test_md_docs.py" in _picked(repo, "docs/guide.md"), "by the helper alone"
    assert "go" in rounds.runners(repo)[0]
    assert rounds.starts_script(HELPED["tests/test_go_helper.py"], rounds.runners(repo))


SHARED_READERS = {
    # Each reads `plugins/factory/README.md`, by its parent folder's name, its path, or a module's
    # own folder: it runs for that file.
    "tests/test_factory_join.py": (
        HEAD + "def test_it():\n"
        '    assert (ROOT / "plugins" / "factory" / "README.md").read_text()\n'
    ),
    "tests/test_factory_path.py": 'DOC = "plugins/factory/README.md"\n',
    "tests/test_factory_suffix.py": (
        HEAD + 'def test_it():\n    assert (ROOT / "plugins" / "factory/README.md").read_text()\n'
    ),
    "tests/test_via_readme_helper.py": (
        "from readme_help import factory_readme\n\n\ndef test_it():\n    assert factory_readme()\n"
    ),
    "tests/test_factory_module.py": (
        "from pathlib import Path\n\nimport app\n\n\n"
        'def test_it():\n    assert (Path(app.__file__).parent / "README.md").read_text()\n'
    ),
}
NOT_SHARED_READERS = {
    # Each says `README.md`, but of a scratch folder or of the checkout's root.
    "tests/test_scratch_readme.py": (
        'def test_it(tmp_path):\n    (tmp_path / "README.md").write_text("x")\n'
    ),
    "tests/test_root_readme.py": (
        HEAD + 'def test_it():\n    assert (ROOT / "README.md").read_text()\n'
    ),
}


def test_a_shared_file_name_matches_by_its_path(repo) -> None:
    """373 R4: a file name another tracked path shares picks a test by its path alone: a string
    constant naming its parent folder or ending in `<parent>/<name>`, the name joined onto a
    module's own folder, or a tests' helper's function reading it so, which the test calls;
    never `tmp_path / "README.md"` or the root's `README.md`."""
    helper = HEAD + (
        "def factory_readme():\n"
        '    return (ROOT / "plugins" / "factory" / "README.md").read_text()\n'
    )
    _commit(repo, {"README.md": "# App\n", "plugins/factory/README.md": "# Factory\n",
                   "tests/readme_help.py": helper,
                   **SHARED_READERS, **NOT_SHARED_READERS})  # fmt: skip
    _write(repo, "plugins/factory/README.md", "# Factory, again\n")
    picked = set(_picked(repo, "plugins/factory/README.md"))
    assert set(SHARED_READERS) <= picked, set(SHARED_READERS) - picked
    assert not set(NOT_SHARED_READERS) & picked, set(NOT_SHARED_READERS) & picked
    _write(repo, "README.md", "# App, again\n")
    picked = set(_picked(repo, "README.md"))
    assert {"tests/test_root_readme.py", "tests/test_scratch_readme.py"} <= picked, "top level"


# `plugins/factory/README.md`'s pick on this checkout, measured as built (373 R4; 53 before).
FACTORY_README_CAP = 36


def test_the_factory_readme_picks_its_readers() -> None:
    """373 R4: the factory's README picks the tests reading it, and no longer every test naming
    the core `README.md`."""
    picked = rounds.select(ROOT, ["plugins/factory/README.md"], "HEAD")
    assert {"tests/test_factory_docs.py", "tests/test_factory_depth.py"} <= set(picked)
    assert len(picked) <= FACTORY_README_CAP, len(picked)


def test_a_joined_overflow_still_names_a_script() -> None:
    """373 R8: past `_joined()`'s guard, `_strings()` keeps a `--script` marker, which names a
    script, and `_folders()` a `**`, which is any folder, so an overflow never loses either."""
    roots = [ast.Constant(f"r{i}") for i in range(300)]
    script = ast.parse('ROOT / "scripts" / "app.py"', mode="eval").body
    strings = rounds._strings(script, {"ROOT": roots})
    assert any(rounds._names_script(s) for s in strings), sorted(strings)[:5]
    folder = ast.parse('ROOT / "skills" / "ship"', mode="eval").body
    folders = rounds._folders(folder, {"ROOT": roots})
    assert "**" in folders, sorted(folders)[:5]
    assert any(rounds._listed("skills/ship/SKILL.md", f, "*.md") for f in folders)
    many = "".join(f'ROOT = "r{i}"\n' for i in range(300))
    reader = many + '\n\ndef test_it():\n    assert (ROOT / "scripts" / "app.py").read_text()\n'
    assert rounds.reads_source(reader, ["scripts/unnamed.py"], {}), "the marker names any script"


def test_a_guide_edit_on_this_repo_runs_the_feature_map() -> None:
    """Round 1: `test_feature_map.py` reads `guide/review.md` through `_prose_files(root)`, which
    `_prose(ROOT)` passes the checkout, so an edit to it runs that test."""
    assert "tests/test_feature_map.py" in rounds.select(ROOT, ["guide/review.md"], "HEAD")


def test_a_factory_script_scan_runs_on_its_change() -> None:
    """Round 1: the tests reading every factory script through a listing run on a change to one,
    code or comment: `test_factory_agent.py` (`FACTORY_PY.parent.glob`) for `parking.py`, and
    `test_evidence_record.py` (`SCRIPTS.glob`) for `factory.py`."""
    tests, shared = rounds._tests(ROOT), rounds.shared_assigned(ROOT)
    parking = "plugins/factory/scripts/parking.py"
    assert rounds.reads_source(tests["tests/test_factory_agent.py"], [parking], shared)
    assert rounds.reads_source(tests["tests/test_evidence_record.py"], [FACTORY_SCRIPT], shared)
    picked = rounds.select_names(ROOT, set(), prose={"park_text"}, files=[parking])
    assert "tests/test_factory_agent.py" in picked


LANDING_TESTS = ("tests/test_train.py", "tests/test_land.py", "tests/test_archive.py",
                 "tests/test_factory_loop.py", "tests/test_autopilot.py")  # fmt: skip


def test_a_reference_edit_on_this_repo_is_bounded() -> None:
    """348 R4: a `docs/REFERENCE.md` edit picks only `ALWAYS`, the files naming it, and those
    listing it; none of the landing tests unless it names `REFERENCE.md`."""
    path = "docs/REFERENCE.md"
    tests = rounds._tests(ROOT)
    shared = rounds.shared_assigned(ROOT)
    picked = rounds.select(ROOT, [path], "HEAD")
    for test in picked:
        text = tests[test]
        assert (
            test in rounds.ALWAYS or rounds._names(text, path)
            or rounds._names(text, "REFERENCE.md") or rounds.lists(text, path, shared)
        ), test  # fmt: skip
    for test in LANDING_TESTS:
        assert test not in picked or "REFERENCE.md" in tests[test], test


def test_this_repos_bound_modules() -> None:
    """348 R5: the modules this repo's loaders bind; `board.py`, loaded lazily, and the trackers,
    loaded through an f-string, are not."""
    core = {"retro", "closing", "updates", "ci_reading", "upstream", "metrics",
            "factory_records", "indicators"}  # fmt: skip
    factory = {"evidence", "landing", "run_state", "parking", "holding", "autopilot"}
    assert rounds.bound_modules(ROOT) == {
        *(f"scripts/{m}.py" for m in core),
        *(f"plugins/factory/scripts/{m}.py" for m in factory),
    }


def _starters(script: str, names: set[str]) -> bool:
    """`select()`'s rule (e) for a change to `names` in `script` alone, read with no git call."""
    bound = script in rounds.bound_modules(ROOT)
    return not rounds._entry_known(ROOT / script, names, bound)


def test_a_retro_leaf_skips_the_landing_tests() -> None:
    """348 R6: a `retro.py` definition no command reaches within `CALLER_DEPTH` (`_spec_band`)
    picks neither landing test; one `cmd_retro` reads (`_lean_out`) still picks them."""
    leaf = {"_spec_band"}
    picked = rounds.select_names(ROOT, leaf, starters=_starters("scripts/retro.py", leaf))
    assert not {"tests/test_train.py", "tests/test_land.py"} & set(picked), picked
    reader = {"_lean_out"}
    picked = rounds.select_names(ROOT, reader, starters=_starters("scripts/retro.py", reader))
    assert {"tests/test_train.py", "tests/test_land.py"} <= set(picked)


EVIDENCE_SCRIPT = "plugins/factory/scripts/evidence.py"


def test_an_evidence_leaf_picks_the_evidence_readers() -> None:
    """373 R2: a `command_parts()` change picks `test_evidence_record.py`, and no test but
    `ALWAYS` and those naming or reading in code a definition its bounded reach holds: no hub's
    readers, and, `evidence.py` being bound, no process-starting test for its own sake."""
    names = {"command_parts"}
    starters = _starters(EVIDENCE_SCRIPT, names)
    assert starters is False
    picked = rounds.select_names(ROOT, names, starters=starters)
    assert "tests/test_evidence_record.py" in picked
    tests, bounded = rounds._tests(ROOT), rounds.reach(ROOT, names)
    for test in picked:
        text = tests[test]
        assert (
            test in rounds.ALWAYS
            or set(rounds.WORD_RE.findall(text)) & names
            or rounds.code_names(text) & bounded
        ), test


def test_this_repos_scripts_read_no_docstring() -> None:
    """348 R11: no script or helper here reads a live docstring, so prose-only edits narrow."""
    assert not rounds.reads_live_doc(ROOT)


FACTORY_SCRIPT = "plugins/factory/scripts/factory.py"
# 348 R12: a prose-only edit to `cmd_verdicts` picks at most this many files, `ALWAYS` included
# and this file not counted (327 measured 51 of 73 for it as a code change). The spec's 20 is
# below what R9 picks here, 27, measured as built (D1): the tests reading a docstring or source,
# and since round 1 those reading the scripts through a folder listing (`reads_source()`). 373's
# R8 made it 28: `test_resolve.py` reads a path whose strings pass `_joined()`'s guard, which now
# reads as any script rather than none (a default in 373's decisions, the spec's cap being 27).
# 385 made it 29: `test_git_reads.py` reads every factory script's source, by a folder listing,
# for its checks that each child process, lock and wait empties the memo.
PROSE_CAP = 29


def test_a_docstring_edit_on_this_repo_is_bounded() -> None:
    """348 R12: a prose-only change to `factory.py`'s `cmd_verdicts` picks at most `PROSE_CAP`
    test files: `ALWAYS`, the tests naming it, and those reading docstrings or its source."""
    picked = rounds.select_names(
        ROOT, set(), prose={"cmd_verdicts"}, files=[FACTORY_SCRIPT], scripts=[FACTORY_SCRIPT]
    )
    picked = set(picked) - {"tests/test_round_tests.py"}
    assert set(rounds.ALWAYS) <= picked and "tests/test_factory_loop.py" in picked
    assert len(picked) <= PROSE_CAP, sorted(picked)


def test_select_names_runs_no_process(monkeypatch) -> None:
    """R8, and 348 R12: picking for a set of names, or prose-only ones, runs no process, git
    included."""

    def refuse(*_, **__):
        raise AssertionError("select_names ran a process")

    monkeypatch.setattr(rounds.subprocess, "run", refuse)
    assert rounds.select_names(ROOT, {"queue_order"})
    assert rounds.select_names(ROOT, set(), prose={"cmd_verdicts"}, files=[FACTORY_SCRIPT])


def test_a_second_selection_parses_nothing(monkeypatch) -> None:
    """373 R12: a whole-checkout selection is parsed once per process: a second one for the same
    names, on the same texts, calls neither `ast.parse` nor `symtable.symtable`, and returns the
    first one's list."""
    first = rounds.select_names(ROOT, {"queue_order"})
    calls = []
    parse, table = rounds.ast.parse, rounds.symtable.symtable

    def counted_parse(*args, **kwargs):
        calls.append("parse")
        return parse(*args, **kwargs)

    def counted_table(*args, **kwargs):
        calls.append("symtable")
        return table(*args, **kwargs)

    monkeypatch.setattr(rounds.ast, "parse", counted_parse)
    monkeypatch.setattr(rounds.symtable, "symtable", counted_table)
    assert rounds.select_names(ROOT, {"queue_order"}) == first
    assert not calls, calls


def test_the_cache_follows_an_edited_file(repo) -> None:
    """373 R13: the cache is keyed on the texts read, never a path or a time, so a test file
    rewritten to the same length within the same second is read anew."""
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    assert "tests/test_caller.py" in rounds.select_names(repo, {"helper"})
    path = repo / "tests" / "test_caller.py"
    before = path.read_text(encoding="utf-8")
    after = before.replace("caller", "callee")
    assert len(after) == len(before)
    path.write_text(after, encoding="utf-8", newline="\n")
    assert "tests/test_caller.py" not in rounds.select_names(repo, {"helper"})


def test_the_docstring_states_the_bounded_rules() -> None:
    """R9: the module docstring names the bounds and the narrowed rules; the bounds are ints of
    at least 1."""
    doc = rounds.__doc__
    assert all(word in doc for word in ("CALLER_DEPTH", "HUB_READERS", "argv", "main()"))
    assert all(word in doc for word in ("prose-only", "bound_modules", "glob")), "348 R14"
    for bound in (rounds.CALLER_DEPTH, rounds.HUB_READERS):
        assert type(bound) is int and bound >= 1


# ---------------------------------------------------------------- the corpus script (373)


CORPUS_SCRIPT = ROOT / ".sdlc" / "round-corpus.py"
_corpus_spec = importlib.util.spec_from_file_location("sdlc_round_corpus_test", CORPUS_SCRIPT)
corpus = importlib.util.module_from_spec(_corpus_spec)
_corpus_spec.loader.exec_module(corpus)


def _attempt(k: int, verdict: str, *tail: str) -> str:
    """One attempt as `factory.py`'s `_gate_step()` writes it."""
    lines = "".join(f"    {line}\n" for line in tail) or "    (no output)\n"
    return (
        f"## Attempt {k}\n\nVerdict: {verdict}\nCommand: ./round-check.sh\nScope: round\n"
        f"Build: 0123abcd\nExit: {0 if verdict == 'PASS' else 1}\nPython: python\n"
        f"Seconds: 1.0\nWaited: 0.0\nTree: unchanged\n\nLast 80 lines of its output:\n\n{lines}"
    )


def _record(*attempts: str) -> str:
    verdict = "FAIL" if "Verdict: FAIL" in attempts[-1] else "PASS"
    return f"GATE: {verdict}\n" + "\n".join(attempts)


def test_the_corpus_is_read_from_gate_records(repo, monkeypatch, capsys) -> None:
    """373 R9: each `Close` commit's first parent is read for its gate records, and a FAIL attempt
    naming a test file, even behind a later PASS, is a case with the definitions the landed diff
    touched; a PASS-only record, a FAIL naming no test file and a file `tests/` no longer holds
    give none; and nothing but `git` runs."""
    _git(repo, "checkout", "-q", "main")
    folder = ".sdlc/work/400-thing/build"
    _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    _commit(repo, {
        f"{folder}/round-1.gate.md": _record(
            _attempt(1, "FAIL", "FAILED tests/test_helper.py::test_it - assert 0",
                     "FAILED tests/test_gone.py::test_it"),
            _attempt(2, "PASS", "3 passed"),
        ),
        f"{folder}/round-2.gate.md": _record(_attempt(1, "PASS", "tests/test_other.py passed")),
        f"{folder}/land-1.gate.md": _record(_attempt(1, "FAIL", "ruff: 1 error")),
    })  # fmt: skip
    _git(repo, "rm", "-q", "-r", ".sdlc/work/400-thing")
    _git(repo, "commit", "-q", "-m", "Close 400-thing")
    real = subprocess.run

    def git_only(argv, *args, **kwargs):
        assert argv[0] == "git", argv
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(corpus.subprocess, "run", git_only)
    monkeypatch.chdir(repo)
    assert corpus.main(["--since", "400"]) == 0
    out, err = capsys.readouterr()
    assert json.loads(out) == {"since": 400, "cases": [["400", ["helper"], "tests/test_helper.py"]]}
    assert "dropped 1: test file gone" in err
    assert corpus.main(["--since", "401"]) == 0
    assert json.loads(capsys.readouterr().out) == {"since": 401, "cases": []}


def test_the_corpus_reads_land_records_and_drops_gone_definitions(
    repo, monkeypatch, capsys
) -> None:
    """373 R9: a land gate's failed attempt is a case as a round's is, and a case whose every
    touched definition the checkout no longer defines is dropped and counted on stderr."""
    _git(repo, "checkout", "-q", "main")
    _edit(repo, "    return os.sep\n", "    return os.linesep\n")
    land = _record(_attempt(1, "FAIL", "FAILED tests/test_other.py::test_it"))
    _commit(repo, {".sdlc/work/401-land/build/land-1.gate.md": land})
    _git(repo, "rm", "-q", "-r", ".sdlc/work/401-land")
    _git(repo, "commit", "-q", "-m", "Close 401-land")
    app = (repo / "scripts" / "app.py").read_text(encoding="utf-8")
    round_record = _record(_attempt(1, "FAIL", "FAILED tests/test_helper.py::test_it"))
    _commit(repo, {"scripts/app.py": app + "\n\ndef gone():\n    return 1\n",
                   ".sdlc/work/402-gone/build/round-1.gate.md": round_record})  # fmt: skip
    _git(repo, "rm", "-q", "-r", ".sdlc/work/402-gone")
    _git(repo, "commit", "-q", "-m", "Close 402-gone")
    _commit(repo, {"scripts/app.py": app})
    monkeypatch.chdir(repo)
    assert corpus.main(["--since", "401"]) == 0
    out, err = capsys.readouterr()
    assert json.loads(out) == {"since": 401, "cases": [["401", ["other"], "tests/test_other.py"]]}
    assert "dropped 1: definitions gone" in err


def test_the_corpus_reads_gate_records_as_the_factory_does(tmp_path) -> None:
    """373 R11: the corpus's split of a gate record (FAIL, FAIL, PASS) gives the verdicts and
    tails `factory.py`'s `read_gate_file()` gives."""
    spec = importlib.util.spec_from_file_location(
        "factory_for_corpus_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    text = _record(
        _attempt(1, "FAIL", "FAILED tests/test_a.py::test_x", "    indented in the output"),
        _attempt(2, "FAIL"),
        _attempt(3, "PASS", "## Attempt 9 in the output", "Verdict: FAIL in the output"),
    )
    path = tmp_path / "round-1.gate.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    theirs = [(a["verdict"], a["tail"]) for a in factory.read_gate_file(path)["attempts"]]
    ours = [(a["verdict"], a["tail"]) for a in corpus.attempts(text)]
    assert ours == theirs and [v for v, _ in ours] == ["FAIL", "FAIL", "PASS"]
    assert corpus.failing_files(text) == {"tests/test_a.py"}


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
        "uv run --quiet --group dev pytest -q -n 3 --dist worksteal "
        "tests/test_a.py tests/test_b.py",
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
        "uv run --quiet --group dev pytest -q -n 2 --dist worksteal "
        "tests/test_a.py tests/test_b.py",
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
