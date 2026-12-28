"""657: a round runs only the tests its changed paths reach, by the map `tests/impact_map.py
build` writes (`tests/impact_gate.py`); nothing narrows without a map it may trust, and only a
round reads one."""

from __future__ import annotations

import datetime as dt
import functools
import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path
from types import SimpleNamespace

import impact_gate
import impact_map
import pytest
import static_gate

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "tests"
# A small file of plain tests the child runs collect, none of which a round's 445 rule leaves out.
TARGET = "tests/test_failed_gate.py"
RETRO = "tests/test_retro.py"
LEFT = ("PYTEST_", "SDLC_CHANGED", "SDLC_FORK", "SDLC_FAILED_IDS", "SDLC_RED_GATE",
        "SDLC_RED_ATTEMPT", impact_gate.MAP_ENV)  # fmt: skip


def _stamp(at: dt.datetime | None = None) -> str:
    return (at or impact_gate.now()).strftime(impact_gate.STAMP)


def _map(tests: dict[str, list[str]], files: list[str], commit: str = "a" * 40,
         built: str | None = None, whole: tuple[str, ...] = ()) -> dict:  # fmt: skip
    """A map of `files` whose tests read the paths `tests` gives them."""
    index = {f: i for i, f in enumerate(files)}
    return {
        "version": impact_gate.VERSION,
        "commit": commit,
        "built": built or _stamp(),
        "files": files,
        "tests": {
            t: {"reads": [index[p] for p in reads], "seconds": 1.0, "whole": t in whole}
            for t, reads in tests.items()
        },
    }


def _write(path: Path, data: object) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8",
                    newline="\n")  # fmt: skip
    return path


def _item(nodeid: str) -> SimpleNamespace:
    return SimpleNamespace(nodeid=nodeid)


def _pytest(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """A real pytest in this checkout, in a process of its own, with none of the round's or the
    bisect's variables but those `env` gives."""
    base = {k: v for k, v in os.environ.items() if not k.startswith(LEFT)}
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *args],
        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip


def _collected(*args: str, env: dict[str, str] | None = None) -> list[str]:
    """The ids a `pytest --co -q` collects, in order; none on pytest's exit 5."""
    run = _pytest("--co", "-q", *args, env=env)
    assert run.returncode in (0, 5), run.stdout[-500:] + run.stderr[-500:]
    return [line for line in run.stdout.splitlines() if "::" in line]


@functools.cache
def _ids(path: str) -> tuple[str, ...]:
    return tuple(_collected(path))


# R1


def test_a_round_keeps_only_the_tests_the_changed_paths_reach(tmp_path: Path) -> None:
    """R1: a test the map holds is kept when one of its reads changed, its own file included,
    and cut when none did; a real `pytest --round` collects the same, reporting the cut as
    deselected, and with no map collects what it does today."""
    reached, unreached, unmapped = "tests/x.py::test_in", "tests/x.py::test_out", "tests/y.py::t"
    files = ["README.md", "docs/REFERENCE.md", "tests/x.py", "tests/y.py"]
    m = _map({reached: ["tests/x.py", "docs/REFERENCE.md"], unreached: ["tests/x.py"]}, files)
    items = [_item(reached), _item(unreached), _item(unmapped)]
    assert impact_gate.narrow(items, m, ["docs/REFERENCE.md"]) == ([items[0], items[2]],
                                                                   [items[1]])  # fmt: skip
    assert impact_gate.narrow(items, m, ["tests/x.py"]) == (items, []), "its own file reaches it"
    ids = list(_ids(TARGET))
    first, last = ids[0], ids[-1]
    held = {first: [TARGET, "docs/REFERENCE.md"], **{i: [TARGET] for i in ids[1:-1]}}
    path = _write(tmp_path / "map.json", _map(held, ["README.md", "docs/REFERENCE.md", TARGET]))
    env = {impact_gate.MAP_ENV: str(path), "SDLC_CHANGED": "docs/REFERENCE.md"}
    run = _pytest("--co", "-q", "--round", TARGET, env=env)
    assert [x for x in run.stdout.splitlines() if "::" in x] == [first, last], run.stdout[-800:]
    assert f"({len(ids) - 2} deselected)" in run.stdout, run.stdout[-300:]
    assert _collected("--round", TARGET, env=env | {"SDLC_CHANGED": "README.md"}) == [last]
    assert _collected("--round", TARGET, env=env | {impact_gate.MAP_ENV: ""}) == ids


# R2


@pytest.mark.parametrize("kind", ["unmapped", "static", "always", "whole"])
def test_tests_the_map_cannot_place_always_run(kind: str) -> None:
    """R2: a test the map has no record of, a static test, a test of an `ALWAYS_FILES` file and a
    test the map flags `whole` are kept when nothing they read changed; a plain test beside them
    is cut."""
    case = {
        "unmapped": "tests/test_new.py::test_new",
        "static": static_gate.STATIC[0],
        "always": "tests/test_defaults.py::test_shape",
        "whole": "tests/test_wide.py::test_wide",
    }[kind]
    plain = "tests/test_plain.py::test_plain"
    own = impact_gate.file_of(case)
    held = {plain: ["tests/test_plain.py"]} | ({} if kind == "unmapped" else {case: [own]})
    m = _map(held, ["README.md", "tests/test_plain.py", own], whole=(case,))
    kept, cut = impact_gate.narrow([_item(case), _item(plain)], m, ["README.md"])
    assert [i.nodeid for i in kept] == [case] and [i.nodeid for i in cut] == [plain]


def test_every_always_file_and_reaching_path_exists() -> None:
    """R2, R3: `ALWAYS_FILES` and `REACHES_ALL` name no path the repo no longer has."""
    named = (*impact_gate.ALWAYS_FILES, *impact_gate.REACHES_ALL)
    assert [p for p in named if not (ROOT / p).is_file()] == []


# R3


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout.strip()  # fmt: skip


@pytest.fixture
def scratch(tmp_path: Path) -> SimpleNamespace:
    """A repo with one commit, a usable map of it in its git common dir, and the round's
    variables a factory round gives it, the map found as `MAP_ENV` unset finds it."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _write(repo / "README.md", "x\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "first")
    head = _git(repo, "rev-parse", "HEAD")
    files = ["README.md", "tests/test_x.py", *impact_gate.REACHES_ALL]
    m = _map({"tests/test_x.py::test_x": ["tests/test_x.py"]}, files, commit=head)
    env = {k: v for k, v in os.environ.items() if k != impact_gate.MAP_ENV}
    env |= {"SDLC_CHANGED": "README.md", "SDLC_FORK": head}
    return SimpleNamespace(repo=repo, head=head, m=m, env=env,
                           path=repo / ".git" / impact_gate.MAP_FILE)  # fmt: skip


def _orphan(repo: Path) -> str:
    """A commit with no parent: an ancestor of nothing in the repo."""
    tree = _git(repo, "rev-parse", "HEAD^{tree}")
    return _git(repo, "commit-tree", "-m", "orphan", tree)


CASES = {
    "no map": lambda s: s.path.unlink(),
    "bad JSON": lambda s: _write(s.path, "{not json"),
    "a wrong version": lambda s: _write(s.path, s.m | {"version": impact_gate.VERSION + 1}),
    "a malformed shape": lambda s: _write(
        s.path, s.m | {"tests": {"t": {"reads": [999], "seconds": 1, "whole": False}}}
    ),  # fmt: skip
    "a commit no ancestor of the fork": lambda s: _write(s.path, s.m | {"commit": _orphan(s.repo)}),
    "no fork": lambda s: s.env.pop("SDLC_FORK"),
    "an old map": lambda s: _write(
        s.path,
        s.m | {"built": _stamp(impact_gate.now() - impact_gate.MAX_AGE - dt.timedelta(minutes=1))},
    ),  # fmt: skip
    "a time that won't read": lambda s: _write(s.path, s.m | {"built": "yesterday"}),
    "a time in the future": lambda s: _write(
        s.path, s.m | {"built": _stamp(impact_gate.now() + dt.timedelta(hours=1))}
    ),  # fmt: skip
    "no SDLC_CHANGED": lambda s: s.env.pop("SDLC_CHANGED"),
    "a path the map doesn't know": lambda s: s.env.update(SDLC_CHANGED="README.md\nnew.md"),
    **{
        f"{path} changed": (lambda p: lambda s: s.env.update(SDLC_CHANGED=f"README.md\n{p}"))(path)
        for path in impact_gate.REACHES_ALL
    },
}


@pytest.mark.parametrize("case", CASES)
def test_nothing_narrows_when(scratch: SimpleNamespace, case: str) -> None:
    """R3: with each of these, `ruling()` gives no map, says why, and the round keeps every test
    `round_gate.deselect()` kept; the same scratch repo, untouched, narrows."""
    _write(scratch.path, scratch.m)
    m, why = impact_gate.ruling(scratch.env, scratch.repo)
    assert m == scratch.m and not why, why
    CASES[case](scratch)
    m, why = impact_gate.ruling(scratch.env, scratch.repo)
    assert m is None and why, case


def test_every_gate_module_reaches_all() -> None:
    """R3: every `tests/` module `conftest.py` or `remote_gate.py` imports, and what those
    import, is in `REACHES_ALL`, so a round that changes how the gate selects narrows nothing."""
    helpers = tuple(f"tests/{p.name}" for p in TESTS.glob("*.py"))
    for gate in ("tests/conftest.py", "tests/remote_gate.py"):
        found = {p for p in impact_map.loads(ROOT / gate, helpers) if p.startswith("tests/")}
        assert gate in impact_gate.REACHES_ALL
        assert sorted(found - set(impact_gate.REACHES_ALL)) == [], gate


# R4


@pytest.mark.parametrize("mode", ["plain", "failed", "static", "rest"])
def test_only_a_round_reads_the_map(tmp_path: Path, mode: str) -> None:
    """R4: with a usable map that would cut every test here, a plain run, `--failed`, `--static`
    and `--rest` each collect exactly what they collect with none."""
    ids = [*_ids(TARGET), *_ids(RETRO)]
    held = {i: [impact_gate.file_of(i)] for i in ids}
    path = _write(tmp_path / "map.json", _map(held, ["README.md", TARGET, RETRO]))
    told = {impact_gate.MAP_ENV: str(path), "SDLC_CHANGED": "README.md"}
    assert impact_gate.ruling(told, ROOT)[0] is not None, "the map would narrow a round"
    args, extra = {
        "plain": ([TARGET, RETRO], {}),
        "failed": (["--failed", TARGET, RETRO], {"SDLC_FAILED_IDS": ids[0]}),
        "static": (["--static"], {}),
        "rest": (["--rest", TARGET, RETRO], {}),
    }[mode]
    with_map = _collected(*args, env=told | extra)
    assert with_map, "the mode collects something"
    assert with_map == _collected(*args, env=told | extra | {impact_gate.MAP_ENV: ""})


# R5


def test_a_test_sees_no_map() -> None:
    """R5: inside a test, `SDLC_IMPACT_MAP` is empty, which is no map, so a `pytest --round` the
    test starts never reads this machine's."""
    assert os.environ.get(impact_gate.MAP_ENV) == ""
    assert impact_gate.where(os.environ, ROOT)[0] is None


# R6


@pytest.mark.parametrize("workers", [[], ["-n", "2"]], ids=["one process", "xdist"])
def test_a_round_narrowed_to_nothing_passes(tmp_path: Path, workers: list[str]) -> None:
    """R6: a `--round` whose map cut every test exits 0, under xdist too; an empty `--round` the
    map didn't empty still exits 5."""
    held = {i: [TARGET] for i in _ids(TARGET)}
    path = _write(tmp_path / "map.json", _map(held, ["README.md", TARGET]))
    env = {impact_gate.MAP_ENV: str(path), "SDLC_CHANGED": "README.md"}
    run = _pytest("-q", "--round", *workers, TARGET, env=env)
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
    run = _pytest("-q", "--round", *workers, "-k", "no_test_has_this_name", TARGET,
                  env=env | {"SDLC_CHANGED": TARGET})  # fmt: skip
    assert run.returncode == 5, run.stdout[-500:] + run.stderr[-500:]


# R7


@pytest.fixture
def checkout(tmp_path: Path) -> SimpleNamespace:
    """A repo whose `main` holds a test file, its helper and what they read, checked out on a
    branch a commit ahead of `main`."""
    repo = tmp_path / "repo"
    files = {
        "tests/test_x.py": "import helper\n\ndef test_a():\n    pass\n\ndef test_b():\n    pass\n",
        "tests/helper.py": "X = 1\n",
        "src/a.py": "A = 1\n",
        "data/b.txt": "b\n",
        "data/c.txt": "c\n",
        "README.md": "x\n",
    }
    for rel, text in files.items():
        _write(repo / rel, text)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")
    _git(repo, "checkout", "-q", "-b", "feature")
    _write(repo / "other.txt", "o\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "feature")
    return SimpleNamespace(repo=repo, base=base, map=repo / ".git" / impact_gate.MAP_FILE)


def _stand_in(seen: dict, code: int = 0):
    """A suite run standing in for the real one: it notes where it ran and leaves the logs a
    recorded run would, a child's hook log included; exit `code`."""

    def suite(clone: Path, logs: Path, tmp: str) -> int:
        seen.update(clone=clone, head=_git(clone, "rev-parse", "HEAD"), tmp=Path(tmp))
        _write(logs / "cover-1.json", {"tests/test_x.py::test_a": ["src/a.py"]})
        _write(logs / "seconds-1.json", {"tests/test_x.py::test_a": 0.5,
                                         "tests/test_x.py::test_b": 1.25})  # fmt: skip
        _write(logs / "hook-1.json", {
            "child": True,
            "reads": {"tests/test_x.py::test_b": ["src/__pycache__/a.cpython-312.pyc"],
                      "collect:tests/test_x.py": ["README.md"]},
            "lists": {"tests/test_x.py::test_b": ["data"]},
        })  # fmt: skip
        return code

    return suite


def test_the_builder_assembles_the_map(checkout: SimpleNamespace, capsys) -> None:
    """R7: the build clones the checkout into a temp folder at the tip of the base branch
    `sdlc.py config` resolves, runs the suite there, and writes the map into the git common dir:
    the base commit, the build's time, every tracked path, and each test's reads, seconds and
    `whole`; the temp folder is gone after."""
    seen: dict = {}
    at = dt.datetime(2026, 12, 28, 4, 46, tzinfo=dt.UTC)
    assert impact_map.base_branch(checkout.repo) == "main"
    assert impact_map.build(checkout.repo, suite=_stand_in(seen), at=at) == 0
    assert seen["head"] == checkout.base and seen["clone"] != checkout.repo
    assert not seen["tmp"].exists()
    m = json.loads(checkout.map.read_text(encoding="utf-8"))
    assert impact_gate.load(checkout.map) == m
    files = ["README.md", "data/b.txt", "data/c.txt", "src/a.py", "tests/helper.py",
             "tests/test_x.py"]  # fmt: skip
    assert (m["commit"], m["built"], m["files"]) == (checkout.base, "2026-12-28T04:46:00Z", files)
    reads = {t: {files[i] for i in r["reads"]} for t, r in m["tests"].items()}
    assert reads == {
        "tests/test_x.py::test_a": {"tests/test_x.py", "tests/helper.py", "src/a.py", "README.md"},
        "tests/test_x.py::test_b": {"tests/test_x.py", "tests/helper.py", "src/a.py", "README.md",
                                    "data/b.txt", "data/c.txt"},
    }  # fmt: skip
    assert [r["seconds"] for r in m["tests"].values()] == [0.5, 1.25]
    assert not any(r["whole"] for r in m["tests"].values())
    assert f"at main ({checkout.base[:12]}): 2 tests, 50% with reads in a child" in (
        capsys.readouterr().out
    )
    assert sorted(p.name for p in checkout.map.parent.glob("impact-map*")) == ["impact-map.json"]


def test_a_red_build_writes_nothing(checkout: SimpleNamespace, capsys) -> None:
    """R7: a red suite, or a failure before the write, writes nothing, leaves the map that was
    there, and removes the temp folder."""
    _write(checkout.map, "the old map\n")
    seen: dict = {}
    assert impact_map.build(checkout.repo, "main", suite=_stand_in(seen, 1)) == 1
    assert "wrote nothing" in capsys.readouterr().out
    assert checkout.map.read_text(encoding="utf-8") == "the old map\n"
    assert not seen["tmp"].exists()

    def broken(clone: Path, logs: Path, tmp: str) -> int:
        seen["tmp"] = Path(tmp)
        raise RuntimeError("the suite couldn't start")

    with pytest.raises(RuntimeError):
        impact_map.build(checkout.repo, "main", suite=broken)
    assert checkout.map.read_text(encoding="utf-8") == "the old map\n"
    assert not seen["tmp"].exists()
    assert sorted(p.name for p in checkout.map.parent.glob("impact-map*")) == ["impact-map.json"]


# R8, R9


def _recorded(tmp_path: Path, files: dict[str, str]) -> dict:
    """The map a recorded run of `files`' tests assembles, the hook and plugin installed as the
    build installs them, with no coverage; every module precompiled, so an import reads
    `__pycache__` alone."""
    tree = tmp_path / "tree"
    _write(tree / "pytest.ini", "[pytest]\ntestpaths = tests\n")
    for rel, text in files.items():
        _write(tree / rel, text)
    _git(tree, "init", "-q", "-b", "main")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "tree")
    subprocess.run([sys.executable, "-m", "compileall", "-q", str(tree / "tests")], check=True)
    hooks, logs = tmp_path / "hook", tmp_path / "logs"
    hooks.mkdir()
    logs.mkdir()
    env = impact_map.record_env(str(hooks), str(logs), str(tree))
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "sitecustomize", "-p", "no:cacheprovider",
         "-p", "no:xdist"],
        cwd=tree, env=env, capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip
    assert run.returncode == 0, run.stdout[-800:] + run.stderr[-800:]
    tracked = _git(tree, "ls-files").splitlines()
    recorded = impact_map.read_logs(logs)
    m = impact_map.assemble("a" * 40, _stamp(), tracked, impact_map.closures_of(tree, tracked),
                            recorded)  # fmt: skip
    m["child"] = sorted(recorded["child"])
    return m


def _reads(m: dict) -> dict[str, set[str]]:
    return {t: {m["files"][i] for i in r["reads"]} for t, r in m["tests"].items()}


def test_import_time_reads_reach_every_importer(tmp_path: Path) -> None:
    """R8: what a test module reads as it is collected reaches every test of it; a helper two
    modules import reaches both, though only the first import reads it; a module imported by name
    alone reaches its importer through the `__pycache__` read the hook credits to its source; and
    a Python child's reads reach the test that started it."""
    m = _recorded(tmp_path, {
        "tests/helper.py": "X = 1\n",
        "tests/dyn_helper.py": "Y = 2\n",
        "tests/data.txt": "data\n",
        "tests/late.txt": "late\n",
        "tests/child.txt": "child\n",
        "tests/test_a.py": (
            "import importlib\nfrom pathlib import Path\n\nimport helper\n\n"
            "DATA = (Path(__file__).parent / 'data.txt').read_text()\n"
            "DYN = importlib.import_module('dyn_' + 'helper')\n\n"
            "def test_a1():\n    assert helper.X == 1\n\n"
            "def test_a2():\n    pass\n"
        ),
        "tests/test_b.py": (
            "import subprocess\nimport sys\nfrom pathlib import Path\n\nimport helper\n\n"
            "def test_b():\n    (Path(__file__).parent / 'late.txt').read_text()\n\n"
            "def test_child():\n"
            "    subprocess.run([sys.executable, '-c', \"open('tests/child.txt').read()\"],\n"
            "                   check=True)\n"
        ),
    })  # fmt: skip
    reads = _reads(m)
    module_a = {"tests/test_a.py", "tests/helper.py", "tests/data.txt", "tests/dyn_helper.py"}
    assert reads["tests/test_a.py::test_a1"] >= module_a, reads
    assert reads["tests/test_a.py::test_a2"] >= module_a, reads
    assert reads["tests/test_b.py::test_b"] >= {"tests/test_b.py", "tests/helper.py",
                                                "tests/late.txt"}, reads  # fmt: skip
    assert "tests/data.txt" not in reads["tests/test_b.py::test_b"], reads
    assert "tests/child.txt" in reads["tests/test_b.py::test_child"], reads
    assert "tests/child.txt" not in reads["tests/test_b.py::test_b"], reads
    assert m["child"] == ["tests/test_b.py::test_child"], m["child"]


def test_a_root_listing_flags_whole(tmp_path: Path) -> None:
    """R9: a test that listed the repo's root, or `WHOLE_DIRS` of its directories, is flagged
    `whole`; one that listed fewer is not, and its reads take in the files of what it listed;
    the import system's own listings flag nothing."""
    dirs = [f"d{i:02}" for i in range(impact_gate.WHOLE_DIRS)]
    m = _recorded(tmp_path, {
        **{f"{d}/f.txt": "f\n" for d in dirs},
        "tests/test_list.py": (
            "import os\nfrom pathlib import Path\n\nROOT = Path(__file__).parents[1]\n"
            f"DIRS = {dirs!r}\n\n"
            "def test_root():\n    os.listdir(ROOT)\n\n"
            "def test_many():\n    for d in DIRS:\n        list((ROOT / d).iterdir())\n\n"
            "def test_few():\n    for d in DIRS[:2]:\n        os.listdir(ROOT / d)\n\n"
            "def test_lazy():\n    import importlib\n\n    importlib.invalidate_caches()\n"
            "    import colorsys\n\n    assert colorsys\n"
        ),
    })  # fmt: skip
    whole = {t: r["whole"] for t, r in m["tests"].items()}
    assert whole == {
        "tests/test_list.py::test_root": True,
        "tests/test_list.py::test_many": True,
        "tests/test_list.py::test_few": False,
        "tests/test_list.py::test_lazy": False,
    }, whole
    assert {"d00/f.txt", "d01/f.txt"} <= _reads(m)["tests/test_list.py::test_few"]


def test_a_pycache_read_is_its_source() -> None:
    """R8: a read under `__pycache__` stands for the `.py` file it caches."""
    assert impact_map.source_of("tests/__pycache__/helper.cpython-312.pyc") == "tests/helper.py"
    assert (impact_map.source_of("tests/__pycache__/conftest.cpython-312-pytest-8.3.4.pyc")
            == "tests/conftest.py")  # fmt: skip
    assert impact_map.source_of("scripts/sdlc.py") == "scripts/sdlc.py"


# R13


def test_no_land_rest_while_rounds_narrow() -> None:
    """R13: rounds narrow by the map, so `--rest` no longer runs all a round left out, and no
    landing may stand on a round: this repo's config sets no `[commands] land_rest`."""
    config = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
    assert "land_rest" not in config.get("commands", {}), (
        "rounds narrow by the impact map (657): --rest no longer completes them"
    )
