"""The factory's landing: a batch of ready changes shipped, committed, brought up to date and
closed through `sdlc.py`'s own commands, which `factory.py` runs from its own version beside it.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import ast
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import in_process
import intents
import pytest
from factory_helpers import _recorded, git_calls, said_calls
from in_process import REAL_PROCESS_TESTS, InProcessRefused
from train_driver import drive_train

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
# The reviewers a round of these changes expects: the full depth, and the docs reviewer, which a
# diff touching README.md, a path outside tests/, calls in (227).
REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    code = fn(*args, **kwargs)
    return code, json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- finding its own sdlc


def _plugin(root: Path, name: str, version: str) -> None:
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": name, "version": version}), encoding="utf-8"
    )


def test_the_landing_runs_the_sdlc_of_its_own_version_from_the_clone_or_the_cache(tmp_path):
    """Read in place, the factory sits at `plugins/factory/` in the clone, whose `scripts/sdlc.py`
    is sdlc's; installed, the marketplace cache holds each plugin by name and version side by
    side. Another version's sdlc is refused: landing runs the code the factory was released with."""
    found, why = factory.sdlc_path()
    assert why is None and found == ROOT / "scripts" / "sdlc.py", "this repo is a clone"
    cache = tmp_path / "cache" / "sdlc"
    mine = cache / "sdlc-factory" / "1.9.0"
    _plugin(mine, "sdlc-factory", "1.9.0")
    theirs = cache / "sdlc" / "1.9.0"
    _plugin(theirs, "sdlc", "1.9.0")
    (theirs / "scripts").mkdir()
    (theirs / "scripts" / "sdlc.py").write_text("", encoding="utf-8")
    assert factory.sdlc_path(mine) == (theirs / "scripts" / "sdlc.py", None)
    older = cache / "sdlc-factory" / "1.8.0"
    _plugin(older, "sdlc-factory", "1.8.0")
    found, why = factory.sdlc_path(older)
    assert found is None and "no sdlc 1.8.0" in why, "never another version's"
    clone = tmp_path / "clone"
    _plugin(clone, "sdlc", "1.7.0")
    (clone / "scripts").mkdir()
    (clone / "scripts" / "sdlc.py").write_text("", encoding="utf-8")
    _plugin(clone / "plugins" / "factory", "sdlc-factory", "1.8.0")
    found, why = factory.sdlc_path(clone / "plugins" / "factory")
    assert found is None and "version 1.7.0" in why and "one version" in why


# ---------------------------------------------------------------- pinned to its own version (269)


def test_the_factory_names_the_own_script_variable_as_sdlc_does() -> None:
    """269 R6: the factory's name for the variable that stops `sdlc.py`'s own-script handoff is a
    copy of `sdlc.py`'s, never an import."""
    assert factory.OWN_SCRIPT_ENV == sdlc.OWN_SCRIPT_ENV
    assert factory.OWN_SCRIPT_ENV in factory.UNSET_FOR_SDLC


@pytest.mark.portable
@pytest.mark.real_processes
def test_a_pinned_sdlc_call_stops_the_own_script_handoff(tmp_path, monkeypatch) -> None:
    """269 R1: `_sdlc(..., pinned=True)` runs `sdlc.py` with the variable set to `factory`, so the
    factory's own version answers; unpinned, the variable is removed, a stray one included, as
    before, so close still hands itself off."""
    script = tmp_path / "sdlc.py"
    script.write_text(
        "import json, os\nprint(json.dumps({'own': os.environ.get('SDLC_OWN_SCRIPT'),"
        " 'venv': os.environ.get('VIRTUAL_ENV')}))\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(factory, "sdlc_path", lambda: (script, None))
    monkeypatch.setattr(factory.shutil, "which", lambda name: None)
    monkeypatch.setenv("SDLC_OWN_SCRIPT", "off")
    monkeypatch.setenv("VIRTUAL_ENV", "somewhere")
    code, data, said = factory._sdlc(["ship", "001-x"], tmp_path, pinned=True)
    assert (code, data) == (0, {"own": "factory", "venv": None}), said
    code, data, said = factory._sdlc(["ship", "001-x"], tmp_path)
    assert (code, data) == (0, {"own": None, "venv": None}), said


# ---------------------------------------------------------------- the steps in-process (349)


@needs_uv
@pytest.mark.portable
@pytest.mark.real_processes
def test_in_process_sdlc_answers_as_the_script_does(tmp_path) -> None:
    """349 R1: the in-process `_sdlc` and the real one, through `uv run --script`, give the same
    exit and JSON for `config` and for a refused `ship`, in one scratch repo."""
    root = _repo(tmp_path)
    mine = in_process.sdlc_stand_in(factory, sdlc)
    for args in (["config"], ["ship", "999"]):
        code, data, said = factory._sdlc(args, root, pinned=True)
        in_code, in_data, in_said = mine(args, root, pinned=True)
        assert (in_code, in_data) == (code, data), (args, said, in_said)
    assert factory._sdlc(["ship", "999"], root)[0] != 0, "a refused ship"
    # 670 R6: `run_main()` answers a read-only command as the child does.
    code, data, said = factory._sdlc(["config"], root)
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    argv = [str(ROOT / "scripts" / "sdlc.py"), "config"]
    in_code, out, err = in_process.run_main(factory, sdlc, sdlc.main, argv, root, env)
    assert (in_code, json.loads(out)) == (code, data), (said, err)


@pytest.mark.portable
def test_in_process_sdlc_gets_the_env_the_script_would(tmp_path, monkeypatch) -> None:
    """349 R1: pinned or not, the env the in-process `sdlc.main()` runs under is the env the real
    `_sdlc` hands `subprocess.run`, a stray handoff flag and virtualenv left out as it leaves
    them; and argv names the script, as the child's does."""
    seen: dict = {}

    def fake_run(argv, **kwargs):
        seen["real"] = kwargs["env"]
        return subprocess.CompletedProcess(argv, 0, "{}", "")

    def fake_main() -> int:
        seen["mine"], seen["argv"] = dict(os.environ), list(sys.argv)
        print("{}")
        return 0

    monkeypatch.setattr(sdlc, "main", fake_main)
    monkeypatch.setenv("SDLC_CLOSE_RAN", "1")
    monkeypatch.setenv(factory.OWN_SCRIPT_ENV, "off")
    monkeypatch.setenv("VIRTUAL_ENV", "somewhere")
    for pinned in (True, False):
        with monkeypatch.context() as m:
            m.setattr(subprocess, "run", fake_run)
            assert factory._sdlc.__wrapped__(["config"], tmp_path, pinned=pinned)[0] == 0
        assert factory._sdlc(["config"], tmp_path, pinned=pinned) == (0, {}, "{}\n")
        assert seen["mine"] == seen["real"], pinned
        assert seen["mine"].get(factory.OWN_SCRIPT_ENV) == ("factory" if pinned else None)
        assert seen["argv"] == [str(factory.sdlc_path()[0]), "config"]


def test_in_process_sdlc_runs_only_the_factorys_own_version(tmp_path, monkeypatch) -> None:
    """349 R2: when `sdlc_path()` refuses, the in-process `_sdlc` answers as the real one does;
    when it names another file than the loaded module, it refuses, naming both."""
    monkeypatch.setattr(factory, "sdlc_path", lambda: (None, "no sdlc 9.9 beside this factory"))
    assert factory._sdlc(["config"], tmp_path) == factory._sdlc.__wrapped__(["config"], tmp_path)
    assert factory._sdlc(["config"], tmp_path) == (1, None, "no sdlc 9.9 beside this factory")
    other = tmp_path / "sdlc.py"
    other.write_text("raise SystemExit(0)\n", encoding="utf-8")
    monkeypatch.setattr(factory, "sdlc_path", lambda: (other, None))
    code, data, said = factory._sdlc(["config"], tmp_path)
    assert (code, data) == (1, None), said
    assert str(other) in said and str(Path(sdlc.__file__).resolve()) in said, said


def test_an_in_process_call_refuses_under_a_held_lock(tmp_path) -> None:
    """349 R5: an in-process call while this thread holds `_main_lock()` is refused, naming it: a
    child would not share it. (A step under an open memo is no refusal, 385 R6:
    `test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents`.)"""
    root = _repo(tmp_path)
    with sdlc.closing._main_lock(root), pytest.raises(InProcessRefused, match="_main_lock"):
        factory._sdlc(["config"], root)
    assert factory._sdlc(["config"], root)[0] == 0, "nothing held, it runs"


def _module_empties() -> list[tuple[str, str]]:
    """Every module-level name a plugin script binds to `{}`, `[]`, `set()`, `None` or
    `threading.local()`: `(file, name)`."""
    empty = {"{}", "[]", "set()", "None", "threading.local()", "dict()", "list()"}
    found = []
    paths = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "plugins/factory/scripts").glob("*.py")]
    for path in sorted(paths):
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.Assign):
                targets, value = node.targets, node.value
            elif isinstance(node, ast.AnnAssign) and node.value is not None:
                targets, value = [node.target], node.value
            else:
                continue
            if ast.unparse(value) in empty:
                found += [(path.name, ast.unparse(t)) for t in targets]
    return found


def test_every_module_cache_is_reset_or_named() -> None:
    """349 R5: every module-level cache a fresh process starts empty is emptied before each
    in-process call (`RESET`), or named with its reason (`EXEMPT`); and each reset one is
    emptied."""
    reset = {name for _, name in in_process.RESET}
    named = reset | set(in_process.EXEMPT)
    empties = _module_empties()
    unnamed = [(f, n) for f, n in empties if n not in named]
    assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
    assert reset <= {n for _, n in empties}, "a reset name no script binds any more"
    # 605: a module `sdlc` doesn't bind is passed over by every call, so its reset does nothing.
    unbound = sorted(
        {m for m, _ in in_process.RESET if in_process._bound(factory, sdlc, m) is None}
    )
    assert unbound == [], f"RESET names a module sdlc never binds: {unbound}"
    sdlc._TRUNKS[Path("/nowhere")] = "main"
    sdlc.retro._READERS[("x",)] = ({}, {})
    # 385 R7, R9: each script's per-process constants.
    seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
    for module, name in seeded:
        getattr(module, name)[Path("/nowhere")] = Path("/elsewhere")
    # 388 R6: the base branch's `factory.toml`, kept by commit.
    factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
    seeded.append((factory, "_BASE_FILES"))
    in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    kept = [
        name
        for module, name in seeded
        if any(
            Path("/nowhere") in (k if isinstance(k, tuple) else (k,)) for k in getattr(module, name)
        )
    ]
    assert kept == [], f"an in-process call kept {kept}"


def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:
    """349 R3: `_run_one` answers `(exit, JSON, stderr or stdout)`; `_run_group` one
    `{argv, code, said, out}` a member, in the group's order, argparse's refusal exit 2 among
    them, as the processes would. Each step gets `[FACTORY_SCRIPT, *argv]`, its own working
    directory (never `main`'s), `_run_env(main)` less the markers `take_markers()` takes, and an
    empty stdin."""
    root = _repo(tmp_path)
    trees = [tmp_path / "wt-a", tmp_path / "wt-b"]
    for tree in trees:
        tree.mkdir()
    marker = factory.train.TRAIN_RUN_ENV
    want_env = {k: v for k, v in factory.train._run_env(root).items() if k != marker}
    seen: list[dict] = []

    def main() -> int:
        factory.take_markers()
        seen.append({"argv": list(sys.argv), "cwd": Path(os.getcwd()).resolve(),
                     "env": dict(os.environ), "stdin": sys.stdin.read()})  # fmt: skip
        print(json.dumps({"n": len(seen)}))
        if len(seen) % 2 == 0:
            print("said on stderr", file=sys.stderr)
        return 0

    with monkeypatch.context() as m:
        m.setattr(factory, "main", main)
        code, found, said = factory.train._run_one(root, ["train"], trees[0])
        assert (code, found, said) == (0, {"n": 1}, '{"n": 1}\n'), "stdout when no stderr"
        group = [(["gate", "001", "--land"], trees[0]), (["land", "002"], trees[1])]
        results = factory.train._run_group(root, group)
        assert results == [
            {"argv": group[0][0], "code": 0, "said": "said on stderr\n", "out": {"n": 2}},
            {"argv": group[1][0], "code": 0, "said": "", "out": {"n": 3}},
        ], results
        code, found, said = factory.train._run_one(root, ["train"], trees[1])
        assert (code, found, said) == (0, {"n": 4}, "said on stderr\n"), "stderr when some"
    script = str(factory.FACTORY_SCRIPT)
    assert [s["argv"] for s in seen] == [[script, "train"], [script, *group[0][0]],
                                         [script, *group[1][0]], [script, "train"]]  # fmt: skip
    cwds = [t.resolve() for t in (trees[0], trees[0], trees[1], trees[1])]
    assert [s["cwd"] for s in seen] == cwds, "each step's own directory, never main's"
    assert all(s["env"] == want_env and s["stdin"] == "" for s in seen), seen
    code, found, said = factory.train._run_one(root, ["train"], root)
    assert isinstance(code, int) and isinstance(found, dict) and isinstance(said, str), said
    group = [(["train"], root), (["resolve", "001"], root)]
    results = factory.train._run_group(root, group)
    assert [r["argv"] for r in results] == [g[0] for g in group]
    assert all(set(r) == {"argv", "code", "said", "out"} for r in results), results
    assert results[0]["out"] == found and results[0]["code"] == code
    assert results[1]["code"] == 2 and "--onto" in results[1]["said"], results[1]


def test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state(tmp_path, monkeypatch):
    """349 R4: a step sees the run lock as `loop_marker(TRAIN_RUN_ENV)` with no marker left in
    `os.environ`, as a child does after `take_markers()`; it puts back argv, the working
    directory, the env, the streams and `LOOP_MARKERS`, when the step raises too, and the
    exception propagates."""
    root = _repo(tmp_path)
    seen: list = []
    marker = factory.train.TRAIN_RUN_ENV

    def step(*args, **kwargs) -> int:
        seen.append((factory.loop_marker(marker), marker in os.environ, os.getcwd()))
        if len(seen) > 1:
            raise RuntimeError("a step that crashed")
        print("{}")
        return 0

    monkeypatch.setattr(factory.train, "cmd_train", step)
    before = (list(sys.argv), os.getcwd(), dict(os.environ), sys.stdin, sys.stdout, sys.stderr)
    markers = dict(factory.LOOP_MARKERS)
    assert factory.train._run_one(root, ["train"], root)[0] == 0
    with pytest.raises(RuntimeError, match="crashed"):
        factory.train._run_one(root, ["train"], root)
    after = (list(sys.argv), os.getcwd(), dict(os.environ), sys.stdin, sys.stdout, sys.stderr)
    assert after == before and markers == factory.LOOP_MARKERS
    lock = factory.train._run_env(root)[marker]
    assert seen == [(lock, False, str(root))] * 2, seen
    with pytest.raises(FileNotFoundError):
        factory.train._run_one(root, ["train"], tmp_path / "missing")
    assert in_process._DEPTH == [0], "a call that never started leaves no depth behind"
    assert (os.getcwd(), dict(os.environ)) == before[1:3]


@pytest.mark.portable
def test_a_script_process_outside_the_boundary_set_fails() -> None:
    """349 R7: outside the boundary set a process starting `sdlc.py` or `factory.py`, or `uv`
    with `--script`, fails as it starts, naming its argv, through `run`, `Popen` and
    `check_output` alike; git still starts."""
    script = ROOT / "scripts" / "sdlc.py"
    for start in (subprocess.run, subprocess.Popen, subprocess.check_output):
        with pytest.raises(InProcessRefused, match="sdlc.py"):
            start([sys.executable, str(script), "config"])
    with pytest.raises(InProcessRefused, match="--script"):
        subprocess.run(["uv", "run", "--quiet", "--script", "x.py"])
    with pytest.raises(InProcessRefused, match="factory.py"):
        subprocess.run([sys.executable, str(factory.FACTORY_SCRIPT), "train"])
    # 673: a host's command that runs either script through `sh -c` is refused as well.
    for command in (f'"{sys.executable}" "{script.as_posix()}" config 2>&1', "factory.py"):
        with pytest.raises(InProcessRefused, match=r"\.py"):
            subprocess.run(factory._sh(command))
    done = subprocess.run(["git", "--version"], capture_output=True, encoding="utf-8")
    assert done.returncode == 0, done.stderr
    ran = subprocess.run(factory._sh("echo sdlc-py"), capture_output=True, encoding="utf-8")
    assert ran.stdout == "sdlc-py\n", ran.stderr


def test_git_calls_leaves_out_an_in_process_call(tmp_path) -> None:
    """349 R8: `git_calls()` counts the factory's own git calls, never those an in-process
    `sdlc.py` call makes, as it never saw a child's."""
    root = _repo(tmp_path)
    with pytest.MonkeyPatch.context() as m:
        calls = git_calls(m)
        assert factory._sdlc(["config"], root)[0] == 0
        assert calls == [], calls
        factory._git(root, "rev-parse", "HEAD")
        assert len(calls) == 1, calls


def _marked(path: Path) -> set[str]:
    """The tests in `path` carrying `@pytest.mark.real_processes`, as `<file>::<name>`."""
    found = set()
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef):
            marks = {ast.unparse(d) for d in node.decorator_list}
            if "pytest.mark.real_processes" in marks:
                found.add(f"{path.name}::{node.name}")
    return found


def test_the_boundary_set_is_named() -> None:
    """349 R6, 670 R3: the tests marked `real_processes` in every test file naming the marker are
    exactly `REAL_PROCESS_TESTS`, and each one named exists."""
    here = Path(__file__).parent
    files = [
        p
        for p in sorted(here.glob("test_*.py"))
        if "real_processes" in p.read_text(encoding="utf-8")
    ]
    marked = set().union(*(_marked(p) for p in files))
    assert marked == REAL_PROCESS_TESTS, marked ^ REAL_PROCESS_TESTS
    for name in ("test_factory_seed.py", "test_factory_spike.py"):
        assert any(m.startswith(f"{name}::") for m in marked), f"no marked test read in {name}"


# A pytest plugin taking the `real_processes` mark off every test it collects.
UNMARK = """def pytest_collection_modifyitems(items):
    for item in items:
        item.own_markers[:] = [m for m in item.own_markers if m.name != "real_processes"]
"""


@needs_uv
def test_the_seed_and_spike_boundary_tests_fail_unmarked(tmp_path) -> None:
    """673: each of the two boundary tests whose real child the guard couldn't see before fails
    under the in-process mode with its `real_processes` mark taken off, so its mark is held by
    more than `REAL_PROCESS_TESTS`: the spike's check, whose `sh -c` child runs `sdlc.py`, by the
    guard; open-seed's, by its own count of the `new` it starts as `sdlc.py`'s child."""
    (tmp_path / "unmark673.py").write_text(UNMARK, encoding="utf-8", newline="\n")
    failing = {
        "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record": (
            "InProcessRefused: a script process outside the boundary set"
        ),
        "test_factory_seed.py::test_open_seed_writes_the_approved_intent": (
            "ran in this process, not as sdlc.py's child"
        ),
    }
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    env["PYTHONPATH"] = str(tmp_path)
    done = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "unmark673", "-p", "no:cacheprovider",
         *(f"tests/{name}" for name in failing)],
        cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
    )  # fmt: skip
    assert done.returncode == 1 and "2 failed" in done.stdout, done.stdout[-3000:]
    for name, why in failing.items():
        assert f"FAILED tests/{name}" in done.stdout and why in done.stdout, (name, why)


# ---------------------------------------------------------------- the message


def test_a_landed_commit_says_who_passed_its_gate_and_carries_no_review_count(tmp_path) -> None:
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nA saved draft can't be\n"
        "reopened. Nothing reads it back.\n\n## Outcome\n\nIt can.\n",
        encoding="utf-8",
    )
    message = factory.landing.land_message(tmp_path, folder, "auto", True)
    assert message.splitlines()[0] == "Reopen saved drafts"
    assert "A saved draft can't be reopened. See .sdlc/work/008-reopen-drafts/." in message
    assert "Nothing reads it back" not in message, "the Problem's first sentence only"
    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto")
    assert "Sdlc-Findings" not in message, "a missing line reads as unanswered, never as clean"
    assert "Refs" not in factory.landing.land_message(tmp_path, folder, "person", False)
    assert "Carried forward" not in message and "Dropped" not in message, "empty, left out"
    assert "How to recover" not in message

    # 103 R9: ship's paragraphs, read back from notes.md's ticks and decision.md's RECOVER lines,
    # after the body and before the trailers.
    (folder / "notes.md").write_text(
        "# Notes\n\n- [x] Page the list → seed: 2026-11-17-4\n- [x] plain, done\n"
        "- [x] Rename the flag → dropped: the flag went away\n",
        encoding="utf-8",
    )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\n- IMPACT: minor — x\n- RECOVER: deploy/: fix forward: drop it\n",
        encoding="utf-8",
    )
    message = factory.landing.land_message(tmp_path, folder, "person", True)
    assert message.split("\n\n", 2)[2] == (
        "Carried forward:\n- Page the list → 2026-11-17-4\n\n"
        "Dropped:\n- Rename the flag: the flag went away\n\n"
        "How to recover:\n- deploy/: fix forward: drop it\n\n"
        "Refs #8\nSdlc-Landed: by=person\n"
    )
    assert "Sdlc-Findings" not in message


# ---------------------------------------------------------------- a batch, end to end


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _ready(
    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True
) -> Path:
    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    build round, snapshotted, that every reviewer at the full depth passed."""
    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    assert code == 0, said
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    folder = tree / ".sdlc" / "work" / tree.name
    intent = intents.write(folder / "intent.md")
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    )
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
        encoding="utf-8",
    )
    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    if reviewed:
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                _verdict(role), encoding="utf-8"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    return tree


REDACT_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (security round 1, default): Redact the draft id? Assuming yes, add it.\n"
    "- [ ] D2 (builder round 1, default): Page at 50?\n"
)


def _weighed(tree: Path, ledger: str, *confirms: str) -> Path:
    """Change `tree`'s folder, its ledger `ledger` and its READY carrying `confirms`."""
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "decisions.md").write_text(ledger, encoding="utf-8", newline="\n")
    lines = "".join(f"- CONFIRM: {c}: the landing's yes is enough\n" for c in confirms)
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\nIt does what it says.\n\n{lines}- IMPACT: minor — a test change\n",
        encoding="utf-8",
    )
    return folder


@needs_uv
def test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing(tmp_path, capsys) -> None:
    """693 R7: a READY change carrying a security reviewer's open default that no later builder
    report says it built is left out of the batch, naming the default and the way on; once a later
    report says `- BUILT:` for it, it is in the batch with the default under `assumed`. Its yes
    never ticks a default `assumed` didn't list."""
    root = _repo(tmp_path)
    tree = _ready(root, "redact", "redacted")
    folder = _weighed(tree, REDACT_LEDGER, "D1", "D2")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and [c["change"] for c in out["batch"]] == [], out
    [left] = out["excluded"]
    said = " ".join(left["excluded"])
    assert "D1 (security round 1)" in said and "/sdlc-factory:decide 001" in said, said
    parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
    assert [d["id"] for d in parts["assumed"]] == ["D2"], parts["assumed"]
    factory.landing._dispose(tree, folder, {"cases": {}})
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert "- [ ] D1 (security round 1, default)" in ledger, "never confirmed unbuilt"
    assert (
        f"- [x] D2 (builder round 1, default): Page at 50?{factory.run_records.DECIDED}" in ledger
    )

    _weighed(tree, REDACT_LEDGER, "D1", "D2")
    (folder / "build" / "round-2.md").write_text(
        "Built.\n- BUILT: D1: redacted the id\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and [c["change"] for c in out["batch"]] == [tree.name], out
    [entry] = out["batch"]
    assert [d["id"] for d in entry["assumed"]] == ["D1", "D2"], entry["assumed"]


@needs_uv
def test_a_confirmed_default_alone_is_never_clear(tmp_path, capsys) -> None:
    """693 R8: an open default the approver CONFIRMed is still a landing signal, `open` and
    `assumed`, so a batch whose only signal it is never passes itself."""
    root = _repo(tmp_path)
    tree = _ready(root, "paged", "paged")
    _weighed(tree, "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50?\n", "D1")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and [c["change"] for c in out["batch"]] == [tree.name], out
    assert out["clear"] is False, out
    kinds = set(out["batch"][0]["signal_kinds"])
    assert {"open", "assumed"} <= kinds, kinds


@needs_uv
def test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed(
    tmp_path, capsys
) -> None:
    """Two ready changes edit one line: the train commits both, stacks the second on the first,
    which conflicts; the rebase is left for the landing agent, its resolution is reviewed again at
    the run's depth, and both close in order. Each commit says who passed the gate, and nothing is
    left behind."""
    root = _repo(tmp_path)
    first, second = _ready(root, "first", "first's one"), _ready(root, "second", "second's one")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and [c["change"] for c in batch["batch"]] == [first.name, second.name]
    assert batch["clear"] is True, batch
    assert [c["impact"] for c in batch["batch"]] == ["minor", "minor"]

    _train(root, capsys, [first, second])
    # The marshal's plan first (596 R6): with no reply, the next reading keeps this order.
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["change"], out["why"]) == ("marshal", first.name, "plan"), out
    for tree in (first, second):
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"]) == ("commit", tree.name), out
        code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "auto")
        assert (code, out["state"]) == (0, "committed"), out
        assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["change"]) == ("stack", second.name), "the first never moved"
    assert out["onto"] == _git(first, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", False, onto=out["onto"])
    assert (code, out["state"], out["conflicted"], out["round"]) == (
        0,
        "conflict",
        ["README.md"],
        1,
    )
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["files"]) == ("resolve", ["README.md"]), out
    resolved = "first's one, and second's, quoting " + "<" * 7 + " mid-line\ntwo\nthree\n"
    (second / "README.md").write_text(resolved, encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(second, "rev-parse", "HEAD^") == _git(first, "rev-parse", "HEAD"), "stacked"
    folder = second / ".sdlc" / "work" / second.name
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker == ["land-1", "README.md"], "the round under way, then the files"
    signals, _ = factory.landing.land_signals(
        folder, second, "READY", factory.load_config(second)[0]
    )
    assert "a conflict was resolved while landing" in signals, "the next gate is the person's"

    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["change"]) == ("review", second.name), "no gate: the base names none"
    assert set(out["verdict"]["missing"]) == set(REVIEWED)
    code, out = _run(capsys, factory.landing.cmd_land_close, second, "002")
    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    reviews = folder / "reviews" / "land-1"
    for role in REVIEWED:
        evidence = "\n\n## Evidence\n$ true\nexit: 0\n" if role == "behaviour" else "\n"
        (reviews / f"{role}.md").write_text(f"VERDICT: PASS{evidence}", encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, second, "002")
    assert out["next"] == "pass", out
    signals, _ = factory.landing.land_signals(
        folder, second, "READY", factory.load_config(second)[0]
    )
    assert "a conflict was resolved while landing" not in signals, "every reviewer saw it"

    for tree in (first, second):
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"]) == ("close", tree.name), out
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
        assert code == 0 and "merge" in out["done"], out
        assert not tree.exists(), "its worktree is gone"
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "done"
    log = _git(root, "log", "--format=%s", "main").splitlines()
    assert log[0] == f"Close {second.name}" and f"Close {first.name}" in log
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")
    landed = _git(root, "log", "-1", "--format=%B", "main~1")
    assert "Sdlc-Landed: by=auto" in landed, "the resolution and its review amended in"
    assert ".sdlc/work/002-second/reviews/land-1/behaviour.md" in _git(
        root, "show", "--name-only", "--format=", "main~1"
    )


@needs_uv
def test_a_rebased_change_is_gated_by_the_script_before_its_review(tmp_path, capsys) -> None:
    """073 R12: the behaviour check no longer runs the gate, so after a stack the landing runs the
    base branch's check itself, into `build/land-<n>.gate.md`, before any reviewer; a red gate on
    the change as stacked is a stop, for the person to ship by hand."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "test ! -f broken.txt"\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a gate")
    tree = _ready(root, "gated", "gated's one")
    # No behaviour reply in its last round, so the landing's own review runs (651 R1).
    (_folder(tree) / "reviews" / "round-1" / "behaviour.md").unlink()
    # The base branch moves under it, touching nothing the change does: a clean rebase.
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")

    out = _stack(root, tree, capsys, "person")
    assert (out["state"], out["round"]) == ("stacked", 1), out
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "gate" and out["gate"]["command"] == "test ! -f broken.txt", out
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-1.gate.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["missing"]) == ("review", ["behaviour"]), out

    (tree / "broken.txt").write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"], out["attempt"]) == (1, "FAIL", 2)
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop" and "ship it by hand" in out["problems"][0], out


@needs_uv
@pytest.mark.parametrize("record", ["build/land-1.gate.md", "build/land-accept.md"])
def test_land_verdict_stops_on_a_hand_written_record(tmp_path, capsys, record) -> None:
    """199 R4: a green landing gate or accept record on the change as it stands, written by hand,
    is a stop naming the file, never `mend` or `pass`, settled or not."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "forged", "forged's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    folder = _folder(tree)
    head = factory.landed_build(tree)
    if record.endswith("accept.md"):
        assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        _forge(folder / record, "ACCEPT", factory.accept_build(tree, folder))
    else:
        _forge(folder / record, "GATE", head)
    cfg = factory.load_config(tree)[0]
    for settled in (False, True):
        out = factory.landing.land_verdict(tree, folder, cfg, 1, settled)
        assert out["next"] == "stop", out
        assert any(f"{record} isn't a record the script wrote" in p for p in out["problems"]), out


@needs_uv
def test_a_busy_landing_gate_is_a_problem_never_an_eject(tmp_path, capsys) -> None:
    """222 R13: a landing gate the host answers busy writes no attempt and no park, and gives a
    `problem` naming what is held, which `train --run` stops on; with no red attempt, the landing
    still names its gate, never a stop for a red one, and a train never ejects for it."""
    root = _repo(tmp_path)
    busy = 'echo "SDLC-BUSY-RESOURCE: staging db"; echo "SDLC-BUSY-HOLDER: 219-other"; exit 75'
    _config(root, f"[commands]\ncheck = {json.dumps(busy)}\n")
    (root / ".sdlc" / "factory.toml").write_text("[park]\nexit = 75\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "park")
    tree = _ready(root, "held", "held's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert code == 1 and out["verdict"] == "BUSY", out
    assert "staging db held by 219-other until unknown" in out["problem"], out
    folder = _folder(tree)
    assert not factory.land_gate_path(folder, 1).exists()
    assert not (folder / factory.run_records.PARKED).exists()
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "gate", out


@needs_uv
def test_a_refused_step_lands_nothing_of_that_change(tmp_path, capsys) -> None:
    """A change the approver proposed no impact for can't be shipped by land: it is refused before
    anything is written, and its folder and worktree stay as they were."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", "lone's one")
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "decision.md").write_text("DECISION: READY\n\nNo impact here.\n", encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False and "proposes no `- IMPACT:`" in batch["batch"][0]["signals"][0]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "no impact" in out["refusals"][0]
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")
    assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
    # R7: a nit the change names leaves the register only once ship succeeds, so ship's own
    # refusal (here an open finding) leaves the register as it was, byte for byte.
    (folder / "decision.md").write_text("DECISION: READY\n\n- IMPACT: minor\n", encoding="utf-8")
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8") + "\nNits taken in: 2026-11-17-11.\n", encoding="utf-8"
    )
    (folder / "findings.md").write_text(
        "# Findings\n\n> The review.\n\n## F1. [important] [correctness] Still open\n\n"
        "Evidence: README.md:1\nClass: a class\nDisposition: open\n",
        encoding="utf-8",
    )
    register = tree / ".sdlc" / "work" / "inbox.md"
    register.write_bytes(REGISTER.encode("utf-8"))
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    # An untracked register is refused before ship runs (246), a tracked one by ship itself.
    assert code == 1 and out["state"] == "refused", out
    assert register.read_bytes() == REGISTER.encode("utf-8"), "the register as it was"


@needs_uv
def test_land_refuses_a_folder_with_an_ignored_record(tmp_path, capsys) -> None:
    """335 R12: a host rule ignoring the run's `runs/` refuses the landing through ship's own
    refusal, naming the rule, with nothing committed and the change still at `stage: test`."""
    root = _repo(tmp_path)
    tree = _ready(root, "kept", "kept's one")
    folder = _folder(tree)
    ignore = tree / ".gitignore"
    ignore.write_text("runs/\n" + ignore.read_text(encoding="utf-8"), encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s1\n", encoding="utf-8")
    _resnap(tree)
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and out["state"] == "refused", out
    said = " ".join(out["refusals"])
    assert ".gitignore:1 `runs/`" in said and "runs/builder.sessions" in said, out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")


@needs_uv
def test_a_landing_commits_the_agents_findings_and_no_trailer(tmp_path, capsys) -> None:
    """114 R10: the agents' findings.md, written by `carry`, lands with the folder, and the
    commit still carries no `Sdlc-Findings`: a factory review is never counted as the person's."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    code_md = folder / "reviews" / "round-1" / "code.md"
    code_md.write_text(code_md.read_text() + "\n## Notes\n\n- NIT: README.md:1: terse\n")
    assert _run(capsys, factory.cmd_carry, tree, "001")[1]["findings"] == 1
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Sdlc-Findings" not in body and "Sdlc-Landed: by=person" in body
    shown = _git(tree, "show", "--name-only", "--format=")
    assert f".sdlc/work/{tree.name}/findings.md" in shown.splitlines()
    landed = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/findings.md")
    assert "By: code" in landed and "Fresh review: skipped" in landed


SPEC_597 = (
    "---\nid: 001\nkind: spec\n---\n\n# 001 — Planless · spec\n\n## Requirements\n\n"
    "R1. The README's first line says so, and `test_readme` fails without it.\n"
)
PLAN_597 = "---\nid: 001\nkind: plan\n---\n\n## Work order\n\n1. Do.\n"


@needs_uv
@pytest.mark.parametrize("plan", [None, PLAN_597])
def test_a_factory_tier_2_lands_with_no_plan_or_with_the_one_it_wrote(
    tmp_path, capsys, plan
) -> None:
    """597 R5, R6: a Tier 2 the factory built lands with no `plan.md` in its folder, the landing
    stopping on no gap, and a plan its builder wrote lands in the commit's tree."""
    root = _repo(tmp_path)
    tree = _ready(root, "planless", "planless's one")
    folder = _folder(tree)
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("tier: 1", "tier: 2"), encoding="utf-8"
    )
    (folder / "spec.md").write_text(SPEC_597, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s1\n", encoding="utf-8")
    if plan:
        (folder / "plan.md").write_text(plan, encoding="utf-8")
    assert not (folder / "plan.md").exists() or plan
    _resnap(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    shown = _git(tree, "show", "--name-only", "--format=").splitlines()
    assert f".sdlc/work/{tree.name}/spec.md" in shown
    assert (f".sdlc/work/{tree.name}/plan.md" in shown) == bool(plan), shown


CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


def _folder(tree: Path) -> Path:
    return tree / ".sdlc" / "work" / tree.name


def _resnap(tree: Path) -> None:
    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    the ones the landing adds (246)."""
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(_folder(tree), 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    )


def _held(tree: Path) -> Path:
    """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
    what the landing holds for close to file."""
    held = tree.parent / f"{tree.name}-held"
    (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    source = _folder(tree) / factory.landing.ENTRIES
    text = source.read_text(encoding="utf-8") if source.is_file() else ""
    (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
    return held


def _config(root: Path, text: str) -> None:
    """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config")


def _with_cases(monkeypatch, scope: list[str]) -> None:
    """`sdlc.py` as it is, but for `preflight`, which says the diff reaches skills' cases: a
    scratch repo has none (`_cases_report()` is `available: false` outside this plugin's repo)."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None:
            data["cases"] = {"available": True, "scope": scope}
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


@needs_uv
def test_a_change_with_acceptance_checks_or_undone_items_is_in_the_batch_behind_the_persons_yes(
    tmp_path, capsys
) -> None:
    """103 R1: checks, undone notes and assumed decisions are signals, never an exclusion: the
    change is in the batch, and the batch is never clear."""
    root = _repo(tmp_path)
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    (folder / "notes.md").write_text("# Notes\n\n- [ ] a thing left\n", encoding="utf-8")
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n",
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["excluded"] == [] and [c["change"] for c in batch["batch"]] == [tree.name]
    assert batch["clear"] is False
    signals = " | ".join(batch["batch"][0]["signals"])
    for said in ("acceptance checks to run: 1", "undone notes to dispose of: 1",
                 "assumed decisions to confirm: D1"):  # fmt: skip
        assert said in signals, signals
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0]


@needs_uv
def test_a_merge_base_check_is_warned_at_the_landing(tmp_path, capsys) -> None:
    """511 R7: a change whose check names `merge-base` has that check's `warning` from
    `sdlc.py`, shown after its command under Acceptance checks and added to its `checks`
    signal, never an exclusion; a change whose checks name none has neither."""
    root = _repo(tmp_path)
    warned = _ready(root, "warned", "warned's one")
    plain = _ready(root, "plain", "plain's one")
    command = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- a.txt'
    (_folder(warned) / "checks.md").write_text(
        f"# Checks\n\n> Acceptance checks.\n\n## Unchanged\n\n```sh\n{command}\n```\n",
        encoding="utf-8",
    )
    (_folder(plain) / "checks.md").write_text(CHECKS, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert set(by) == {warned.name, plain.name}, batch["excluded"]
    [check] = by[warned.name]["checks"]
    warning = check["warning"]
    assert warning.startswith("checks.md: ## Unchanged: ") and '"$SDLC_BASE"' in warning, check
    assert f"  - Unchanged: {command}\n    warning: {warning}" in batch["shown"], batch["shown"]
    kinds = dict(zip(by[warned.name]["signals"], by[warned.name]["signal_kinds"], strict=True))
    assert kinds.get(warning) == "checks", kinds
    assert by[plain.name]["checks"] == [
        {"name": "It runs", "command": "true", "passed": False, "warning": None}
    ]
    assert by[plain.name]["signals"] == ["acceptance checks to run: 1"], by[plain.name]
    assert "  - It runs: true\n" in batch["shown"] + "\n", batch["shown"]
    assert batch["shown"].count("warning: ") == 1, batch["shown"]


@needs_uv
def test_the_landing_shows_a_limit_a_check_sets(tmp_path, capsys) -> None:
    """529 R16: the question shows a check's own limit right after its command; one that sets none
    reads as it did, whatever the repo's default."""
    root = _repo(tmp_path)
    _config(root, "[checks]\ntimeout = 900\n")
    tree = _ready(root, "slow", "slow's one")
    (_folder(tree) / "checks.md").write_text(
        CHECKS + "\n" + _named("The tables match", "true", "Timeout: 1200"), encoding="utf-8"
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert "  - It runs: true\n  - The tables match: true (limit 1200s)" in batch["shown"]
    assert batch["batch"][0]["checks"] == [
        {"name": "It runs", "command": "true", "passed": False, "warning": None},
        {"name": "The tables match", "command": "true", "passed": False, "warning": None,
         "timeout": 1200},
    ]  # fmt: skip


@needs_uv
def test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery(
    tmp_path, capsys, monkeypatch
) -> None:
    """103 R2: each change carries what the yes approves, and a change with none of it, empty
    parts."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    plain = _ready(root, "plain", "plain's one")
    full = _ready(root, "full", "full's one")
    folder = _folder(full)
    (full / "deploy").mkdir()
    (full / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    (folder / "notes.md").write_text(
        "# Notes\n\n- [ ] Page the list\n- [x] done already\n- [ ] Rename the flag\n",
        encoding="utf-8",
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n"
        "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: 30 days\n",
        encoding="utf-8",
    )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n"
        "- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n",
        encoding="utf-8",
    )
    _with_cases(monkeypatch, ["ship-basic"])
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert by[full.name]["checks"] == [
        {"name": "It runs", "command": "true", "passed": False, "warning": None}
    ]
    assert by[full.name]["cases"] == {"scope": ["ship-basic"], "cap_usd": 5, "noted": False,
                                      "failed": [], "environment": [], "skipped": None,
                                      "run": None, "inconclusive": False}  # fmt: skip
    assert by[full.name]["undone"] == [
        {"line": 3, "text": "Page the list", "seed": "Page the list"},
        {"line": 5, "text": "Rename the flag", "dropped": "the flag went away in round 2"},
    ]
    assert by[full.name]["assumed"] == [
        {"id": "D1", "text": "Page at 50? Going with 50.", "default": None, "reason": None}
    ]
    assert by[full.name]["recover"] == ["deploy/: fix forward: a release without deploy/run.sh"]
    assert "skills' cases in scope: 1" in by[full.name]["signals"]
    intent = factory.landing.intent_parts(folder)
    assert by[full.name]["intent"] == intent and intent["title"], "131: what the change is"
    for said in (f"{full.name} — {intent['title']}", "- Page the list → seed: Page the list",
                 "- Rename the flag → dropped: the flag went away in round 2",
                 "- D1: Page at 50? Going with 50.", f"{plain.name} — "):  # fmt: skip
        assert said in batch["shown"], batch["shown"]
    # The stand-in gives every change a scope; the plain one's other parts are empty.
    assert [by[plain.name][k] for k in ("checks", "undone", "assumed", "recover")] == [[]] * 4
    assert "(at most $10)" in batch["details"], "two changes with cases, $5 each"


SETTLED_LEDGER = (
    "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n"
    "  - OPTION: 50 — one screen; a second page past it\n"
    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    "- [x] D2 (code round 1, default): Log the draft id? → settled by the approver: "
    "spec R4 forbids it\n"
)


@needs_uv
def test_the_landing_shows_settled_defaults_apart_and_never_confirms_them(tmp_path, capsys):
    """137 R8: the approver's settled default is shown under its own heading, never as one to
    confirm, and a landing by the person confirms the open default alone."""
    root = _repo(tmp_path)
    tree = _ready(root, "weighed", "weighed's one")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(SETTLED_LEDGER, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [c] = batch["batch"]
    assert c["assumed"] == [
        {"id": "D1", "text": "Page at 50? Going with 50.", "default": "50", "reason": None}
    ], c
    assert c["settled"] == [
        {"id": "D2", "text": "Log the draft id?", "reason": "spec R4 forbids it"}
    ], c
    shown = batch["shown"]
    assert (
        "  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\n"
        "  - D2: Log the draft id? (spec R4 forbids it)"
    ) in shown, shown
    assert shown.index("Assumed decisions to confirm") < shown.index("Settled by the approver")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert "D2 (code round 1, default): Log the draft id? → settled by the approver: " in ledger
    assert ledger.count("→ decided:") == 1 and "50. → decided: " in ledger, ledger
    assert "  - OPTION: 50 — one screen; a second page past it\n" in ledger, "sub-lines kept"


@needs_uv
def test_a_settled_default_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
    """137 R9: a settled default is a landing signal of its own, so the batch isn't clear; the
    open-or-assumed signals don't fire for it."""
    root = _repo(tmp_path)
    tree = _ready(root, "weighed", "weighed's one")
    (_folder(tree) / "decisions.md").write_text(
        SETTLED_LEDGER.replace("- [ ] D1", "- [x] D1").replace(
            "Going with 50.\n", "Going with 50. → decided: 50\n"
        ),
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False
    signals = batch["batch"][0]["signals"]
    assert "defaults settled by the approver: D2" in signals, signals
    assert not any("assumed" in s or "still open" in s for s in signals), signals


CARRIED_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n"
    "  - OPTION: 50 — one screen; a second page past it\n"
    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    "  - WHY: the spec's list shows 50\n"
    "- [ ] D2 (code round 1, default): Log the draft id?\n"
    "- [x] D3 (code round 1, default): Trim logs? → settled by the approver: spec R2\n"
    "- [ ] D4 (builder round 1, blocking): Keep drafts 30 days?\n"
)


def _carried(root: Path) -> tuple[Path, Path]:
    """A READY change whose approver carried D1 and D2 to the landing (D1 with its options, D2
    bare), beside a settled D3 and an open blocking D4. D2 is the code reviewer's, which a
    round-2 report built, so the build follows it (693 R7)."""
    tree = _ready(root, "carried", "carried's one")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(CARRIED_LEDGER, encoding="utf-8")
    (folder / "build" / "round-2.md").write_text(
        "Built.\n- BUILT: D2: logs the draft id\n", encoding="utf-8"
    )
    decision = folder / "decision.md"
    decision.write_text(
        decision.read_text(encoding="utf-8")
        + "- CONFIRM: D1: 50 matches the spec's list; the landing's yes is enough\n",
        encoding="utf-8",
    )
    return tree, folder


@needs_uv
def test_carried_defaults_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    """202 R7: a READY change with defaults carried to the landing is a signal: the batch is not
    clear, its question confirms them as shown, and `--by auto` refuses it."""
    root = _repo(tmp_path)
    tree, folder = _carried(root)
    (folder / "decisions.md").write_text(CARRIED_LEDGER.split("- [ ] D2")[0], encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch
    assert "assumed decisions to confirm: D1" in batch["batch"][0]["signals"], batch
    assert "its assumed decisions confirmed as shown" in batch["details"], batch["details"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0], out
    assert "Sdlc-Landed: by=auto" not in _git(tree, "log", "-1", "--format=%B")


@needs_uv
def test_the_landing_shows_each_assumed_default_with_its_default(tmp_path, capsys) -> None:
    """202 R8: each assumed default carries what the build assumed (its first option) and the
    approver's CONFIRM reason, and `shown` prints both, leaving out whichever it lacks."""
    root = _repo(tmp_path)
    _carried(root)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [c] = batch["batch"]
    assert c["assumed"] == [
        {"id": "D1", "text": "Page at 50? Going with 50.", "default": "50",
         "reason": "50 matches the spec's list; the landing's yes is enough"},
        {"id": "D2", "text": "Log the draft id?", "default": None, "reason": None},
    ], c["assumed"]  # fmt: skip
    shown = batch["shown"]
    assert (
        "  - D1: Page at 50? Going with 50. — assumed: 50 (the approver: 50 matches the spec's "
        "list; the landing's yes is enough)\n  - D2: Log the draft id?\n"
    ) in shown, shown


@needs_uv
def test_the_landing_yes_confirms_carried_defaults(tmp_path, capsys) -> None:
    """202 R9: the person's yes ticks each default it showed as confirmed when landing, and
    changes no other line: the settled one, the options, the blocking one."""
    root = _repo(tmp_path)
    tree, folder = _carried(root)
    ledger = CARRIED_LEDGER.replace("- [ ] D4 (builder round 1, blocking): Keep drafts 30 days?",
                                    "- [x] D4 (builder round 1, blocking): Keep drafts 30 days?"
                                    " → decided: 30")  # fmt: skip
    (folder / "decisions.md").write_text(ledger, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    confirmed = factory.run_records.DECIDED + factory.run_records.CONFIRMED
    d1, d2 = "Page at 50? Going with 50.", "Log the draft id?"
    want = (
        ledger.replace(f"- [ ] D1 (builder round 1, default): {d1}\n",
                       f"- [x] D1 (builder round 1, default): {d1}{confirmed}\n")
        .replace(f"- [ ] D2 (code round 1, default): {d2}\n",
                 f"- [x] D2 (code round 1, default): {d2}{confirmed}\n")
    )  # fmt: skip
    assert (folder / "decisions.md").read_text(encoding="utf-8") == want


# ---------------------------------------------------------------- what the approver shows (465)

SHOWN_NOTES = (
    "- SHOWN: the copy on the drafts page — it reads flat\n"
    "- `SHOWN: a test leans on the session's settings — it may flake`\n"
)


def _shown(root: Path) -> tuple[Path, Path]:
    """A READY change whose approver shows two notes at the landing (465 R1)."""
    tree = _ready(root, "shown", "shown's one")
    folder = _folder(tree)
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + SHOWN_NOTES, encoding="utf-8")
    return tree, folder


@needs_uv
def test_shown_notes_are_asked_shown_and_committed(tmp_path, capsys) -> None:
    """465 R3: `land_parts()` gives the notes, the dialog lists them under `Shown at landing:`,
    the question records them seen, a `shown` signal names them, and the commit carries them in a
    `Shown at landing:` paragraph, a rerun's message the same, `Sdlc-Landed: by=` saying whose yes
    saw them."""
    root = _repo(tmp_path)
    tree, folder = _shown(root)
    notes = ["the copy on the drafts page — it reads flat",
             "a test leans on the session's settings — it may flake"]  # fmt: skip
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["shown"] == notes, entry
    assert f"  Shown at landing:\n  - {notes[0]}\n  - {notes[1]}" in batch["shown"], batch["shown"]
    assert "its approver's notes seen as shown" in batch["details"], batch["details"]
    assert (entry["signal_kinds"], entry["signals"]) == (
        ["shown"],
        ["notes to see at landing: 2"],
    ), entry
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert f"Shown at landing:\n- {notes[0]}\n- {notes[1]}\n" in message, message
    assert "Sdlc-Landed: by=person" in message
    again = factory.landing.land_message(tree, folder, "person", False)
    assert again == factory.landing.land_message(tree, folder, "person", False)
    assert f"Shown at landing:\n- {notes[0]}\n- {notes[1]}" in again
    plain = factory.landing.land_question([_entry("001-a")], "main")
    assert "notes seen" not in plain and "looks filed" not in plain


@needs_uv
def test_a_shown_note_keeps_the_batch_from_passing_itself(tmp_path, capsys) -> None:
    """465 R3: a batch holding a SHOWN note is never clear, and `land --by auto` refuses it: only
    a yes that saw the note records it as seen."""
    root = _repo(tmp_path)
    tree, _ = _shown(root)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "notes to see at landing: 2" in out["refusals"][0], out
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


# A ledger holding findings in every state (479): D1 and D5 open; D2 answered `seen` in decide,
# D4 with the person's words, D6 by an earlier landing; D3 a default, never a finding.
FINDINGS_LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n"
    "- [x] D2 (code round 1, finding): R4 names no table → decided: seen\n"
    "- [ ] D3 (builder round 1, default): page at 50\n"
    "  - OPTION: 50 — one screen\n"
    "- [x] D4 (ux round 1, finding): the copy reads flat → decided: fine, it's a draft\n"
    "- [ ] D5 (security round 2, finding): the token reaches the log\n"
    "- [x] D6 (builder round 1, finding): an earlier one → decided: seen at landing\n"
)
OPEN_FOUND = [
    {"id": "D1", "by": "builder round 1", "text": "half the Approach needed no code"},
    {"id": "D5", "by": "security round 2", "text": "the token reaches the log"},
]


@needs_uv
def test_land_parts_lists_only_open_findings(tmp_path) -> None:
    """479 R5: `land_parts()` gives each open finding line, in ledger order, as `{id, by, text}`;
    a finding ticked in decide (`seen` or the person's words), or by an earlier landing, and any
    line that isn't a finding, are never listed; a ledger with none gives `[]`."""
    root = _repo(tmp_path)
    tree = _ready(root, "found", "found's one")
    folder = _folder(tree)
    assert factory.landing.land_parts(folder, {})["findings"] == []
    (folder / "decisions.md").write_text(FINDINGS_LEDGER, encoding="utf-8")
    assert factory.landing.land_parts(folder, {})["findings"] == OPEN_FOUND


@needs_uv
def test_findings_are_listed_and_named_in_the_question(tmp_path, capsys) -> None:
    """479 R6: `land-check` carries each change's findings, the dialog lists them under
    `Findings to read:` right after `Shown at landing:` and before `Looks filed:`, and the
    question adds `its agents' findings read as shown` right after the approver's-notes clause,
    only when some change has one; a batch with none is worded as before."""
    root = _repo(tmp_path)
    tree, folder = _shown(root)
    (folder / "decisions.md").write_text(FINDINGS_LEDGER, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["findings"] == OPEN_FOUND, entry
    listed = (
        "  Findings to read:\n"
        "  - D1 (builder round 1): half the Approach needed no code\n"
        "  - D5 (security round 2): the token reaches the log"
    )
    assert listed in batch["shown"], batch["shown"]
    assert batch["shown"].index("Shown at landing:") < batch["shown"].index("Findings to read:")
    clauses = "its approver's notes seen as shown, its agents' findings read as shown"
    assert clauses in batch["details"], batch["details"]
    # The order among the blocks, on the pure function: before `Looks filed:`.
    shown = factory.landing.land_shown([_entry(
        "001-a", shown=["a note"], findings=OPEN_FOUND[:1],
        filed=[{"shown": "D7: a look → seed: t"}],
    )])  # fmt: skip
    at = [shown.index(h) for h in ("Shown at landing:", "Findings to read:", "Looks filed:")]
    assert at == sorted(at), shown
    plain = factory.landing.land_shown([_entry("001-a")])
    assert "Findings" not in plain, plain
    alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
    assert "give, its agents' findings read as shown, committed" in alone, alone
    none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
    assert none == factory.landing.land_question([_entry("001-a")], "main")
    assert "findings" not in none, none


# The findings alone: `_dispose()` ticks an open default under either yes, which isn't 479's.
FINDINGS_ONLY = FINDINGS_LEDGER.replace(
    "- [ ] D3 (builder round 1, default): page at 50\n  - OPTION: 50 — one screen\n", ""
)


def _found(root: Path, slug: str, line: str) -> tuple[Path, Path]:
    """A READY change whose ledger holds `FINDINGS_ONLY`, its README's first line `line`."""
    tree = _ready(root, slug, line)
    folder = _folder(tree)
    (folder / "decisions.md").write_text(FINDINGS_ONLY, encoding="utf-8")
    return tree, folder


@needs_uv
def test_land_by_person_ticks_only_the_findings_its_yes_saw(tmp_path, capsys, monkeypatch) -> None:
    """479 R8: `land --by person` ticks each finding its train entry recorded at `--begin` and
    still open, `→ decided: seen at landing`, every other line byte for byte as it was, and the
    ticks go into its commit; it ticks none with no live train entry, none `--by autopilot`, none
    filed after `--begin`, and never one the person answered in decide meanwhile."""
    root = _repo(tmp_path)
    alone, alone_folder = _found(root, "alone", "alone's one")
    code, out = _run(capsys, factory.landing.cmd_land, alone, alone.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert (alone_folder / "decisions.md").read_text(encoding="utf-8") == FINDINGS_ONLY, (
        "no live train entry: nothing ticked"
    )

    seen, seen_folder = _found(root, "seen", "seen's one")
    robot, robot_folder = _found(root, "robot", "robot's one")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[seen.name, robot.name],
                     by="person")  # fmt: skip
    assert code == 0 and out["state"] == "begun", out
    path = seen_folder / "decisions.md"
    # After the yes: D5 answered in decide, and a new finding D7 filed.
    before = (
        FINDINGS_ONLY.replace(
            "- [ ] D5 (security round 2, finding): the token reaches the log",
            "- [x] D5 (security round 2, finding): the token reaches the log → decided: seen",
        )
        + "- [ ] D7 (code land 1, finding): filed after the yes\n"
    )
    path.write_text(before, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, seen, seen.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    want = before.replace(
        "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n",
        "- [x] D1 (builder round 1, finding): half the Approach needed no code"
        " → decided: seen at landing\n",
    )
    assert path.read_text(encoding="utf-8") == want
    rel = path.relative_to(seen).as_posix()
    assert _git(seen, "show", f"HEAD:{rel}") + "\n" == want, "the ticks are in its commit"

    monkeypatch.setattr(factory, "by_refusal", lambda root, by: None)
    code, out = _run(capsys, factory.landing.cmd_land, robot, robot.name[:3], "autopilot")
    assert (code, out["state"]) == (0, "committed"), out
    assert (robot_folder / "decisions.md").read_text(encoding="utf-8") == FINDINGS_ONLY, (
        "autopilot never reads a finding"
    )


SETTLED_ONLY = (
    "# Decisions\n\n"
    "- [x] D1 (code round 1, default): Log the id? → settled by the approver: spec R4\n"
    "  - OPTION: no — quieter logs\n"
    "  - OPTION: yes — easier tracing\n"
    "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: yes\n"
)
SHOWN_MARK = factory.run_records.SHOWN_AT_LANDING


def _settled(root: Path, slug: str) -> tuple[Path, Path]:
    """A READY change whose ledger holds `SETTLED_ONLY`, its README's first line its slug."""
    tree = _ready(root, slug, f"{slug}'s one")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(SETTLED_ONLY, encoding="utf-8")
    return tree, folder


@needs_uv
def test_begin_records_the_settled_calls_its_yes_showed(tmp_path, capsys) -> None:
    """693 R16: `train --begin` records each change's settled ids in its train entry
    (`settled`), as it records its findings."""
    root = _repo(tmp_path)
    tree, _ = _settled(root, "shown")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0 and out["state"] == "begun", out
    assert factory.read_train(root)["changes"][tree.name]["settled"] == ["D1"]


@needs_uv
def test_land_by_person_marks_each_settled_call_its_yes_showed(tmp_path, capsys) -> None:
    """693 R16: `land --by person` adds `  - SHOWN AT LANDING` as the last indented line under
    each settled line its train entry recorded and still settled, every other line as it was, the
    mark in its commit; one settled after `--begin` is never marked, and a rerun adds nothing."""
    root = _repo(tmp_path)
    tree, folder = _settled(root, "shown")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0 and out["state"] == "begun", out
    path = folder / "decisions.md"
    later = "- [x] D3 (code round 1, default): Trim it? → settled by the approver: spec R5\n"
    path.write_text(SETTLED_ONLY + later, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "person")
    assert (code, out["state"]) == (0, "committed"), out
    want = (
        SETTLED_ONLY.replace(
            "  - OPTION: yes — easier tracing\n",
            f"  - OPTION: yes — easier tracing\n{SHOWN_MARK}\n",
        )
        + later
    )
    assert path.read_text(encoding="utf-8") == want
    rel = path.relative_to(tree).as_posix()
    assert _git(tree, "show", f"HEAD:{rel}") + "\n" == want, "the marks are in its commit"
    assert factory.landing._see_settled(tree, folder) == []
    assert path.read_text(encoding="utf-8") == want, "a rerun adds nothing twice"


@needs_uv
def test_autopilots_yes_marks_no_settled_call(tmp_path, capsys, monkeypatch) -> None:
    """693 R16: autopilot's yes (`_dispose()` alone) never marks a settled call shown."""
    root = _repo(tmp_path)
    tree, folder = _settled(root, "robot")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    assert code == 0, out
    monkeypatch.setattr(factory, "by_refusal", lambda root, by: None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "autopilot")
    assert (code, out["state"]) == (0, "committed"), out
    assert (folder / "decisions.md").read_text(encoding="utf-8") == SETTLED_ONLY


@needs_uv
def test_the_commit_lists_the_findings_seen_at_landing(tmp_path) -> None:
    """479 R9: the landing's message carries `Findings seen:` right after `Shown at landing:`,
    one line for each finding the person's yes ticked `seen at landing`, in ledger order, never
    one answered in decide; none with none; the same text on a rerun."""
    root = _repo(tmp_path)
    tree, folder = _shown(root)
    plain = factory.landing.land_message(tree, folder, "person", False)
    assert "Findings seen:" not in plain, plain
    (folder / "decisions.md").write_text(
        FINDINGS_LEDGER.replace(
            "- [ ] D5 (security round 2, finding): the token reaches the log",
            "- [x] D5 (security round 2, finding): the token reaches the log"
            " → decided: seen at landing",
        ),
        encoding="utf-8",
    )
    message = factory.landing.land_message(tree, folder, "person", False)
    seen = (
        "Findings seen:\n"
        "- D5 (security round 2): the token reaches the log\n"
        "- D6 (builder round 1): an earlier one"
    )
    assert seen in message, message
    assert message.index("Shown at landing:") < message.index("Findings seen:"), message
    assert "D2 (" not in message and "D4 (" not in message, "a decide answer is never listed"
    assert factory.landing.land_message(tree, folder, "person", False) == message


LOOKS_FILED = (
    "# Decisions\n\n"
    "- [x] D1 (approver round 1, look): the empty state reads bare → decided: file as seed: "
    "Word the empty drafts state\n"
    "  - RISK: low: a new user sees a blank page\n"
    "- [x] D2 (approver round 1, look): an open Medium finding → decided: file as bug: med: "
    "README.md, docs/a.md: The second line is never read\n"
    "  - RISK: medium: a reader misses the second line\n"
    "- [x] D3 (approver round 1, look): the copy → decided: accepted as built\n"
    "  - RISK: low: it reads flat\n"
    "- [x] D4 (approver round 0, look): an older look → decided: file as seed: Keep the old one\n"
)


@needs_uv
def test_a_look_answered_file_is_held_for_close_once(tmp_path, capsys) -> None:
    """465 R7: each look answered `file as …`, current or not, is listed as `filed`, shown under
    `Looks filed:`, worded in the question, and held at the person's yes in `entries.md`, never
    the register: a seed as an `[idea]`, a bug as a `[bug]` with `Severity:` and `Paths:`, each
    once however often the landing reruns, its id from the same `next-entry` call; the commit's
    `Carried forward:` names each with its entry's id."""
    root = _repo(tmp_path)
    tree = _ready(root, "looked", "looked's one")
    folder = _folder(tree)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nTwo looks to file.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: look: the empty state reads bare\n"
        "  - RISK: low: a new user sees a blank page\n"
        "- ESCALATED: look: an open Medium finding\n"
        "  - RISK: medium: a reader misses the second line\n"
        "- ESCALATED: look: the copy\n  - RISK: low: it reads flat\n",
        encoding="utf-8",
    )
    (folder / "decisions.md").write_text(LOOKS_FILED, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert [(f["id"], "bug" in f, f.get("seed")) for f in entry["filed"]] == [
        ("D1", False, "Word the empty drafts state"),
        ("D2", True, None),
        ("D4", False, "Keep the old one"),
    ], entry["filed"]
    assert (
        "  Looks filed:\n  - D1: the empty state reads bare → seed: Word the empty drafts state\n"
        "  - D2: an open Medium finding → filed as a bug, med: The second line is never read "
        "(README.md, docs/a.md)\n  - D4: an older look → seed: Keep the old one"
    ) in batch["shown"], batch["shown"]
    assert "its looks filed as shown" in batch["details"], batch["details"]
    register = root / ".sdlc" / "work" / "inbox.md"
    before = register.read_text(encoding="utf-8") if register.is_file() else None
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    after = register.read_text(encoding="utf-8") if register.is_file() else None
    assert after == before, "the register is close's to write"
    held = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    entries = sdlc.inbox_entries(_held(tree))
    assert [(e["status"], e["title"]) for e in entries] == [
        ("idea", "Word the empty drafts state"), ("bug", "The second line is never read"),
        ("idea", "Keep the old one"),
    ], entries  # fmt: skip
    bugs, problems = sdlc.bug_entries(_held(tree))
    assert problems == [] and [(b["severity"], b["paths"]) for b in bugs] == [
        ("med", ["README.md", "docs/a.md"])
    ]
    ids = [e["id"] for e in entries]
    message = _git(tree, "log", "-1", "--format=%B")
    assert (
        f"Carried forward:\n- D1: the empty state reads bare → seed: {ids[0]}\n"
        f"- D2: an open Medium finding → bug: {ids[1]}\n- D4: an older look → seed: {ids[2]}\n"
    ) in message, message
    # A rerun holds nothing twice.
    factory.landing._dispose(tree, folder, {"undone": {"items": []}, "checks": {"checks": []},
                                            "cases": {}})  # fmt: skip
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == held


def test_a_bad_bug_answer_is_held_as_a_seed_saying_why(tmp_path, monkeypatch) -> None:
    """465 R7: a bug answer whose severity isn't a word of the process doc's, or that names no
    paths, is a seed saying why, never a refusal; an answer that reads as neither form is a seed
    titled by the look's target; a good bug stays a bug."""
    monkeypatch.setattr(factory.landing, "severity_words", lambda root: (["high", "low"], ""))
    answers = {
        "D1": "file as bug: severe: src/a.py: Severe isn't a word",
        "D2": "file as bug: high: : No paths at all",
        "D3": "file as bug: just words",
        "D4": "file as seed: A plain seed",
        "D5": "file as bug: high: src/a.py, src/b.py: A good bug",
    }
    ledger = [
        {"id": i, "kind": "look", "text": f"look {i}", "decided_by": "person", "answer": a}
        for i, a in answers.items()
    ]
    filed = factory.landing.look_filings(tmp_path, ledger)
    assert [f["shown"] for f in filed] == [
        "D1: look D1 → seed: Severe isn't a word (asked to file as a bug, but severe isn't one of "
        "high, low)",
        "D2: look D2 → seed: No paths at all (asked to file as a bug, but it names no paths)",
        "D3: look D3 → seed: look D3 (the answer reads as neither filing's form)",
        "D4: look D4 → seed: A plain seed",
        "D5: look D5 → filed as a bug, high: A good bug (src/a.py, src/b.py)",
    ], filed
    assert filed[4]["bug"] == {"severity": "high", "paths": ["src/a.py", "src/b.py"],
                               "title": "A good bug"}  # fmt: skip
    autopilot = [{**ledger[3], "decided_by": "autopilot"}]
    assert factory.landing.look_filings(tmp_path, autopilot) == [], "the person's answer alone"


@needs_uv
def test_an_approvers_person_step_is_a_landing_step(tmp_path, capsys) -> None:
    """465 R10: the approver's `- PERSON:` lines are read after the builder's, each step once, a
    `[before build]` mark dropped; the landing shows them and its `person` signal fires, which
    autopilot holds for; `person_lines()` never reads `decision.md`, so nothing is raised."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    folder = _folder(tree)
    decision = folder / "decision.md"
    eval_step = "run the paid eval, the maintainer"
    decision.write_text(
        decision.read_text(encoding="utf-8")
        + f"- PERSON: {STEP}\n- `PERSON: [before build] {eval_step}`\n",
        encoding="utf-8",
    )
    assert factory.person_steps(folder) == [STEP, eval_step]
    assert [s for _, s, _ in factory.person_lines(folder)] == [STEP]
    assert factory.before_build_raises(folder) == []
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["person"] == [STEP, eval_step]
    assert f"  Person's steps:\n  - {STEP}\n  - {eval_step}" in batch["shown"], batch["shown"]
    assert entry["signal_kinds"] == ["person"], entry


def _entry(name: str, **parts) -> dict:
    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    return {"change": name, **empty, **parts}


ONE_ASKED = (
    "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the "
    "one you give, committed, stacked in this order on main, gated once at the tip (a change "
    "alone on the base reusing its round gate where that passed on the tree that lands, running "
    "only what a round check left out; a red tip bisected and the change at fault patched in "
    "place by the builder; a change whose landing review keeps changes patched in place too; up "
    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by the reviewers that "
    "raised what it builds and, on a sensitive path, security (none for one that changes no "
    "code, or answers a red alone off a sensitive path); the train "
    "stopping for you on a fourth round, a loop, or a patch that changes these terms; "
    "a conflict resolved by one landing agent and reviewed again), brought up to date as often "
    "as main moves while landing, up to 3 times (a move that touches only the register rebased "
    "as each change closes, never gated or reviewed again), and closed in order, pushed as "
    "git.push says? (yes / yes, with a change / leave one out / no)"
)
ONE_SHORT = (
    "Yes lands 1 change in this order, 001-a: each committed, stacked on main, gated once at the "
    "tip, and closed in order. A red or a kept change is patched in place, up to 3 rounds a "
    "change."
)


def test_the_landing_question_names_the_marshal_for_two_or_more() -> None:
    """596 R17: for a batch of two or more, the long form and the short form each say the marshal
    may change the order (dependencies kept), put back a change that can't land on these terms,
    and stop the train for you, gated or not, landed or proposed; a batch of one reads exactly as
    before."""
    landing = factory.landing
    two = [_entry("001-a", signals=[]), _entry("002-b", signals=[])]
    said = (
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you"
    )
    short = (
        "The marshal may change the order (dependencies kept), put back a change that can't land "
        "on these terms, or stop the train for you."
    )
    for kw in ({}, {"gated": False}, {"pr": True}):
        asked = landing.land_question(two, "main", **kw)
        assert f"), {said}, brought up to date as often as main moves" in asked, (kw, asked)
        opening, _ = landing.land_short(two, "main", **kw)
        assert opening.endswith(f" {short}"), (kw, opening)
    one = [_entry("001-a", signals=[])]
    assert landing.land_question(one, "main") == ONE_ASKED
    assert landing.land_short(one, "main") == (ONE_SHORT, [])
    assert "marshal" not in landing.land_question(one, "main", gated=False, pr=True)
    assert "marshal" not in landing.land_short(one, "main", gated=False, pr=True)[0]
    # 604 R16: with `[land] auto` on, the yes also covers the marshal adding a change that became
    # ready since, only one with no signal, which lands by=auto; with it off, the words stay.
    joins = (
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, stop the train for you, or add a "
        "change that became ready since, only one with no signal, which lands by=auto"
    )
    joins_short = (
        "The marshal may change the order (dependencies kept), put back a change that can't land "
        "on these terms, stop the train for you, or add a change that became ready since, only "
        "one with no signal, which lands by=auto."
    )
    for kw in ({}, {"gated": False}, {"pr": True}):
        asked = landing.land_question(two, "main", joins=True, **kw)
        assert f"), {joins}, brought up to date as often as main moves" in asked, (kw, asked)
        assert landing.land_short(two, "main", joins=True, **kw)[0].endswith(f" {joins_short}")
        assert said in landing.land_question(two, "main", joins=False, **kw)
    assert landing.land_question(one, "main", joins=True) == ONE_ASKED, "one: no marshal"
    assert landing.land_short(one, "main", joins=True) == (ONE_SHORT, [])


def test_land_message_says_a_change_joined_mid_train(tmp_path) -> None:
    """604 R11: a change the marshal added says `joined=mid-train` on its `Sdlc-Landed:` line,
    right after `by=` and before `impact=`, `proposed=` and `unreviewed=`; one that didn't join
    says nothing of it."""
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nNo way back.\n",
        encoding="utf-8",
    )
    message = factory.landing.land_message(
        tmp_path, folder, "auto", False, unreviewed=["a.py"], persons="minor", joined=True
    )
    assert message.rstrip().splitlines()[-1] == (
        "Sdlc-Landed: by=auto joined=mid-train impact=minor proposed=unset unreviewed=1"
    )
    plain = factory.landing.land_message(tmp_path, folder, "auto", False)
    assert plain.rstrip().endswith("Sdlc-Landed: by=auto") and "joined" not in plain


def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    """103 R3: the script words the question, a clause for each thing some change holds."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    assert plain == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, "
        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as main moves while "
        "landing, up to 3 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
    check = {"name": "x", "command": "true"}
    cases = {"scope": ["ship-basic"], "cap_usd": 5, "noted": True}
    full = factory.landing.land_question(
        [
            _entry("001-a", checks=[check], cases=cases, recover=["a/: b"]),
            _entry(
                "002-b",
                cases=cases,
                assumed=[{"id": "D1", "text": "t"}],
                undone=[{"line": 1, "text": "t", "seed": "t"}],
            ),
        ],  # fmt: skip
        "trunk",
    )
    assert full == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, its "
        "acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at "
        "most $10), its undone notes carried "
        "or dropped and its assumed decisions confirmed as shown, with how to recover shown, "
        "committed, stacked in this order on trunk, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as trunk moves while "
        "landing, up to 3 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
    assert "its acceptance checks run as shown, and again as stacked, committed" in only
    assert "$" not in only and "slow gate" not in only, "185 R10: no build clause unless asked"
    built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
    assert "give, its slow gate run once at the tip, committed" in built, built
    assert "acceptance" not in built, "no checks clause without checks"
    assert only.startswith("Land 1 change in this order, 001-a,")
    cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
    assert "its skills' cases run as shown (at most $5)," in cases_only
    assert "accepted" not in cases_only
    # 156 R15: a failed or skipped case, seen in the question, is accepted by its yes.
    for seen in ({"failed": [{"case": "ship-basic", "graders": []}]}, {"skipped": "declined"}):
        accepted = factory.landing.land_question([_entry("001-a", cases={**cases, **seen})], "main")
        assert ("its skills' cases run as shown (at most $5), its failed or skipped skills' cases "
                "approved as shown, committed") in accepted, accepted  # fmt: skip
    notes = factory.landing.land_question(
        [_entry("001-a", undone=[{"line": 1, "text": "t", "seed": "t"}])], "main")  # fmt: skip
    assert "its undone notes carried or dropped as shown," in notes and "assumed" not in notes
    decided = factory.landing.land_question(
        [_entry("001-a", assumed=[{"id": "D1", "text": "t"}])], "main"
    )
    assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
    assert "recover" not in decided
    # 217 R7: on a base with no check, the question says the tip isn't gated, and why; a kept
    # change is still patched in place (581 R16).
    ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
    assert ungated == (
        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
        "or the one you give, "
        "committed, stacked in this order on main, not gated, since main names no [commands] "
        "check (a conflict resolved by one landing agent and reviewed again; a change whose "
        "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
        "change, each reviewed by the reviewers that raised what it builds and, on a sensitive "
        "path, security (none for one that changes no code); "
        "the train stopping for you on a fourth round, "
        "a loop, or a patch that changes these terms), brought up to date "
        "as often as main moves while landing, up to 3 times (a move that touches only the "
        "register rebased as each change closes, never gated or reviewed again), and closed in "
        "order, pushed as "
        "git.push says? (yes / yes, with a change / leave one out / no)"
    )
    assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
        factory.landing.land_question([_entry("001-a")], "main")
    ), "gated by default"


def test_the_land_question_names_register_moves() -> None:
    """270 R7: the yes covers a move of the register alone landing with no new gate, so the
    question says so, gated or not, right after the bound on following the base."""
    clause = (
        "up to 2 times (a move that touches only the register rebased as each change closes, "
        "never gated or reviewed again), and closed in order"
    )
    for gated in (True, False):
        asked = factory.landing.land_question([_entry("001-a")], "main", 2, gated=gated)
        assert clause in asked, asked


STEP = "R4: run the paid eval suite and check it passes, the maintainer"


def _stepped(root: Path, slug: str) -> Path:
    """A ready change whose round-1 builder report names a person's step (250)."""
    tree = _ready(root, slug, f"{slug}'s one")
    (_folder(tree) / "build" / "round-1.md").write_text(
        f"Built.\n\n- PERSON: {STEP}\n", encoding="utf-8"
    )
    return tree


@needs_uv
def test_land_check_carries_person_steps(tmp_path, capsys) -> None:
    """250 R7: each batch entry carries its person's steps, read from its builder reports, and
    an entry with none an empty list; the dialog lists them right after its checks (R9)."""
    root = _repo(tmp_path)
    stepped, plain = _stepped(root, "stepped"), _ready(root, "plain", "plain's one")
    (_folder(stepped) / "checks.md").write_text(CHECKS, encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert by[stepped.name]["person"] == [STEP] and by[plain.name]["person"] == []
    assert (
        f"  Acceptance checks:\n  - It runs: true\n  Person's steps:\n  - {STEP}" in batch["shown"]
    )
    assert batch["shown"].count("Person's steps") == 1, batch["shown"]


@needs_uv
def test_a_person_step_keeps_the_batch_from_clearing(tmp_path, capsys) -> None:
    """250 R8: a person's step is a signal of its own kind, so the batch is never clear and `land
    --by auto` refuses it; the person's yes lands it."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["signal_kinds"] == ["person"], entry["signals"]
    assert entry["signals"] == ["person's steps to run or confirm: 1"]
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "person's steps to run or confirm" in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out


def test_the_landing_question_names_person_steps() -> None:
    """250 R9: the clause for person's steps comes right after the checks', only when a change
    has one; the four answers stay."""
    check = {"name": "x", "command": "true"}
    asked = factory.landing.land_question(
        [_entry("001-a", checks=[check], person=[STEP]), _entry("002-b")], "main"
    )
    assert (
        "its acceptance checks run as shown, and again as stacked, its person's steps run or "
        "confirmed by you as shown, committed"
    ) in asked, asked
    alone = factory.landing.land_question([_entry("001-a", person=[STEP])], "main")
    assert "give, its person's steps run or confirmed by you as shown, committed" in alone
    for q in (asked, alone):
        assert q.endswith("(yes / yes, with a change / leave one out / no)")
    for none in ([_entry("001-a")], [_entry("001-a", person=[])]):
        assert "person's steps" not in factory.landing.land_question(none, "main")


@needs_uv
def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
    """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
    `command`, and the train's steps are the ones they were, with 555's `wait`, 581's patch
    round, 596's `marshal` and 614's `patch-aside` beside them."""
    root = _repo(tmp_path)
    tree = _stepped(root, "stepped")
    folder = _folder(tree)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["checks"] == [] and entry["person"] == [STEP]
    assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
    assert factory.landing._checks_now(folder, tree)[0] == []
    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
    assert set(factory.train.RUN_STEPS) == {
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside",
    }  # fmt: skip


@needs_uv
@pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    """217 R7: `land-check` asks the ungated question only when the base branch names no
    `[commands] check`, read from the base branch, never the checkout."""
    root = _repo(tmp_path)
    if check:
        _config(root, f'[commands]\ncheck = "{check}"\n')
    tree = _ready(root, "lone", "lone's one")
    if not check:
        # The change's own copy names a check: it never stands in for the base branch's.
        (tree / ".sdlc").mkdir(exist_ok=True)
        (tree / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', "utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and batch["details"], batch
    if check:
        assert "gated once at the tip" in batch["details"], batch["details"]
    else:
        assert "not gated, since main names no [commands] check" in batch["details"]
        assert "gated once at the tip" not in batch["details"]


@pytest.mark.portable
def test_the_question_names_the_reused_gate_when_gated() -> None:
    """484 R9: a gated question says a change alone on the base whose build gate passed on the
    tree that lands has it reused, and what a round check left out runs, in `REUSE_SAID`'s words;
    an ungated one never does."""
    batch = [{"change": "001-a", "checks": [], "cases": {}, "undone": [], "assumed": [],
              "recover": []}]  # fmt: skip
    said = factory.landing.REUSE_SAID
    assert "reus" in said and "round check left out" in said, said
    assert said in factory.landing.land_question(batch, "main")
    assert said not in factory.landing.land_question(batch, "main", gated=False)


def test_the_landed_gate_kinds_are_the_trailers() -> None:
    """484 R11: the factory's kinds are the ones the metrics contract names, in order."""
    assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES
    assert "pr" in factory.landing.GATE_KINDS, "708 R11: a pull request's checks gated it"


INTENT = """---
id: 007
slug: page-drafts
tier: 1
stage: test
---

# 007 — Drafts are paged

> Stage 1: why this change is worth making.

## Problem

The drafts list loads every draft.
It is slow past a hundred.

## Outcome

- The list shows 50 at a time.

## Affected

- **Area:** drafts.
"""


def test_intent_parts_quote_the_title_problem_and_outcome(tmp_path) -> None:
    """131: the landing quotes what each change is from its intent, never a summary of it."""
    folder = tmp_path / "007-page-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    assert factory.landing.intent_parts(folder) == {
        "title": "Drafts are paged",
        "problem": "The drafts list loads every draft.\nIt is slow past a hundred.",
        "outcome": "- The list shows 50 at a time.",
    }
    assert factory.landing.intent_parts(tmp_path) == {"title": "", "problem": "", "outcome": ""}


def test_the_dialog_shows_each_failed_or_skipped_case() -> None:
    """156 R15: under a change's cases, each failed case with its failing graders and the run's
    traces, each the sandbox spoiled, and a skip with why: what the yes accepts."""
    cases = {
        "scope": ["ship-basic", "ship-risky"],
        "cap_usd": 5,
        "noted": True,
        "failed": [{"case": "ship-basic", "graders": ["asks-the-question"]}],
        "environment": ["ship-risky"],
        "skipped": None,
        "run": ".sdlc/reports/cases-1",
    }
    assert factory.landing.land_shown([_entry("007-a", cases=cases)]) == (
        "007-a\n"
        "  Impact: none proposed\n"
        "  Skills' cases (at most $5): ship-basic, ship-risky\n"
        "  - failed: ship-basic (asks-the-question), trace in .sdlc/reports/cases-1/traces\n"
        "  - hit the environment: ship-risky"
    )
    skipped = {**cases, "failed": [], "environment": [], "skipped": "declined", "run": None}
    assert factory.landing.land_shown([_entry("007-a", cases=skipped)]).endswith(
        "\n  - skipped: declined"
    )


def test_land_shown_names_each_changes_impact() -> None:
    """275 R1: each change's impact, right under its title: the approver's part, or none proposed,
    so the yes approves an impact the dialog shows."""
    title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
    check = {"name": "It runs", "command": "true"}
    shown = factory.landing.land_shown(
        [_entry("007-a", intent=title, impact="breaking", checks=[check]), _entry("008-b")]
    )
    assert shown == (
        "007-a — Drafts are paged\n"
        "  Impact: breaking (its approver's)\n"
        "  Acceptance checks:\n"
        "  - It runs: true\n"
        "\n"
        "008-b\n"
        "  Impact: none proposed"
    ), shown


def test_the_dialog_shows_each_disposition_and_assumed_decision() -> None:
    """131: what the question calls `as shown` is in the text the dialog shows: each change by its
    title, each undone note with its disposition, each assumed decision, check, case, recovery and
    agent nit to file, and a change with none of them by its title and impact alone (275 R1)."""
    title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
    bug = "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    shown = factory.landing.land_shown([
        _entry(
            "007-page-drafts", intent=title,
            checks=[{"name": "It runs", "command": "true"}],
            cases={"scope": ["ship-basic"], "cap_usd": 5, "noted": True},
            undone=[
                {"line": 3, "text": "Page the list", "seed": "Page the list"},
                {"line": 4, "text": "pre-existing: README.md:2: two", "bug": {}, "shown": bug},
                {"line": 5, "text": "Rename the flag", "dropped": "the flag went away"},
            ],
            assumed=[{"id": "D1", "text": "Page at 50? Going with 50."}],
            recover=["deploy/: fix forward"],
            nits=[{"shown": "[nit] Rename x (naming, S, low; a.py)"}],
        ),
        _entry("008-plain", intent={"title": "Plain", "problem": "", "outcome": ""}),
    ])  # fmt: skip
    assert shown == (
        "007-page-drafts — Drafts are paged\n"
        "  Impact: none proposed\n"
        "  Acceptance checks:\n"
        "  - It runs: true\n"
        "  Skills' cases (at most $5): ship-basic\n"
        "  Undone notes:\n"
        "  - Page the list → seed: Page the list\n"
        "  - pre-existing: README.md:2: two → " + bug + "\n"
        "  - Rename the flag → dropped: the flag went away\n"
        "  Assumed decisions to confirm:\n"
        "  - D1: Page at 50? Going with 50.\n"
        "  How to recover:\n"
        "  - deploy/: fix forward\n"
        "  Agents' nits to file:\n"
        "  - [nit] Rename x (naming, S, low; a.py)\n"
        "\n"
        "008-plain — Plain\n"
        "  Impact: none proposed"
    )


# ---------------------------------------------------------------- the person's impact (275)


def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
    """A train of one begun by the person's yes, with the impacts they gave, then its `land`."""
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=list(impacts))  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    return out


def _landed_impact(tree: Path) -> str:
    rel = f".sdlc/work/{tree.name}/intent.md"
    return factory.run_records.frontmatter(_git(tree, "show", f"HEAD:{rel}")).get("impact")


@needs_uv
def test_a_batch_landed_with_a_changed_impact_stamps_it(tmp_path, capsys) -> None:
    """275 R4: the person's impact, stored on the change's train entry, is the one its commit's
    `intent.md` reads; the approver's `decision.md` is left as it was."""
    root = _repo(tmp_path)
    tree = _ready(root, "stamped", "stamped's one", impact="breaking")
    _given(root, capsys, tree, "001=minor")
    assert _landed_impact(tree) == "minor"
    assert factory.landing.read_impact(_folder(tree)) == "breaking", "the approver's record stands"


@needs_uv
def test_a_batch_landed_without_a_change_keeps_the_approvers(tmp_path, capsys) -> None:
    """275 R4, R5: with no impact given, or one equal to the approver's, the commit reads the
    approver's, and its trailer is today's, byte for byte."""
    root = _repo(tmp_path)
    for slug, given in (("kept", ()), ("same", ("002=breaking",))):
        tree = _ready(root, slug, f"{slug}'s one", impact="breaking")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                         impacts=list(given))  # fmt: skip
        assert code == 0, out
        num = tree.name.split("-")[0]
        code, out = _run(capsys, factory.landing.cmd_land, tree, num, "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _landed_impact(tree) == "breaking"
        assert _git(tree, "log", "-1", "--format=%B").splitlines()[-1] == "Sdlc-Landed: by=person"
        factory.train.write_train(root, None)


@needs_uv
def test_a_changed_impact_is_recorded_on_sdlc_landed(tmp_path, capsys) -> None:
    """275 R5: the commit says whose impact it is, `impact=` and `proposed=` after `by=` and
    before any `unreviewed=`."""
    root = _repo(tmp_path)
    tree = _ready(root, "recorded", "recorded's one", impact="breaking")
    _given(root, capsys, tree, "1=minor")
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=breaking", body
    message = factory.landing.land_message(
        tree, _folder(tree), "person", False, (), ["README.md"], persons="patch", proposed=None
    )
    assert message.splitlines()[-1] == (
        "Sdlc-Landed: by=person impact=patch proposed=unset unreviewed=1"
    )


@needs_uv
def test_a_persons_impact_lands_a_change_with_none_proposed(tmp_path, capsys) -> None:
    """275 R6: an approver who proposed no impact no longer stops the landing when the person
    gave one; the batch still carries the signal, so it is never clear."""
    root = _repo(tmp_path)
    tree = _ready(root, "unproposed", "unproposed's one")
    decision = _folder(tree) / "decision.md"
    decision.write_text("DECISION: READY\n\nIt does what it says.\n", encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert "decision.md proposes no `- IMPACT:`" in batch["batch"][0]["signals"], batch
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "no impact to set" in out["refusals"][0], "none given: refused as today"
    _given(root, capsys, tree, "001=patch")
    assert _landed_impact(tree) == "patch"
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=patch proposed=unset", body


@needs_uv
def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
    """546 R3: an approver's `- IMPACT: major`, and a person's `major` on a train begun before
    `breaking`, each read as it: the signal, the commit's `intent.md` and its trailer."""
    root = _repo(tmp_path)
    tree = _ready(root, "approved", "approved's one", impact="major")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["impact"] == "breaking" and "impact: breaking" in entry["signals"], entry
    assert batch["clear"] is False
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _landed_impact(tree) == "breaking"
    tree = _ready(root, "given", "given's one", impact="patch")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["002=minor"])  # fmt: skip
    assert code == 0, out
    train = factory.read_train(root)
    train["changes"][tree.name]["impact"] = "major"
    factory.train.write_train(root, train)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "002", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _landed_impact(tree) == "breaking"
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=breaking proposed=patch", body


@needs_uv
def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:
    """275 R7: the signals read only the approver's `decision.md`: an approver's `breaking` stays
    `impact: breaking`, the batch not clear and `land --by auto` refused, whatever the person gave;
    and no self-approving `--begin` carries an impact."""
    root = _repo(tmp_path)
    tree = _ready(root, "breaking", "breaking's one", impact="breaking")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="auto",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 1 and "--by person" in out["refusals"][0], out
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 0, out
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert "impact: breaking" in entry["signals"] and "impact" in entry["signal_kinds"], entry
    assert (entry["impact"], batch["clear"]) == ("breaking", False)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0], out
    assert "impact: breaking" in out["refusals"][0]


LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"


def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
    """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
    four values, never their words; its quote of the details ends as the script's details do
    (499 R8), and its quote of the short form ends with the script's dialog answers."""
    text = LAND_SKILL.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    assert "--impact <NNN>=<part>" in flat
    assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
    long = factory.landing.land_question([_entry("001-a")], "main")
    details = long.rsplit(" (", 1)[0]
    quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
    assert len(quoted) == 1 and quoted[0].endswith(f"{details[-30:]}`"), quoted
    batch = [_entry("001-a", signals=[])]
    short = factory.ask_fields(long, *factory.landing.land_short(batch, "main"))
    ask = short["question"].splitlines()[-1]
    assert f"> `{ask}`" in text.splitlines(), ask
    assert "yes, with a change" in ask
    description = " ".join(text.split("description:", 1)[1].split("\n", 1)[0].split())
    assert "or the one the person gives" in description, description


def test_no_doc_names_yes_with_a_fix() -> None:
    """275 R9: the answer is `yes, with a change` everywhere the factory or the README speaks;
    only the change folders, whose history keeps the old words, still say the old one."""
    factory_files = (ROOT / "plugins" / "factory").rglob("*")
    kept = (".md", ".py", ".toml")
    paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]
    stale = [p.relative_to(ROOT).as_posix() for p in paths
             if "yes, with a fix" in p.read_text(encoding="utf-8")]  # fmt: skip
    assert stale == []


@needs_uv
def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
    """The gate's rule is the script's: `land --by auto` on a change with a risk signal (here the
    approver escalated) is refused before anything is written, and the person's yes lands it."""
    root = _repo(tmp_path)
    tree = _ready(root, "risky", "risky's one")
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nA call for the person.\n\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the approver escalated" in out["refusals"][0]
    assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "Sdlc-Landed: by=person" in _git(tree, "log", "-1", "--format=%B")


@needs_uv
def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    tmp_path, capsys
) -> None:
    """2026-11-17-31: the landing's record is a tracked file of the change's folder modified after
    its commit (` M`, the status's first line, whose leading space a stripped read loses): it is
    the folder's, so close amends it in and closes, never refusing it as a stray."""
    root = _repo(tmp_path)
    tree = _ready(root, "costed", "costed's one")
    costs = tree / ".sdlc" / "work" / tree.name / "runs" / "costs.jsonl"
    costs.parent.mkdir(parents=True, exist_ok=True)
    costs.write_text('{"role": "builder"}\n', encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    with costs.open("a", encoding="utf-8") as f:
        f.write('{"role": "reviewer"}\n')
    assert _git(tree, "status", "--porcelain").startswith("M "), "stripped, as the bug read it"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    assert '"reviewer"' in _git(root, "show", f"main~1:.sdlc/work/{tree.name}/runs/costs.jsonl")


@needs_uv
def test_a_close_refused_for_an_unreachable_github_stops_the_landing(tmp_path, capsys, gh) -> None:
    """666 R6: with target `github` on the base branch and no remote on github.com, the landing's
    close refuses before its merge and is recorded as a stop, close's refusal its words."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[git]\npush = []\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "archived to GitHub")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    tree = _ready(root, "unarchived", "unarchived's one")
    folder = _folder(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    _git(root, "remote", "set-url", "origin", "https://gitlab.com/o/r.git")
    main = _git(root, "rev-parse", "main")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    (said,) = [r for r in out["refusals"] if r.startswith("archive:")]
    assert code == 1 and "no remote on github.com" in said and out["done"] == [], out
    stop = _land_step(folder)
    assert stop["step"] == "stop" and said in stop["problems"], stop
    assert _git(root, "rev-parse", "main") == main and folder.is_dir() and tree.is_dir()


@needs_uv
def test_a_hand_shipped_change_is_not_committed_again(tmp_path, capsys) -> None:
    """109 R9: a change whose commit a person made, `stage: shipped` in it, with no
    `Sdlc-Landed:` line: its uncommitted folder is refused, never amended into a commit that isn't
    the landing's, and no landing commit is made over it."""
    root = _repo(tmp_path)
    tree = _ready(root, "handmade", "handmade's one")
    folder = tree / ".sdlc" / "work" / tree.name
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: test", "stage: shipped"),
        encoding="utf-8",
    )
    rel = folder.relative_to(tree).as_posix()
    _git(tree, "add", "README.md", ".sdlc/last-id", f"{rel}/intent.md")
    _git(tree, "commit", "-q", "-m", "by hand")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "isn't the landing's commit" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed or amended"
    assert _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines() == [
        ".sdlc/last-id",
        f"{rel}/intent.md",
        "README.md",
    ], "nothing amended"


def _hook(root: Path, says: str | None) -> None:
    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that prints `says` and
    refuses every commit; None removes it."""
    hook = Path(_git(root, "rev-parse", "--git-common-dir"))
    hook = (hook if hook.is_absolute() else root / hook) / "hooks" / "commit-msg"
    if says is None:
        hook.unlink()
        return
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(f"#!/bin/sh\necho '{says}' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)


@needs_uv
def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    """109 R7: a commit git refuses is reported with git's own words, never only its exit."""
    root = _repo(tmp_path)
    tree = _ready(root, "hooked", "hooked's one")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "the commit failed" in out["refusals"][0], out
    assert "hook says no" in out["refusals"][0], out


@needs_uv
def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    """109 R8: a landing that failed after `sdlc.py ship` and before its commit makes the commit
    when it runs again with the same `--by`: one commit, the message the first run would have
    written, its retired nit included, and nothing left uncommitted."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "retried", "retried's one")
    intent = _folder(tree) / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8") + "\nNits taken in: 2026-11-17-11.\n", encoding="utf-8"
    )
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before
    assert "stage: shipped" in intent.read_text(encoding="utf-8"), "ship ran before the commit"
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    message = _git(tree, "log", "-1", "--format=%B")
    assert message.splitlines()[-1] == "Sdlc-Landed: by=person", message
    assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    shipped = _git(tree, "show", f"HEAD:{intent.relative_to(tree).as_posix()}")
    assert "stage: shipped" in shipped
    assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n"), "134 R1"
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
    assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held


@needs_uv
def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
    first run would have, `impact=` and `proposed=` included, on the impact the first run set."""
    root = _repo(tmp_path)
    tree = _ready(root, "retried", "retried's one", impact="breaking")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                     impacts=["001=minor"])  # fmt: skip
    assert code == 0, out
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert message.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=breaking"
    assert _landed_impact(tree) == "minor"


# ---------------------------------------------- a patch round done before its first landing (480)

PATCH_WORDS = "- [x] R1 (person, patch): say more\n"
PATCH_LINE = "Patched (patch-1): R1: say more"


def test_a_gate_rounds_paragraph_names_the_gate_not_the_person(tmp_path) -> None:
    """622: a patch round the landing gate opened, its ask record holding no answers, kept lines
    or directions, has a `Patched (patch-<k>):` paragraph naming the gate and the red record it
    read, never the person; a round opened on the person's words keeps naming them."""
    folder = tmp_path / "622-reopen-drafts"
    (folder / "build").mkdir(parents=True)
    base = f"BASE-TREE: {'a' * 40}\n"
    gate = "OPENED-BY: train 2026-12-27T03:00Z\nCAUSE: gate\n"
    gate += "GATE: 622-reopen-drafts/build/land-1.gate.md attempt 2\n" + base
    factory.patch_path(folder, 1, "ask").write_text(gate, encoding="utf-8")
    line = factory.landing._patched_line(folder, 1, factory.read_patch_ask(folder, 1))
    assert line == (
        "Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)"
    ), line
    assert "person" not in line
    (folder / "decisions.md").write_text("# Decisions\n\n" + PATCH_WORDS, encoding="utf-8")
    factory.patch_path(folder, 2, "ask").write_text("DIRECTION: R1\n" + base, encoding="utf-8")
    line = factory.landing._patched_line(folder, 2, factory.read_patch_ask(folder, 2))
    assert line == "Patched (patch-2): R1: say more", line


def _patched_at_test(root: Path, capsys, monkeypatch, slug: str) -> Path:
    """A change at `stage: test` whose patch round 1, opened on the person's words `R1`, wrote
    `patched.txt` and ended `done`, before any landing commit: the 476 bug's shape (480). The base
    branch names a `[commands] check` the round's gate runs; the evidence judge, which reads a
    session's own stream, is stood in for. Returns its worktree."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "a gate")
    tree = _ready(root, slug, f"{slug}'s one")
    folder, num = _folder(tree), tree.name.split("-")[0]
    (folder / "decisions.md").write_text("# Decisions\n\n" + PATCH_WORDS, encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    code, out = _run(capsys, factory.patch_round.cmd_patch, tree, num, "R1")
    assert code == 0, out
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    report = factory.patch_path(folder, 1, "report")
    report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
    assert code == 0, out
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
    assert out["next"] == "done" and out["recorded"], out
    assert factory.patch_round.patch_unamended(tree, folder) == [1]
    return tree


def _ledger_lines(root: Path, name: str) -> list[str]:
    """The records ledger's lines for change `name`."""
    where = Path(_git(root, "rev-parse", "--git-common-dir"))
    ledger = (where if where.is_absolute() else root / where) / factory.run_records.RECORDS_LEDGER
    return [ln for ln in ledger.read_text(encoding="utf-8").splitlines() if name in ln]


@needs_uv
def test_a_patch_round_done_before_the_first_landing_goes_into_its_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R1, R2: one `land` of a change at `stage: test` with a done patch round makes one
    commit holding the round's edit, the vouched `build/patch-1.amended` naming its paths, and one
    `Patched (patch-1): …` paragraph just before the trailers, the worktree left clean; a second
    `land` changes nothing: HEAD, the message and the ledger's lines all stay."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    folder = _folder(tree)
    before = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    assert _git(tree, "show", "HEAD:patched.txt") == "said more", "the round's edit"
    amended = factory.patch_path(folder, 1, "amended")
    rel = amended.relative_to(tree).as_posix()
    assert _git(tree, "show", f"HEAD:{rel}") == "patched.txt", "the record, committed"
    assert factory.vouched(tree, folder, amended)
    body = _git(tree, "log", "-1", "--format=%B")
    paragraphs = body.split("\n\n")
    assert paragraphs[-2] == PATCH_LINE and paragraphs[-1].startswith("Sdlc-Landed:"), paragraphs
    assert body.count("Patched (patch-") == 1, body
    assert factory.patch_round.patch_unamended(tree, folder) == []

    head, ledger = _git(tree, "rev-parse", "HEAD"), _ledger_lines(tree, tree.name)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD") == head, "a rerun commits nothing"
    assert _git(tree, "log", "-1", "--format=%B") == body
    assert _ledger_lines(tree, tree.name) == ledger, "nothing vouched again"


@needs_uv
def test_a_first_landing_names_no_patched_path_the_base_ignores(
    tmp_path, capsys, monkeypatch
) -> None:
    """519 R5: a file a patch round left that the base ignores, which `ship --leave` keeps out of a
    first landing's commit, isn't in the round's `.amended` record either."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    amended = factory.patch_path(_folder(tree), 1, "amended")
    assert amended.read_text(encoding="utf-8") == "patched.txt\n"


@needs_uv
def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R4: a patched change's landing whose commit git refuses leaves HEAD where it was; the
    rerun, the refusal gone, makes one commit whose message holds the `Patched (patch-1):`
    paragraph once, and the `.amended` record keeps its text and its one ledger line."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    folder = _folder(tree)
    amended = factory.patch_path(folder, 1, "amended")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before
    text = amended.read_text(encoding="utf-8")
    assert text == "patched.txt\n"
    record = amended.relative_to(folder).as_posix()
    mine = [ln for ln in _ledger_lines(tree, tree.name) if json.loads(ln)["record"] == record]
    assert len(mine) == 1, mine
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.count(PATCH_LINE) == 1 and body.split("\n\n")[-2] == PATCH_LINE, body
    assert amended.read_text(encoding="utf-8") == text
    again = [ln for ln in _ledger_lines(tree, tree.name) if json.loads(ln)["record"] == record]
    assert again == mine, "its one ledger line, from the first run"
    assert _git(tree, "status", "--porcelain") == ""


def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
    tmp_path, capsys, monkeypatch
) -> None:
    """268: a landing whose git step meets another git process's `index.lock` refuses naming the
    lock, its record says to rerun the landing, and the train is never told to eject it; with the
    lock gone, the rerun commits. The lock file is never removed by the landing."""
    root = _repo(tmp_path)
    tree = _ready(root, "locked", "locked's one")
    before = _git(tree, "rev-parse", "HEAD")
    told: list[str] = []
    monkeypatch.setattr(factory.train, "_train_fail", lambda r, f, why: told.append(why))
    lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
    lock.write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "index.lock" in out["refusals"][0], out
    assert lock.is_file(), "the landing never removes git's lock"
    assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
    step = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "stop" and factory.landing.LOCK_PLAIN in step["problems"][0], step
    assert _git(tree, "rev-parse", "HEAD") == before
    lock.unlink()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"


def _ship_calls(monkeypatch) -> list[list[str]]:
    """Every `sdlc.py ship` argument list the landing passes, recorded as it runs."""
    calls: list[list[str]] = []
    real = factory._sdlc

    def recording(args, cwd, **kw):
        if args[:1] == ["ship"]:
            calls.append(list(args))
        return real(args, cwd, **kw)

    monkeypatch.setattr(factory, "_sdlc", recording)
    return calls


@needs_uv
def test_the_landing_pins_every_ship_and_preflight_and_never_close(
    tmp_path, capsys, monkeypatch
) -> None:
    """269 R2, R4: the landing's `preflight` and both its `ship` calls (the `stage: test` path, and
    the rerun after a failed commit) are pinned to the factory's own version; its `close` is
    never pinned, so close's handoff to main's script and then the merged one still runs."""
    root = _repo(tmp_path)
    tree = _ready(root, "pinned", "pinned's one")
    calls: list[tuple[str, bool]] = []
    real = factory._sdlc

    def recording(args, cwd, *, pinned=False):
        calls.append((args[0], pinned))
        return real(args, cwd, pinned=pinned)

    monkeypatch.setattr(factory, "_sdlc", recording)
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    _stack(root, tree, capsys, "person")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0, out
    ships = [p for c, p in calls if c == "ship"]
    assert ships == [True, True], calls
    assert any(c == "preflight" for c, _ in calls), calls
    assert all(p for c, p in calls if c in sdlc.OWN_SCRIPT_CMDS), calls
    assert ("close", False) in calls and ("close", True) not in calls, calls


@needs_uv
@pytest.mark.real_processes
def test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory(tmp_path, capsys) -> None:
    """269 R3: in a repo laid out as the plugin's own, a change whose own `scripts/sdlc.py` makes
    `ship` refuse without a flag only it knows still lands through the factory's landing: the
    landing's `ship` runs the factory's own version, and the change's copy never runs."""
    root = _repo(tmp_path)
    _plugin(root, "sdlc", "1.0.0")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text("# main's copy\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "laid out as the plugin's own")
    assert sdlc._own_repo(root)
    tree = _ready(root, "new-flag", "new-flag's one")
    marker = tmp_path / "the-change-s-own-ran"
    (tree / "scripts" / "sdlc.py").write_text(
        "import sys\n"
        "from pathlib import Path\n"
        f"Path({str(marker)!r}).write_text('ran', encoding='utf-8')\n"
        "if sys.argv[1:2] == ['ship'] and '--a-flag-only-the-change-knows' not in sys.argv:\n"
        "    print('⚠  ship needs --a-flag-only-the-change-knows', file=sys.stderr)\n"
        "    sys.exit(1)\n",
        encoding="utf-8",
    )
    _resnap(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert not marker.exists(), "the change's own sdlc.py ran for the landing"
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "scripts/sdlc.py" in committed, committed


def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:
    """269 R2: each `factory._sdlc([...])` call in `landing.py` whose command `sdlc.py` would
    hand to a change's own script passes `pinned=True`, so a call added later can't reopen the
    split between main's landing and the change's `ship`. 500 R8: read across `landing.py` and
    the two modules that left it, `train.py` and `patch_round.py`."""
    import ast

    scripts = ROOT / "plugins" / "factory" / "scripts"
    found, unpinned = [], []
    for file in ("landing.py", "train.py", "patch_round.py"):
        source = (scripts / file).read_text(encoding="utf-8")
        for node in ast.walk(ast.parse(source)):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
                continue
            if node.func.attr != "_sdlc" or not node.args or not isinstance(node.args[0], ast.List):
                continue
            first = node.args[0].elts[:1]
            name = first[0].value if first and isinstance(first[0], ast.Constant) else None
            if name not in sdlc.OWN_SCRIPT_CMDS:
                continue
            found.append(name)
            pinned = [k for k in node.keywords if k.arg == "pinned"]
            if not (pinned and isinstance(pinned[0].value, ast.Constant) and pinned[0].value.value):
                unpinned.append(f"{file}: {name} at line {node.lineno}")
    assert sorted(found) == ["preflight", "ship", "ship"], found
    assert unpinned == [], unpinned


def _flags(args: list[str], flag: str) -> list[str]:
    """The paths `args` passes `flag`, each joined to it as `--flag=PATH`."""
    return [a.removeprefix(f"{flag}=") for a in args if a.startswith(f"{flag}=")]


@needs_uv
def test_land_commits_the_builds_new_file_and_refuses_a_stray(tmp_path, capsys, monkeypatch):
    """246 R7: the build's new file, in its newest round's snapshot, is added; a file written after
    the snapshot refuses the ship step, a person's landing included, named, with nothing staged or
    stamped (revised at ship, F8: left out, it would stop the train at its next step and at close).
    R8: a rerun after a failed commit passes the same flags, and commits what the first run would
    have."""
    root = _repo(tmp_path)
    tree = _ready(root, "strays", "strays' one")
    folder = _folder(tree)
    (tree / "drafts.py").write_text("x = 1\n", encoding="utf-8")
    _resnap(tree)
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    calls = _ship_calls(monkeypatch)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "drafts.py" not in out["refusals"][0], out
    assert calls == [] and _git(tree, "diff", "--cached", "--name-only") == ""
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")
    (tree / "tool.lock").unlink()
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    first, rerun = calls
    assert (_flags(first, "--add"), _flags(first, "--leave")) == (["drafts.py"], [])
    # The first run staged drafts.py, so the rerun's ship stages it as a tracked edit.
    assert _flags(rerun, "--add") == [] and _flags(rerun, "--leave") == [], rerun
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "drafts.py" in committed, committed
    assert _git(tree, "status", "--porcelain") == ""


def _round(tree: Path, k: int, writes: dict[str, str], end: str = "done") -> None:
    """Patch round `k` on change `tree` at `stage: test`: its ask record as `cmd_patch` writes it,
    every untracked path outside the folder listed, then `writes` written and the round ended
    `end`, its records as `_record_patch_end()` leaves them (733)."""
    folder = _folder(tree)
    work = factory.work_rel(tree) + "/"
    there = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []
    text = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    text += "".join(f"UNTRACKED: {p}\n" for p in sorted(there) if not p.startswith(work))
    ask = factory.patch_path(folder, k, "ask")
    ask.parent.mkdir(parents=True, exist_ok=True)
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")
    for name, said in writes.items():
        (tree / name).write_text(said, encoding="utf-8", newline="\n")
    ended = {"round": k, "next": end, "why": "red", "review": {"due": False}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None


@needs_uv
@pytest.mark.parametrize("when", ["before", "between"])
def test_a_stray_there_as_a_patch_round_opened_is_refused(tmp_path, capsys, when) -> None:
    """733: an untracked file there as a patch round opened, which neither the build nor an
    earlier round wrote, is refused by name at the landing, in the words a landing with no patch
    round uses, whether it was there before the first round or dropped between two; the file the
    first round wrote is no stray."""
    root = _repo(tmp_path)
    tree = _ready(root, "strays", "strays' one")
    if when == "before":
        (tree / "scratch.txt").write_text("mine\n", encoding="utf-8")
    _round(tree, 1, {"patched.txt": "said more\n"})
    if when == "between":
        (tree / "scratch.txt").write_text("mine\n", encoding="utf-8")
        _round(tree, 2, {"patched.txt": "said it better\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    said = "untracked outside the change's folder, not in the build's snapshot: scratch.txt"
    assert out["refusals"][0] == said, out
    assert "stage: test" in (_folder(tree) / "intent.md").read_text(encoding="utf-8")


@needs_uv
@pytest.mark.parametrize("first", ["done", "stop"])
def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
    """733: a file an earlier patch round wrote, done or stopped, is still the rounds' own though
    it is untracked as the next round opens: the landing commits it."""
    root = _repo(tmp_path)
    tree = _ready(root, "rounds", "rounds' one")
    _round(tree, 1, {"made.txt": "made\n"}, end=first)
    _round(tree, 2, {"made.txt": "made again\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:made.txt") == "made again"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_land_adds_a_build_file_whose_name_needs_quoting(tmp_path, capsys) -> None:
    """246, F9 at ship: the snapshot is read with `-z`, so a new file whose name git would quote
    (non-ASCII, or starting with `-`) matches `git status -z`'s raw name and is added, joined to
    its flag (`--add=PATH`), never refused as a stray nor read as an option."""
    root = _repo(tmp_path)
    tree = _ready(root, "quoted", "quoted's one")
    for name in ("naïve.py", "-x.py"):
        (tree / name).write_text("x = 1\n", encoding="utf-8")
    _resnap(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    committed = _git(tree, "-c", "core.quotePath=off", "show", "--name-only", "--format=", "HEAD")
    assert {"naïve.py", "-x.py"} <= set(committed.splitlines()), committed


@needs_uv
def test_land_without_a_snapshot_refuses_an_untracked_path(tmp_path, capsys) -> None:
    """246 R8: an untracked path outside the change's own files, with no snapshot of the newest
    build round to say whether the build wrote it, refuses the ship step, naming the path:
    nothing staged, nothing stamped."""
    root = _repo(tmp_path)
    tree = _ready(root, "unsnapped", "unsnapped's one")
    folder = _folder(tree)
    factory.snapshot_path(folder, 1).unlink()
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "snapshot" in out["refusals"][0], out
    assert _git(tree, "diff", "--cached", "--name-only") == ""
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")


REGISTER = """# Ideas

> The register.

## [2026-11-17-1] [nit] A nit no change names

Paths: README.md

## [2026-11-17-11] [nit] A nit the change takes in

Paths: README.md

## [2026-11-17-2] [nit] A nit the Problem only cites

Paths: README.md

## [2026-11-17-12] [idea] An idea that stays
"""


@needs_uv
def test_a_landing_retires_the_nits_its_intent_names(tmp_path, capsys) -> None:
    """2026-11-17-32, 134 R3: a change whose intent names an open nit by id lands with a `Retire`
    line for it in its `entries.md` and a `Retired nits:` paragraph, and close deletes it from the
    register, as for `/sdlc:ship`. An id is matched whole: `2026-11-17-1` is not named by
    `2026-11-17-11`, and stays."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "tidy", "tidy's one")
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intent.read_text(encoding="utf-8").replace(
        "## Problem\n", "## Problem\n\nAs 2026-11-17-2 was, by an earlier change.\n"
    )
    headings = [ln for ln in text.splitlines() if ln.startswith("## ")]
    assert headings[-1] == "## Approach", "what's appended below is in the Approach"
    intent.write_text(text + "\nNits taken in: 2026-11-17-11.\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
    # 134 R3: the branch's register keeps the nit; its `entries.md` retires it at close.
    assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n")
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md").splitlines()
    assert held[0] == f"# {tree.name} — entries"
    assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held
    assert factory.landing.retired_ids(_folder(tree)) == ["2026-11-17-11"]
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "2026-11-17-11" not in register and "A nit the change takes in" not in register
    assert "## [2026-11-17-1] [nit] A nit no change names" in register, "matched whole"
    assert "## [2026-11-17-2] [nit] A nit the Problem only cites" in register, "the Approach only"
    assert "## [2026-11-17-12] [idea] An idea that stays\n" in register
    assert "Paths: README.md\n\n## [2026-11-17-12]" in register, "heading to the next heading"


def test_the_landings_nits_are_the_ones_sdlc_reads(tmp_path) -> None:
    """`named_nits()` reads the register with a copy of `sdlc.py`'s parsing: the same `[nit]`
    entries, a fenced example never one, every id on the `Nits taken in:` line (181 R3)."""
    sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    text = (
        REGISTER
        + "\n```\n## [2026-11-17-13] [nit] An example\n```\n\n##  [2026-11-17-14]  [nit] Spaced\n"
    )
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
    folder = tmp_path / ".sdlc" / "work" / "001-tidy"
    folder.mkdir()
    ids = [e["id"] for e in sdlc.parse_entries(text)]
    approach = "## Approach\n\nNits taken in: " + " ".join([*ids, "2026-11-17-13"]) + "\n"
    (folder / "intent.md").write_text(approach, encoding="utf-8")
    theirs = [e["id"] for e in sdlc.parse_entries(text) if e["status"] == "nit"]
    assert (
        factory.named_nits(tmp_path, folder)
        == theirs
        == ["2026-11-17-1", "2026-11-17-11", "2026-11-17-2", "2026-11-17-14"]
    )


@needs_uv
def test_a_nit_named_but_not_taken_in_stays(tmp_path, capsys) -> None:
    """181 R1: an Approach that names one open nit in prose, as left to a later change, and
    another on a `Nits taken in:` line retires only the second; the first is still in the
    register after close."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "picky", "picky's one")
    intent = _folder(tree) / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8")
        + "\n2026-11-17-1 is left to a later change; none of it is taken in here.\n"
        + "\nNits taken in: 2026-11-17-11\n",
        encoding="utf-8",
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md").splitlines()
    assert [ln for ln in held if ln.startswith("Retire ")] == [
        f"Retire 2026-11-17-11: taken in by {tree.name}"
    ], held
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "## [2026-11-17-1] [nit] A nit no change names" in register, "named, not taken in"
    assert "2026-11-17-11" not in register


def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    """181 R2: the marker as a plain line, a list item, a bold lead, in any case, and a wrapped
    continuation; ids matched whole; a marker under `## Problem` retires nothing."""
    _taken_in_forms(tmp_path, factory.named_nits)


def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
    """230 R9: `sdlc.py`'s `nits_taken_in()`, its copy of the factory's `Nits taken in:` reader,
    which `inbox-commit` asks before it retires a nit, reads every one of the factory's cases as
    the factory does."""
    ids = [e["id"] for e in sdlc.parse_entries(REGISTER)]

    def both(root: Path, folder: Path) -> list[str]:
        theirs, ours = factory.named_nits(root, folder), sdlc.nits_taken_in(folder, ids)
        assert ours == theirs
        return ours

    _taken_in_forms(tmp_path, both)
    for name in ("NIT_SECTIONS", "TAKEN_RE", "LIST_ITEM_RE"):
        assert getattr(sdlc, name) == getattr(factory, name), name


def _taken_in_forms(tmp_path: Path, read) -> None:
    """The cases of the `Nits taken in:` line, read by `read(root, folder)`."""
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    folder = tmp_path / ".sdlc" / "work" / "001-tidy"
    folder.mkdir()
    intent = folder / "intent.md"

    def named(approach: str, problem: str = "") -> list[str]:
        intent.write_text(f"## Problem\n\n{problem}\n\n## Approach\n\n{approach}\n")
        return read(tmp_path, folder)

    assert named("Nits taken in: 2026-11-17-11") == ["2026-11-17-11"]
    assert named("- Nits taken in: 2026-11-17-2") == ["2026-11-17-2"]
    assert named("* **Nits taken in:** 2026-11-17-2") == ["2026-11-17-2"]
    assert named("**nits TAKEN in:** 2026-11-17-2") == ["2026-11-17-2"]
    wrapped = "- Nits taken in: 2026-11-17-11,\n  2026-11-17-2\n2026-11-17-1 is not\n"
    assert named(wrapped) == ["2026-11-17-11", "2026-11-17-2"], "up to an unindented line"
    assert named("Nits taken in: 2026-11-17-11\n\n  2026-11-17-1") == ["2026-11-17-11"], "blank"
    assert named("Nits taken in: 2026-11-17-11") == ["2026-11-17-11"], "never -1 by -11"
    # 185 R18: an indented list item ends the line's continuation; a plain wrap is still read.
    left_out = "Nits taken in: 2026-11-17-11\n  - 2026-11-17-1 is left out"
    assert named(left_out) == ["2026-11-17-11"], "a sub-bullet naming an id retires nothing"
    for item in ("  * 2026-11-17-1 later", "  + 2026-11-17-1 later", "  1. 2026-11-17-1 later"):
        assert named(f"Nits taken in: 2026-11-17-11\n{item}") == ["2026-11-17-11"], item
    assert named("Nits taken in: 2026-11-17-11,\n  2026-11-17-1") == [
        "2026-11-17-1",
        "2026-11-17-11",
    ], "a plain wrap still continues it"
    assert named("2026-11-17-11 and 2026-11-17-2, in prose") == []
    assert named("", problem="Nits taken in: 2026-11-17-11") == [], "the Problem retires nothing"
    (folder / "spec.md").write_text("## Requirements\n\nR1. Nits taken in: 2026-11-17-1\n")
    assert named("") == [], "a marker mid-line is no marker"
    (folder / "spec.md").write_text("## Requirements\n\nNits taken in: 2026-11-17-1\n")
    assert named("") == ["2026-11-17-1"], "the spec's Requirements"


@needs_uv
def test_a_landings_record_never_takes_in_a_path_outside_its_folder(tmp_path, capsys) -> None:
    """R2: anything uncommitted outside the change's folder is not the landing's record. The
    train's stack and `land --close` each refuse, naming it, and amend nothing."""
    root = _repo(tmp_path)
    tree = _ready(root, "strayed", "strayed's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", []), out
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "costs.jsonl").write_text("{}\n", encoding="utf-8")
    (tree / "stray.txt").write_text("not the landing's\n", encoding="utf-8")
    head = _git(tree, "rev-parse", "HEAD")
    (root / "moved.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "moved.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    _train(root, capsys, [tree])
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head and tree.exists(), "nothing amended or closed"
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "eject", "a failure of its own"


@needs_uv
def test_a_landing_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
    """405: the base ignores `gen/` by a line it added after the change branched. A file there,
    untracked in the change's worktree, neither refuses nor is staged by `land`, nor refuses the
    train's `stack`, and stays where it is; a file the base doesn't ignore refuses each as before,
    and a tracked file under `gen/` is still a tracked edit."""
    root = _repo(tmp_path)
    (root / "gen").mkdir()
    (root / "gen" / "kept.txt").write_text("tracked\n", encoding="utf-8")
    _git(root, "add", "gen/kept.txt")
    _git(root, "commit", "-q", "-m", "a tracked file under gen/")
    tree = _ready(root, "ignored", "ignored's one")
    folder = _folder(tree)
    with (root / ".gitignore").open("a", encoding="utf-8", newline="\n") as f:
        f.write("gen/\n")
    _git(root, "commit", "-q", "-am", "the base ignores gen/")
    generated = tree / "gen" / "out" / "big.bin"
    generated.parent.mkdir(parents=True)
    generated.write_text("gate output\n", encoding="utf-8")
    assert "gen/out/big.bin" in _git(tree, "status", "--porcelain", "--untracked-files=all")
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    # The person's landing: a file written since the review is a signal that takes an `auto` one
    # from the script, whatever the base ignores.
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "gen/" not in out["refusals"][0], out
    (tree / "tool.lock").unlink()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert not [p for p in committed if p.startswith("gen/")], committed
    assert generated.is_file(), "the landing deletes nothing"
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "costs.jsonl").write_text("{}\n", encoding="utf-8")
    (root / "moved.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "moved.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    _train(root, capsys, [tree])
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    head = _git(tree, "rev-parse", "HEAD")
    for stray in ("keep.bin", "gen/kept.txt"):
        (tree / stray).write_text("not the landing's\n", encoding="utf-8")
        code, out = _run(
            capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"]
        )
        assert code == 1 and out["refusals"][0] == (
            f"uncommitted outside the change's folder: {stray}"
        ), out
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
        if stray == "keep.bin":
            (tree / stray).unlink()
        else:
            _git(tree, "checkout", "--", stray)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert (code, out["state"]) == (0, "stacked"), out
    assert generated.is_file(), "the landing deletes nothing"
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert not [p for p in committed if p.startswith("gen/")], committed


def test_the_landings_resolutions_are_the_ones_sdlc_reads(tmp_path) -> None:
    """R14, 515 R7: the landing's `conflicts_resolved()` reads `conflicts.md` as `sdlc.py`'s
    `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
    once, in order."""
    sdlc = _load("sdlc_for_resolutions", ROOT / "scripts" / "sdlc.py")
    (tmp_path / "conflicts.md").write_text(
        "# Conflicts\n\n## 2026-11-17 onto main abc1234\n\n- README.md\n-  src/a b.py \n\n"
        "## 2026-11-18 onto main def5678\n\n- README.md\n- docs/x.md\nnot a path\n",
        encoding="utf-8",
    )
    theirs = sdlc.conflicts_resolved(tmp_path)
    assert (
        factory.landing.conflicts_resolved(tmp_path)
        == theirs
        == ["README.md", "src/a b.py", "docs/x.md"]
    )
    assert factory.landing.conflicts_resolved(tmp_path / "none") == sdlc.conflicts_resolved(
        tmp_path / "none"
    )


def _gated(tmp_path: Path) -> Path:
    """A scratch repo whose base branch names a check, `true`."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a gate")
    return root


def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    lines = [f"VERDICT: {verdict}", *(f"- CHANGE: {c}" for c in changes)]
    evidence = (
        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
    )
    return "\n".join(lines) + "\n" + evidence


@needs_uv
def test_a_landing_resolution_counts_until_its_review_passes(tmp_path, capsys) -> None:
    """R11: a resolution made while landing is a signal until `land-verdicts` for its round says
    `pass`: missing a reviewer, or with a change the arbiter kept, it still asks. Once passed it
    stays passed when the landing's own record moves `HEAD`. A marker with no round, written
    before the round was recorded, always asks."""
    root = _gated(tmp_path)
    tree = _ready(root, "resolved", "resolved's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    reviews = folder / "reviews" / "land-1"
    reviews.mkdir(parents=True)
    marker = folder / "runs" / "land-resolved"
    marker.parent.mkdir(exist_ok=True)
    marker.write_text("land-1\nREADME.md\n", encoding="utf-8")
    cfg = factory.load_config(tree)[0]
    said = "a conflict was resolved while landing"

    def asks() -> bool:
        return said in factory.landing.land_signals(folder, tree, "READY", cfg)[0]

    assert asks(), "before any review"
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"]) == (0, "PASS"), out
    roles = factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]
    assert len(roles) > 1, roles
    for role in roles[1:]:
        (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    assert asks(), f"while {roles[0]} is missing"
    (reviews / f"{roles[0]}.md").write_text(
        _verdict(roles[0], "CHANGES", ("README.md:1: keep both",)), encoding="utf-8"
    )
    _recorded(reviews / f"{roles[0]}.md")
    (reviews / "verified.md").write_text(
        f"- KEPT: {roles[0]}: README.md:1: keep both\n", encoding="utf-8"
    )
    assert asks(), "with a change the arbiter kept"
    (reviews / "verified.md").unlink()
    (reviews / f"{roles[0]}.md").write_text(_verdict(roles[0]), encoding="utf-8")
    _recorded(reviews / f"{roles[0]}.md")
    assert not asks(), "every reviewer at the run's depth passed it"
    assert factory.landing._amend_record(tree, folder) is None
    assert not asks(), "the landing's own record moved HEAD: the pass still stands"
    marker.write_text("README.md\n", encoding="utf-8")
    assert asks(), "a marker without a round"


@needs_uv
def test_a_resolution_the_build_reviewed_is_no_signal_and_one_after_it_is(tmp_path, capsys) -> None:
    """R13: a resolution `sdlc.py resolve` recorded in `conflicts.md` was seen when every file it
    names hashes now as the newest complete build round's snapshot does. With no complete round it
    asks; resolved before the round's snapshot it doesn't; edited after it, it asks. A file it
    names that neither the snapshot nor the change touches counts as unchanged."""
    root = _gated(tmp_path)
    tree = _ready(root, "rebuilt", "rebuilt's one", reviewed=False)
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "conflicts.md").write_text(
        "# Conflicts\n\n## 2026-11-17 onto main abc1234\n\n- README.md\n- untouched.txt\n",
        encoding="utf-8",
    )
    cfg = factory.load_config(tree)[0]
    said = "a conflict resolved by sdlc.py resolve after the last review round"

    def asked() -> list[str]:
        return [
            s
            for s in factory.landing.land_signals(folder, tree, "READY", cfg)[0]
            if s.startswith(said)
        ]

    assert asked() == [f"{said}: README.md, untouched.txt"], "no complete round saw it"
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_snapshot, tree, "001", 1)
    assert code == 0, out
    roles = factory._rounds_at_depth(tree, folder, cfg)[2]["reviewers"]
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in roles:
        (folder / "reviews" / "round-1" / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    assert asked() == [], "the round's reviewers read the resolution as it stands"
    (tree / "README.md").write_text("rebuilt's one, edited after\ntwo\nthree\n", encoding="utf-8")
    assert asked() == [f"{said}: README.md"], "edited after the round's snapshot"


@needs_uv
def test_an_auto_landing_never_closes_over_a_resolution_no_review_passed(tmp_path, capsys) -> None:
    """R15: the gate's rule is the script's at the close too. A change committed `by=auto` whose
    landing resolution no review has passed is refused, naming it; once every reviewer at the
    run's depth passes it, the close merges."""
    root = _repo(tmp_path)
    tree = _ready(root, "hasty", "hasty's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    reviews = folder / "reviews" / "land-1"
    reviews.mkdir(parents=True)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "a conflict was resolved while landing" in out["refusals"][0], out
    assert tree.exists() and _git(root, "log", "-1", "--format=%s", "main") == "init"
    cfg = factory.load_config(tree)[0]
    for role in factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]:
        (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out


# ---------------------------------------------------------------- checks and cases, behind the yes


@needs_uv
def test_the_accept_digest_leaves_out_what_the_base_ignores(tmp_path) -> None:
    """422: a file the base branch's committed rules ignore, written after the build (a gate's
    output), leaves the build's acceptance digest as it was, by `_unlanded()`'s rule; a file the
    base doesn't ignore moves it, as before."""
    root = _repo(tmp_path)
    tree = _ready(root, "digest", "digest's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    build = factory.accept_build(tree, folder)
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    assert "out/" in _git(tree, "status", "--porcelain"), "untracked in the change's own rules"
    assert factory.accept_build(tree, folder) == build, "ignored gate output never counts"
    (tree / "other.txt").write_text("by hand\n", encoding="utf-8")
    assert factory.accept_build(tree, folder) != build, "an unignored file still counts"


@needs_uv
def test_factory_accept_records_sdlc_accepts_verdict(tmp_path, capsys) -> None:
    """103 R4: `factory.py accept` runs `sdlc.py accept` and records its verdict on the build as it
    stands, in the gate file's shape; the record never changes the build it records."""
    root = _repo(tmp_path)
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    build = factory.accept_build(tree, folder)
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-accept.md")
    assert out["passed"] is True, "accept's own JSON passes through"
    record = folder / "build" / "land-accept.md"
    assert record.read_text(encoding="utf-8").startswith("ACCEPT: PASS\n")
    assert factory.read_gate_file(record)["attempts"] == [
        {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
         "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
         "bisects": None, "source": None, "tail": []}
    ]  # fmt: skip
    assert factory.accept_build(tree, folder) == build, "the record is outside what it records"
    # 619: each check's line keeps its seconds, which read back as `sdlc.py accept` gave them.
    text = record.read_text(encoding="utf-8")
    assert re.search(r"(?m)^- It runs: exit 0, passed, \d+(\.\d+)?s$", text), text
    assert factory.run_records.accept_check_times(text) == [
        {"name": c["name"], "seconds": c["seconds"]} for c in out["checks"]
    ] and isinstance(out["checks"][0]["seconds"], float)

    (folder / "checks.md").write_text(CHECKS.replace("true", "pwd; false"), encoding="utf-8")
    code, said, _ = factory._sdlc(["accept", tree.name], tree)
    assert code == 1 and said["passed"] is False
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (1, "FAIL")
    text = record.read_text(encoding="utf-8")
    assert text.startswith("ACCEPT: FAIL\n") and "## Attempt 2" in text
    assert "- It runs: exit 1, failed" in text
    assert str(tree) not in text and "<path-to-clone>" in text, "no path of this machine's"
    attempts = factory.read_gate_file(record)["attempts"]
    assert [a["verdict"] for a in attempts] == ["PASS", "FAIL"]
    assert attempts[1]["build"] != build, "checks.md is part of the build"
    assert factory.landing._accept_state(tree, folder) == "FAIL"
    (tree / "README.md").write_text("changed again\n", encoding="utf-8")
    assert factory.landing._accept_state(tree, folder) is None, "a new build needs a new run"


# ------------------------------------------ checks cleared before ready (308 R6, R7, R11, R12)


def _staged(folder: Path, stage: str) -> None:
    """The change moved to `stage`, as `factory.py stage` leaves its intent."""
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8")
    now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
    intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")


def _at_build(root: Path, slug: str, checks: str | None = CHECKS) -> tuple[Path, Path]:
    """A change whose decision is in, still at `stage: build`, with `checks` as its `checks.md`."""
    tree = _ready(root, slug, f"{slug}'s one")
    folder = _folder(tree)
    _staged(folder, "build")
    if checks is not None:
        (folder / "checks.md").write_text(checks, encoding="utf-8")
    return tree, folder


@needs_uv
def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    """308 R6: the build's digest is the same at `stage: build` and `stage: test`, so an attempt
    recorded during the build reads `PASS` once the change is handed back, and once ship stamped
    it with its commit not made (round 6); after the commit it is the commit, as before."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "early")
    at_build = factory.accept_build(tree, folder)
    assert at_build != factory.landed_build(tree), "the uncommitted build, never HEAD"
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    _staged(folder, "test")
    assert factory.accept_build(tree, folder) == at_build
    assert factory.landing._accept_state(tree, folder) == "PASS"
    _staged(folder, "shipped")
    assert factory.accept_build(tree, folder) == at_build, "stamped, not yet committed"
    _git(tree, "add", "-A")
    _git(tree, "commit", "-qm", "landed")
    assert factory.accept_build(tree, folder) == factory.landed_build(tree)


@needs_uv
def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    """308 R7: every check on the read-only list: run through `sdlc.py accept`, the attempt
    recorded and vouched on the build as it stands; no landing step or landing time written,
    and one `checks` row in `runs/ready-waits.jsonl`. A failing run is a `FAIL`, exit 0."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "prechecked", CHECKS.replace("true", "grep -q four README.md"))
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"], out["ran"]) == (0, "FAIL", True), "README has no four"
    (folder / "checks.md").write_text(CHECKS.replace("true", "grep -q three README.md"), "utf-8")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    record = folder / "build" / "land-accept.md"
    attempts = factory.read_gate_file(record)["attempts"]
    assert [a["verdict"] for a in attempts] == ["FAIL", "PASS"]
    assert attempts[-1]["build"] == factory.accept_build(tree, folder)
    assert factory.vouched(tree, folder, record)
    assert (
        not (folder / factory.run_records.LAND_STEP).exists()
        and not (folder / factory.run_records.LAND_TIMES).exists()
    )
    rows = [
        json.loads(line)
        for line in (folder / factory.run_records.READY_WAITS).read_text().splitlines()
    ]
    assert len(rows) == 2 and {r["cause"] for r in rows} == {"checks"}
    assert all(r["since"] <= r["until"] for r in rows)


@needs_uv
def test_precheck_runs_checks_in_the_prescribed_shapes(tmp_path, capsys) -> None:
    """652 R8: checks in the three shapes `templates/checks.md` prescribes (a token, a phrase a
    rewrap split, an absence) pass the read-only list, so the precheck runs them unattended and
    records a `PASS` the landing reads on the build as it stands: no `accept` before the commit."""
    root = _repo(tmp_path)
    shapes = (
        _named("Token", "grep -qF 'three' README.md")
        + _named("Phrase", "grep -qzE 'one[[:space:]]+two' README.md")
        + _named("Absent", "grep -cF 'four' README.md | grep -qx 0")
    )
    tree, folder = _at_build(root, "shaped", f"# Checks\n\n> Acceptance checks.\n\n{shapes}")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["ran"], out["verdict"]) == (0, True, "PASS"), out
    assert factory.landing._accept_state(tree, folder) == "PASS"


def _unclocked(text: str) -> str:
    """An accept record with each check line's seconds (619) taken out, for a test of the rest of
    its text, which no clock moves."""
    return re.sub(r"(?m)^(- .+: (?:exit \S+, (?:passed|failed)|timed out after \d+s)), [\d.]+s",
                  r"\1", text)  # fmt: skip


def _named(name: str, command: str, why: str = "") -> str:
    """A `checks.md` section, `why` its prose."""
    return f"## {name}\n\n{why}\n\n```sh\n{command}\n```\n"


@needs_uv
@pytest.mark.parametrize("cmd", ["accept", "precheck"])
def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, monkeypatch, cmd) -> None:
    """529 R8: a run only a timeout kept from passing is a `FAIL` whose header names each check
    that ran out and its limit, and whose check line says so; `accept` and `precheck` both say it
    in their JSON, and `precheck` still exits 0. One real failure and the header line is gone,
    the timed-out check's own line as it was. The next attempt that passes says neither."""
    root = _repo(tmp_path)
    # Each hanging check held to a fifth of a second through the real kill, its own limit still
    # the one recorded (670 R20).
    real = sdlc._communicate_whole

    def hung(proc, timeout):
        return real(proc, 0.2 if "tail -f" in proc.args[-1] else timeout)

    monkeypatch.setattr(sdlc, "_communicate_whole", hung)
    slow = [_named("It hangs", "tail -f README.md", "Timeout: 1"),
            _named("So does it", "tail -f README.md", "Timeout: 2")]  # fmt: skip
    tree, folder = _at_build(root, "slow", "# Checks\n\n> x.\n\n" + "\n".join(slow))
    fn, code_ = (factory.cmd_accept, 1) if cmd == "accept" else (factory.landing.cmd_precheck, 0)
    code, out = _run(capsys, fn, tree, "001")
    assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", True), out
    record = folder / "build" / "land-accept.md"
    text = _unclocked(record.read_text(encoding="utf-8"))
    by = "By: precheck\n" if cmd == "precheck" else ""
    head = (f"ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: "
            f"{factory.accept_build(tree, folder)}\n{by}"
            "Timed out: It hangs (1s), So does it (2s)\n\n"
            "- It hangs: timed out after 1s\n")  # fmt: skip
    assert text.startswith(head) and "\n- So does it: timed out after 2s\n" in text, text
    assert "exit None" not in text and factory.vouched(tree, folder, record)
    [attempt] = factory.read_gate_file(record)["attempts"]
    assert attempt["timed_out"] == "It hangs (1s), So does it (2s)", attempt

    broke = _named("It broke", "grep -q nowhere README.md")
    (folder / "checks.md").write_text(f"# Checks\n\n> x.\n\n{slow[0]}\n{broke}", encoding="utf-8")
    code, out = _run(capsys, fn, tree, "001")
    assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", False), out
    second = _unclocked(record.read_text(encoding="utf-8")).split("## Attempt 2")[1]
    assert "Timed out:" not in second and "- It hangs: timed out after 1s\n" in second, second
    assert "- It broke: exit 1, failed\n" in second, second
    assert factory.read_gate_file(record)["attempts"][1]["timed_out"] is None


@needs_uv
def test_a_record_with_no_timeout_reads_as_it_did(tmp_path, capsys) -> None:
    """529 R10: with no check out of time, a passing and a failing attempt are byte for byte what
    they were before a check could time out, but for each check's seconds (619)."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "plain", CHECKS.replace("true", "echo three"))
    first = factory.accept_build(tree, folder)
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    passed = (
        f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
    )
    assert _unclocked(record.read_text(encoding="utf-8")) == f"ACCEPT: PASS\n\n{passed}"
    (folder / "checks.md").write_text(
        CHECKS.replace("true", "touch left.txt; exit 3") + _named("Holds", "true"), "utf-8"
    )
    second = factory.accept_build(tree, folder)
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    assert _unclocked(record.read_text(encoding="utf-8")) == (
        f"ACCEPT: FAIL\n\n{passed}\n## Attempt 2\n\nVerdict: FAIL\nBuild: {second}\n\n"
        "- It runs: exit 3, failed, left ?? left.txt\n    (no output)\n"
        "- Holds: exit 0, passed\n    (no output)\n"
    )


@pytest.mark.parametrize(
    ("listed", "limit"),
    [
        ([1800, 1800, 1800], 3 * 1800 + 600),
        ([300], 3600),
        (None, 3600),
    ],
    ids=["three-raised", "one-default", "unread"],
)
def test_an_accept_is_given_the_time_its_checks_may_take(
    tmp_path, monkeypatch, listed, limit
) -> None:
    """529 R14: the outer limit on `sdlc.py accept` is the larger of `SDLC_TIMEOUT` and the sum of
    its checks' own limits and ten minutes, so it never cuts off checks each within its limit; it
    stays `SDLC_TIMEOUT` when the checks can't be read."""
    folder = tmp_path / ".sdlc" / "work" / "001-x"
    folder.mkdir(parents=True)
    given = {}

    def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
        if args[0] == "checks":
            found = None if listed is None else {"checks": [{"timeout": n} for n in listed]}
            return (0 if found else 1), found, ""
        given[args[0]] = timeout
        return 1, None, "stopped here"

    monkeypatch.setattr(factory, "_sdlc", fake)
    monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
    assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]
    assert given == {"accept": limit}


def test_sdlc_is_run_under_the_time_it_is_given(tmp_path, monkeypatch) -> None:
    """529 R14: `_sdlc()` hands its `timeout` to the process it starts, an hour without one."""
    seen = []

    def run(argv, **kwargs):
        seen.append(kwargs["timeout"])
        return subprocess.CompletedProcess(argv, 0, "{}", "")

    monkeypatch.setattr(factory, "sdlc_path", lambda: (tmp_path / "sdlc.py", None))
    monkeypatch.setattr(factory.subprocess, "run", run)
    real = getattr(factory._sdlc, "__wrapped__", factory._sdlc)
    real(["accept", "001"], tmp_path, timeout=6000)
    real(["ship", "001"], tmp_path)
    assert seen == [6000, factory.SDLC_TIMEOUT] and factory.SDLC_TIMEOUT == 3600


@needs_uv
def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    """308 R7: a check off the read-only list runs nothing; a held attempt, vouched, on the build
    as it stands, with why, which no reader takes for a verdict; exit 0, and no wait row."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    tree, folder = _at_build(root, "offlist", CHECKS.replace("true", f"touch {marker}"))
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None and "touch" in out["held"], out
    assert not marker.exists(), "nothing ran"
    record = folder / "build" / "land-accept.md"
    text = record.read_text(encoding="utf-8")
    assert "touch" in text and factory.vouched(tree, folder, record)
    [attempt] = factory.read_gate_file(record)["attempts"]
    assert attempt["verdict"] is None and attempt["build"] == factory.accept_build(tree, folder)
    [core] = sdlc.run_records.gate_attempts(record)
    assert core["verdict"] is None
    assert factory.landing._accept_state(tree, folder) is None
    assert not (folder / factory.run_records.READY_WAITS).exists()
    assert not (folder / factory.run_records.LAND_STEP).exists()


@needs_uv
def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
    """308 R7: every check is judged: a read-only one first and an off-list one second is held,
    naming the second, and neither runs."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    two = CHECKS + f"\n## It writes\n\n```sh\ntouch {marker}\n```\n"
    tree, folder = _at_build(root, "twochecks", two)
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None, out
    assert out["held"].startswith("It writes:") and "touch" in out["held"], out
    assert not marker.exists(), "nothing ran"
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
    """308 R7: checks preflight can't read (a section with no command block) run nothing: a held
    attempt with the problem, exit 0, no wait row."""
    root = _repo(tmp_path)
    broken = CHECKS + "\n## No command\n\nJust words.\n"
    tree, folder = _at_build(root, "unread", broken)
    pre, _ = factory.landing._preflight(folder, tree)
    problems = (pre.get("checks") or {}).get("problems")
    assert problems, pre.get("checks")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None and out["held"], out
    assert " ".join(problems[0].split())[:30] in out["held"], (problems, out["held"])
    [attempt] = factory.read_gate_file(folder / "build" / "land-accept.md")["attempts"]
    assert attempt["verdict"] is None
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    """308 R7: at a stage other than `build`, with no decision, with no `checks.md`, or beside a
    record the script didn't write: exit 1, nothing written."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "refused")
    record = folder / "build" / "land-accept.md"
    _staged(folder, "test")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "stage: build" in out["refusals"][0], out
    assert not record.exists()
    _staged(folder, "build")
    (folder / "decision.md").rename(folder / "held-decision.md")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "decision" in out["refusals"][0], out
    assert not record.exists()
    (folder / "held-decision.md").rename(folder / "decision.md")
    (folder / "checks.md").unlink()
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "checks.md" in out["refusals"][0], out
    assert not record.exists()
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    record.parent.mkdir(exist_ok=True)
    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    record.write_text(forged, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "isn't a record the script wrote" in out["refusals"][0], out
    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
@pytest.mark.parametrize("checks", [CHECKS, CHECKS.replace("true", "touch x")])
def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    """308: `precheck`'s attempts, run or held, carry `By: precheck`, so the retrospective's
    accept stops (`pipeline_counts()`'s `accepts`) count only the landing's: one precheck attempt
    and one landing attempt is one stop."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "stopless", checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"

    def show(rel: str) -> str | None:
        path = folder / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None

    def listing(rel: str) -> str:
        return "\n".join(
            p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file()
        )

    assert factory.run_records.PRECHECK_BY in record.read_text(encoding="utf-8").splitlines()
    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 0
    _staged(folder, "test")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    assert len(factory.read_gate_file(record)["attempts"]) == 2
    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1


@needs_uv
def test_only_a_persons_accept_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """316: one `build/land-accept.md` holding a `precheck` attempt, one the train loop ran as
    stacked (`By: train`), one autopilot ran before its train (`By: autopilot`) and a person's
    (no `By:` line) is one accept stop: only the person's stopped anyone."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "stopped")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    for marker in (factory.train.TRAIN_RUN_ENV, factory.AUTOPILOT_RUN_ENV, None):
        monkeypatch.setattr(factory, "LOOP_MARKERS", {marker: "held"} if marker else {})
        monkeypatch.delenv(factory.train.TRAIN_RUN_ENV, raising=False)
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    sections = record.read_text(encoding="utf-8").split("## Attempt ")[1:]
    bys = [[ln for ln in s.splitlines() if ln.startswith("By: ")] for s in sections]
    assert bys == [
        [factory.run_records.PRECHECK_BY],
        [factory.run_records.TRAIN_BY],
        [factory.run_records.AUTOPILOT_BY],
        [],
    ], bys

    def show(rel: str) -> str | None:
        path = folder / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None

    def listing(rel: str) -> str:
        return "\n".join(
            p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file()
        )

    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1


def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
    """308 R11, as 632 R2 and R3 run it: the land skill's Step 3 runs `accept` only for a change
    `train --begin`'s `accept` names, its checks not passed on its tree as it stands after the
    bring-up: a change whose checks passed there needs no run, the train running them again as
    stacked."""
    text = LAND_SKILL.read_text(encoding="utf-8")
    step3 = " ".join(text.split("## Step 3", 1)[1].split("\n## ", 1)[0].split())
    first, after = step3.split("factory.py accept <NNN>", 1)
    assert "Its `accept` names each change whose acceptance checks are still to run" in first
    assert "A change it doesn't name needs no run here" in after, after[:200]


@needs_uv
def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
    """308 R11: a change whose checks passed on the build as it stands has each check `passed`,
    shown so under them; with every checked change passed the question says they passed and run
    again as stacked, and `land` needs no `accept` first."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "passed")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] == [
        {"name": "It runs", "command": "true", "passed": True, "warning": None}
    ]
    shown = factory.landing.land_shown([{"change": folder.name, **parts}])
    assert "  - It runs: true (passed on the build as it stands)" in shown, shown
    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    assert "its acceptance checks passed as shown, and run again as stacked" in asked
    assert "run as shown, and again as stacked" not in asked
    mixed = factory.landing.land_question(
        [{"change": folder.name, **parts},
         _entry("002-b", checks=[{"name": "x", "command": "true", "passed": False}])],
        "main",
    )  # fmt: skip
    assert "its acceptance checks run as shown, and again as stacked" in mixed
    assert "accept" not in factory.landing._land_readiness(tree, folder, "person")["before"]


@needs_uv
@pytest.mark.parametrize("how", ["passed", "failed"])
def test_checks_passed_on_the_build_as_it_stands_are_no_signal(tmp_path, capsys, how) -> None:
    """308 D3: a change whose acceptance checks passed on the build as it stands carries no
    `acceptance checks to run` signal, so its batch may approve itself; checks not passed still
    signal, and the batch stays the person's."""
    root = _repo(tmp_path)
    checks = CHECKS if how == "passed" else CHECKS.replace("true", "false")
    tree, folder = _at_build(root, how, checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    said = " | ".join(entry["signals"])
    if how == "passed":
        assert "acceptance checks to run" not in said and batch["clear"] is True, batch
        assert entry["checks"][0]["passed"] is True
    else:
        assert "acceptance checks to run: 1" in said and batch["clear"] is False, batch


@needs_uv
def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
    """308 D3, round 3: an `auto` landing whose checks passed on the build, its commit refused
    after ship stamped it, commits on its rerun as `by=auto`: the checks it passed before ship
    are no signal once the build's digest gives way to `HEAD`."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "retried")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    message = _git(tree, "log", "-1", "--format=%B")
    assert message.splitlines()[-1] == "Sdlc-Landed: by=auto", message


@needs_uv
def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    """308 R12, round 5: shipped with its commit refused, then `accept` run on a `checks.md` that
    now fails: the latest attempt is `FAIL`, so the checks show unpassed and `auto` is refused."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "refailed")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "acceptance checks to run: 1" in out["refusals"][0], out


@needs_uv
def test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    """308 R12, round 6: shipped with its commit refused, then `checks.md` edited and no `accept`
    run: the `PASS` ran on the build before the edit, so the checks show unpassed, the batch isn't
    `clear`, and `auto` is refused."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "reedited")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "acceptance checks to run: 1" in out["refusals"][0], out
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


@needs_uv
def test_a_persons_rerun_after_a_refused_commit_asks_for_accept(tmp_path, capsys) -> None:
    """316: shipped with its commit refused, then `checks.md` edited: a person's rerun is refused
    asking for `accept`, as at `stage: test`, with nothing committed; once `accept` passes on the
    change as it stands, the rerun commits."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "rechecked")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "true || false"), encoding="utf-8")
    assert factory.landing._land_readiness(tree, folder, "person")["before"] == ["accept"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "run factory.py accept 001" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before, "nothing committed"
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"


@needs_uv
def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
    """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
    check `passed`, so the batch keeps its checks signal and isn't `clear`."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "forged")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    path = factory.accept_path(folder)
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["checks"][0]["passed"] is False, entry["checks"]
    assert "acceptance checks to run: 1" in " | ".join(entry["signals"]) and not batch["clear"]


@needs_uv
def test_gate_land_refuses_a_landing_record_it_didnt_write(tmp_path, capsys) -> None:
    """Seed 2026-12-08-20: `gate --land` beside a `build/land-1.gate.md` with no ledger line
    refuses, naming the record: the check never runs, and the record is left as it was."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    _config(root, f"[commands]\ncheck = {json.dumps(f'touch {marker.as_posix()}')}\n")
    tree = _ready(root, "forged", "forged's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    record = factory.land_gate_path(_folder(tree), 1)
    _forge(record, "GATE", factory.landed_build(tree))
    forged = record.read_bytes()
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert code == 1, out
    assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    assert not marker.exists(), "the check never ran"
    assert record.read_bytes() == forged, "never appended to"
    record.unlink()
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0 and marker.exists()


@needs_uv
@pytest.mark.parametrize("how", ["failed", "held", "stale", "edited"])
def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    """308 R12: a `FAIL`, a held attempt, or a record on a build or a `checks.md` that changed
    since: the checks show unpassed, the question asks today's clause, and `land` must run
    `accept` first."""
    root = _repo(tmp_path)
    checks = {"failed": CHECKS.replace("true", "false"),
              "held": CHECKS.replace("true", "touch x")}.get(how, CHECKS)  # fmt: skip
    tree, folder = _at_build(root, how, checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    if how == "stale":
        (tree / "README.md").write_text("changed since\n", encoding="utf-8")
    elif how == "edited":
        (folder / "checks.md").write_text(CHECKS.replace("true", "true && true"), "utf-8")
    _staged(folder, "test")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    assert "its acceptance checks run as shown, and again as stacked" in asked
    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]


def _ledger_rows(tree: Path) -> list[dict]:
    common = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / factory.run_records.RECORDS_LEDGER
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [json.loads(line) for line in lines]


@needs_uv
def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    """199 R1, R7: `factory.py accept` puts each version of `build/land-accept.md` in the ledger
    before it writes it; a record it didn't write is refused, unchanged, its checks never run."""
    root = _repo(tmp_path)
    tree = _ready(root, "vouched", "vouched's one")
    folder = _folder(tree)
    marker = tmp_path / "ran"
    (folder / "checks.md").write_text(CHECKS.replace("true", f"touch {marker}"), encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0 and marker.is_file()
    record = folder / "build" / "land-accept.md"
    want = factory._record_digest(record.read_text(encoding="utf-8"))
    assert {"change": tree.name, "record": "build/land-accept.md", "sha256": want} in (
        _ledger_rows(tree)
    )
    marker.unlink()
    forged = record.read_text(encoding="utf-8").replace("Attempt 1", "Attempt 1 ")
    record.write_text(forged, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (
        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    ), out
    assert not marker.exists() and record.read_text(encoding="utf-8") == forged


@needs_uv
def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    """215, nit 2026-11-20-61: the earlier record is checked again after the checks ran, before it
    is read, as the gate's is: one rewritten while they ran is refused, left as it is, and gets no
    line in the ledger."""
    root = _repo(tmp_path)
    tree = _ready(root, "rewritten", "rewritten's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    rows = _ledger_rows(tree)
    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    source = tmp_path / "forged.md"
    source.write_text(forged, encoding="utf-8", newline="\n")
    (folder / "checks.md").write_text(CHECKS.replace("true", f"cp {source} {record}"), "utf-8")
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (
        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    ), out
    assert "this attempt was not recorded" in out["refusals"][0]
    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    assert _ledger_rows(tree) == rows, "nothing vouched"


def _forge(path: Path, head: str, build: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"{head}: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\nExit: 0\n",
        encoding="utf-8",
        newline="\n",
    )


@needs_uv
@pytest.mark.parametrize("record", ["accept", "round gate"])
def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    """199 R3: a well-formed green `build/land-accept.md` with the right `Build:`, or a green
    `build/round-1.gate.md` on the round's build, written by hand: `land` refuses, naming it,
    before it commits anything."""
    root = _repo(tmp_path)
    tree = _ready(root, "forged", "forged's one")
    folder = _folder(tree)
    if record == "accept":
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        rel = "build/land-accept.md"
        _forge(folder / rel, "ACCEPT", factory.accept_build(tree, folder))
        assert factory.landing._accept_state(tree, folder) == "PASS", "it reads as green"
    else:
        rel = "build/round-1.gate.md"
        _forge(folder / rel, "GATE", factory.build_hash(tree))
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert f"{rel} isn't a record the script wrote" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "the branch is unmoved"
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8"), "nothing written"


@needs_uv
def test_factory_cases_writes_the_note_ship_reads_or_stops(tmp_path, capsys, monkeypatch) -> None:
    """103 R5, 156 R11: `factory.py cases` runs `sdlc.py run-cases` for one change and writes the
    `Skill evals:` line ship reads, as run-cases worded it, once: on a pass, a skip, and a failed
    case too, which exits 1, its note replaced by a rerun of the command."""
    root = _repo(tmp_path)
    tree = _ready(root, "cased", "cased's one")
    folder = _folder(tree)
    calls, reply = [], {}

    def fake(args: list[str], cwd: Path):
        calls.append(args)
        return reply["code"], reply["data"], json.dumps(reply["data"])

    monkeypatch.setattr(factory, "_sdlc", fake)
    rows = [{"case": "ship-basic", "score": 1.0}, {"case": "ship-risky", "score": 1.0}]
    reply.update(code=0, data={"run": ".sdlc/reports/cases-1", "cases": rows, "failed": [],
                               "passed": True, "note": "Skill evals: ran, 2 of 2"})  # fmt: skip
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 0 and calls == [["run-cases", tree.name]]
    findings = folder / "findings.md"
    assert findings.read_text(encoding="utf-8") == (
        factory.FINDINGS_HEAD + "\nSkill evals: ran, 2 of 2\n"
    ), "a missing file starts from the template's note"
    assert sdlc.findings_entries(folder)["cases"] == {"ran": True, "said": "2 of 2"}

    # A rerun replaces the line, in a findings.md that has findings, inside its note.
    findings.write_text(
        "# Findings\n\nFresh review: ran\nSkill evals: ran, 2 of 2\n\n## F1. [nit] [cost] A nit\n\n"
        "Evidence: a.py:1\nClass: style\nDisposition: minor\n",
        encoding="utf-8",
    )
    reply.update(code=0, data={"skipped": "plugin eval is unavailable: early access"})
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    text = findings.read_text(encoding="utf-8")
    assert code == 0 and text.count("Skill evals:") == 1, text
    assert "Fresh review: ran\nSkill evals: skipped, plugin eval is unavailable" in text
    assert sdlc.findings_entries(folder)["cases"]["ran"] is False

    failed = "Skill evals: ran, 1 of 2; failed: ship-risky; run: .sdlc/reports/cases-2"
    reply.update(code=1, data={"run": ".sdlc/reports/cases-2", "cases": rows, "note": failed,
                               "failed": ["ship-risky"], "passed": False})  # fmt: skip
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 1 and out["failed"] == ["ship-risky"] and out["note"] == failed
    text = findings.read_text(encoding="utf-8")
    assert text.count("Skill evals:") == 1 and f"Fresh review: ran\n{failed}\n" in text, text
    assert sdlc.findings_entries(folder)["cases"]["ran"] is True
    reply["data"] = {**reply["data"], "note": failed.replace("1 of 2", "0 of 2")}
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    text = findings.read_text(encoding="utf-8")
    assert code == 1 and text.count("Skill evals:") == 1 and "ran, 0 of 2" in text, text


@needs_uv
def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    """156 R12: `cases --skip <why>` writes `Skill evals: skipped, <why>` and runs nothing; it
    refuses an empty why, and a change whose cases already ran."""
    root = _repo(tmp_path)
    tree = _ready(root, "skipped", "skipped's one")
    folder = _folder(tree)
    calls = []
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: calls.append(args) or (0, {}, ""))
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="  ")
    assert code == 1 and "why" in out["refusals"][0] and not (folder / "findings.md").exists()
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    assert (code, out["note"]) == (0, "Skill evals: skipped, declined at landing")
    assert sdlc.findings_entries(folder)["cases"] == {"ran": False, "why": "declined at landing"}
    assert calls == [], "a skip runs nothing"
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1; run: r")
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    assert code == 1 and "already ran" in out["refusals"][0], out
    assert "Skill evals: ran, 1 of 1" in (folder / "findings.md").read_text(encoding="utf-8")


def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    """A run of the skills' cases in the main checkout's reports, `ship-basic` failed twice."""
    run = root / ".sdlc" / "reports" / name
    run.mkdir(parents=True)
    graders = [{"name": "asks-the-question", "explanation": "pattern not found"}]
    record = {"scope": "change", "verdicts": {
        "ship-basic": {"result": "failed", "runs": [
            {"score": 0.5, "graders": graders, "trace": f"{run}/traces/ship-basic-1.jsonl"},
            {"score": 0.5, "graders": [*graders, {"name": "never-writes", "explanation": "1x"}],
             "trace": None}]},
        "ship-risky": {"result": "environment", "runs": []}}}  # fmt: skip
    (run / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    return f".sdlc/reports/{name}"


@needs_uv
def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """156 R13, R14, R15: a failed, environment or skipped case is a signal, with its graders and
    run, so `--by auto` can't land the change; the person's yes, which saw it (the question
    `land-check --asking` recorded, 632 R7), does. `land` never refuses a change whose cases ran
    with failures the question showed, or were skipped: only one where they didn't."""
    root = _repo(tmp_path)
    tree = _ready(root, "failing", "failing's one")
    folder = _folder(tree)
    _with_cases(monkeypatch, ["ship-basic", "ship-risky"])
    run = _a_failed_run(root)
    note = f"Skill evals: ran, 0 of 2; failed: ship-basic; environment: ship-risky; run: {run}"
    factory._note_line(folder, factory.CASES_RE, note)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's question
    cfg, _ = factory.load_config(tree)
    signals, excluded = factory.landing.land_signals(folder, tree, "READY", cfg)
    assert excluded == []
    assert (f"skills' cases failed: ship-basic (asks-the-question, never-writes), trace in {run}"
            in signals), signals  # fmt: skip
    assert "skills' cases hit the environment: ship-risky" in signals
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    part = batch["batch"][0]["cases"]
    assert part == {"scope": ["ship-basic", "ship-risky"], "cap_usd": 5, "noted": True,
                    "failed": [{"case": "ship-basic",
                                "graders": ["asks-the-question", "never-writes"]}],
                    "environment": ["ship-risky"], "skipped": None, "run": run,
                    "inconclusive": False}  # fmt: skip
    assert "its failed or skipped skills' cases approved as shown" in batch["details"]
    assert (
        f"  - failed: ship-basic (asks-the-question, never-writes), trace in {run}/traces"
        in (batch["shown"])
    )
    assert factory.landing._land_readiness(tree, folder, "person")["before"] == []
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "skills' cases failed: ship-basic" in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out

    other = _ready(root, "skipping", "skipping's one")
    skipped = _folder(other)
    assert factory.landing._land_readiness(other, skipped, "person")["before"] == ["cases"]
    factory._note_line(skipped, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    assert factory.landing._land_readiness(other, skipped, "person")["before"] == []
    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    assert "skills' cases skipped: declined at landing" in signals
    # With no readable record, the note alone still names the failed case.
    factory._note_line(
        skipped,
        factory.CASES_RE,
        "Skill evals: ran, 1 of 2; failed: ship-basic; run: .sdlc/reports/gone",
    )
    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    assert "skills' cases failed: ship-basic, trace in .sdlc/reports/gone" in signals, signals


@needs_uv
def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    """2026-11-18-39: before the landing's commit, `accept` records `checks` and `cases` records
    `cases` in `runs/land-step.md`, so the board's track shows them rather than the build's; after
    the commit (145 R26) it records `recheck`, its own step after the gate."""
    root = _repo(tmp_path)
    tree = _ready(root, "stepped", "stepped's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    reply = {"code": 0, "data": {"passed": True, "checks": [], "problems": []}}
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **_: (reply["code"], reply["data"], ""))
    assert _land_step(folder) is None
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    step = _land_step(folder)
    assert (step["step"], step["round"], step["moves"]) == ("checks", None, 0), step
    assert "checks" in factory.run_records.LAND_STEPS and "cases" in factory.run_records.LAND_STEPS
    reply["data"] = {"skipped": "plugin eval is unavailable: early access"}
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 0 and _land_step(folder)["step"] == "cases"
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: test", "stage: shipped"),
        encoding="utf-8",
    )
    reply["data"] = {"passed": True, "checks": [], "problems": []}
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    assert _land_step(folder)["step"] == "recheck", "145 R26: its own step after the gate"
    assert "recheck" in factory.run_records.LAND_STEPS


@needs_uv
def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    tmp_path, capsys, monkeypatch
) -> None:
    """103 R7, R12: `land` itself refuses, before writing anything, a change whose checks haven't
    passed on the build as it stands, or whose skills' cases haven't run; once they have, the
    person's yes lands it, and the commit says so."""
    root = _repo(tmp_path)
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")

    def refused(why: str) -> None:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and why in out["refusals"][0], out
        intent = (folder / "intent.md").read_text(encoding="utf-8")
        assert "stage: test" in intent and "impact: minor" not in intent, "nothing written"
        assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"

    refused("factory.py accept 001")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    (tree / "README.md").write_text("checked's one, again\ntwo\nthree\n", encoding="utf-8")
    refused("factory.py accept 001")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0

    _with_cases(monkeypatch, ["ship-basic"])
    refused("factory.py cases 001")
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Sdlc-Landed: by=person" in body
    shown = _git(tree, "show", "--name-only", "--format=")
    assert f".sdlc/work/{tree.name}/build/land-accept.md" in shown, "the record lands with it"


OPEN_FINDING = (
    "# Findings\n\n## F1. [important] [correctness] A wrong count\n\nEvidence: a.py:1\n"
    "Class: logic\nDisposition: open\n"
)


@needs_uv
def test_a_landing_carries_drops_and_confirms_once(tmp_path, capsys) -> None:
    """103 R8: on the person's yes, land carries an undone item as a seed in the register, drops
    one the approver proposed dropping, confirms each assumed decision, all by line, before ship;
    when ship refuses after them, a rerun writes nothing twice."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(
        "# Notes\n\n- [ ] Page the list\n- [ ] Rename the flag\n", encoding="utf-8"
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n",
        encoding="utf-8",
    )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n",
        encoding="utf-8",
    )
    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "sdlc.py ship refused" in out["refusals"][0], out

    def written() -> tuple[str, str, list[dict]]:
        notes = (folder / "notes.md").read_text(encoding="utf-8")
        decisions = (folder / "decisions.md").read_text(encoding="utf-8")
        return notes, decisions, sdlc.inbox_entries(_held(tree))

    notes, decisions, entries = written()
    assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]
    seed = entries[0]["id"]
    assert f"- [x] Page the list → seed: {seed}\n" in notes
    assert "- [x] Rename the flag → dropped: the flag went away in round 2\n" in notes
    assert "- [ ]" not in notes
    assert (
        "- [x] D1 (builder round 1, default): Page at 50? Going with 50. → decided: the assumed "
        "default, confirmed when landing\n"
    ) in decisions
    assert "notes.md" in " ".join(entries[0]["text"])

    (folder / "findings.md").write_text(
        OPEN_FINDING.replace("Disposition: open", "Disposition: fixed"), encoding="utf-8"
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert written() == (notes, decisions, entries), "the rerun wrote nothing twice"
    body = _git(tree, "log", "-1", "--format=%B")
    assert f"Carried forward:\n- Page the list → {seed}\n" in body
    assert "Dropped:\n- Rename the flag: the flag went away in round 2\n" in body
    names = _git(tree, "show", "--name-only", "--format=").splitlines()
    assert f".sdlc/work/{tree.name}/entries.md" in names, "committed, held for close"
    assert ".sdlc/work/inbox.md" not in names, "134 R1: the register never rides the branch"


NOTES = (
    "# Notes\n\n- [ ] Page the drafts list. Fifty a page would match the\n"
    "  search results, which page at fifty.\n"
    "  Nobody asked yet.\n\nAfter the list.\n"
    "- [ ] Rename the flag\n  to what the docs call it\n"
    "```\n- [ ] an example, never an item\n```\n"
)
CARRIED = (
    "Page the drafts list. Fifty a page would match the search results, which page at fifty. "
    "Nobody asked yet."
)


@needs_uv
def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:
    """109 R11: a note's text runs on through its indented lines, joined with single spaces, in
    what land-check shows and in the seed it is carried as; the tick goes on its `- [ ]` line."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(NOTES, encoding="utf-8")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        "- UNDONE: Rename the flag → dropped: the docs moved on\n",
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    undone = batch["batch"][0]["undone"]
    assert [u["text"] for u in undone] == [CARRIED, "Rename the flag to what the docs call it"]
    assert "dropped" in undone[1], "a proposal on the note's first line still matches"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    entry = next(e for e in sdlc.inbox_entries(_held(tree)) if e["status"] == "idea")
    assert CARRIED in " ".join(entry["text"]), entry
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] Page the drafts list. Fifty a page would match the → seed: {entry['id']}\n" in (
        notes
    )
    assert "  search results, which page at fifty.\n  Nobody asked yet.\n" in notes
    assert "- [x] Rename the flag → dropped: the docs moved on\n  to what" in notes


def test_an_unproposed_seed_is_titled_from_its_first_sentence(tmp_path) -> None:
    """109 R12: with no proposal, a carried note's seed is titled by its first sentence, split as
    the landing commit splits a Problem; a note with no sentence end is its own title. A proposal
    matches a note by its first line or its full text."""
    assert factory.OPEN_NOTE_RE.pattern == sdlc.OPEN_ITEM_RE.pattern, "read as preflight reads"
    folder = tmp_path / "001-noted"
    folder.mkdir()
    (folder / "notes.md").write_text(NOTES, encoding="utf-8")
    pre = {"undone": {"items": [
        {"line": 3, "text": "Page the drafts list. Fifty a page would match the"},
        {"line": 8, "text": "Rename the flag"},
    ]}}  # fmt: skip
    parts = factory.landing.land_parts(folder, pre)["undone"]
    assert [p.get("seed") for p in parts] == [
        "Page the drafts list.",
        "Rename the flag to what the docs call it",
    ]
    assert [p["line"] for p in parts] == [3, 8], "ticked on its `- [ ]` line"
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\n- UNDONE: {CARRIED} → seed: Page the drafts\n", encoding="utf-8"
    )
    assert factory.landing.land_parts(folder, pre)["undone"][0]["seed"] == "Page the drafts"


@needs_uv
def test_the_approver_proposes_dispositions_and_recovery(tmp_path, capsys) -> None:
    """103 R10: the approver is told the irreversible paths the diff touches, from the base
    branch's list, and asked for the RECOVER and UNDONE lines; an item it proposed nothing for is
    carried, never dropped; and a change with an irreversible path but no RECOVER stays out."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    (tree / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    state = {"next": "approve", "round": 1, "exhausted": False}
    prompt, to, _ = factory._task(tree, folder, state, "approve", "builder", None)
    assert to == folder / "decision.md"
    assert "deploy/run.sh" in prompt and "- RECOVER:" in prompt and "- UNDONE:" in prompt
    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    assert "- UNDONE: <item text> → seed: <title>" in approver and "- RECOVER: <path" in approver

    pre = {"undone": {"items": [{"line": 3, "text": "Page the list"}]}}
    assert factory.landing.land_parts(folder, pre)["undone"] == [
        {"line": 3, "text": "Page the list", "seed": "Page the list"}
    ], "nothing proposed: carried as a seed titled by itself"

    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["batch"] == [] and "no How to recover for deploy/run.sh" in " ".join(
        batch["excluded"][0]["excluded"]
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and out["refusals"][0].startswith("ship it by hand"), out
    assert _git(tree, "log", "-1", "--format=%s") == "config", "nothing committed"


STEPS = (
    "DECISION: READY\n\n- IMPACT: minor — x\n"
    "- RECOVER: deploy/: as the admin role, typed by the person:\n"
    "  1. Open the console.\n\n"
    "  2. Run `undo`.\n"
    "     It takes a minute.\n"
    "  3. Check the log.\n"
    "- RECOVER: secrets/:\n"
    "    1. Rotate the key.\n"
    "- RECOVER: db/: fix forward: drop it\n"
    "\nFine.\n"
)


def test_a_recover_item_keeps_the_steps_under_it(tmp_path) -> None:
    """242 (2026-12-04-3): an item's indented lines are part of it, in `recover`, the landing's
    preview and the commit's `How to recover:`, never its first line alone."""
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen drafts\n\n## Problem\n\nIt can't.\n", encoding="utf-8"
    )
    (folder / "decision.md").write_text(STEPS, encoding="utf-8")
    recover = factory.landing.land_parts(folder, {})["recover"]
    assert recover == [
        "deploy/: as the admin role, typed by the person:\n  1. Open the console.\n"
        "  2. Run `undo`.\n     It takes a minute.\n  3. Check the log.",
        "secrets/:\n  1. Rotate the key.",
        "db/: fix forward: drop it",
    ]
    assert factory.landing.recover_unread(folder) == []
    message = factory.landing.land_message(tmp_path, folder, "person", False)
    assert (
        "How to recover:\n- deploy/: as the admin role, typed by the person:\n"
        "  1. Open the console.\n  2. Run `undo`.\n     It takes a minute.\n  3. Check the log.\n"
        "- secrets/:\n  1. Rotate the key.\n- db/: fix forward: drop it\n\n"
    ) in message
    shown = factory.landing.land_shown([_entry("008-reopen-drafts", recover=recover)])
    assert shown.endswith(
        "  How to recover:\n  - deploy/: as the admin role, typed by the person:\n"
        "    1. Open the console.\n    2. Run `undo`.\n       It takes a minute.\n"
        "    3. Check the log.\n  - secrets/:\n    1. Rotate the key.\n"
        "  - db/: fix forward: drop it"
    ), shown


def test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names() -> None:
    """242 (2026-11-23-1): a brace list and a glob with a note after it each cover the paths they
    name, as a plain comma list does; a subject whose brackets don't balance covers nothing."""
    L = factory.landing
    assert L.recover_subjects("skills/{intent,spec,plan}/SKILL.md") == [
        "skills/intent/SKILL.md", "skills/spec/SKILL.md", "skills/plan/SKILL.md"
    ]  # fmt: skip
    assert L.recover_subjects("`a/{b,c}/{d,e}.md`") == [
        "a/b/d.md",
        "a/b/e.md",
        "a/c/d.md",
        "a/c/e.md",
    ]
    assert L.recover_subjects("`agents/*.md` (builder, approver, …), b.md") == [
        "agents/*.md",
        "b.md",
    ]
    assert L.recover_subjects("a.md, `b.md`") == ["a.md", "b.md"]
    assert L.recover_subjects("skills/{intent,spec/SKILL.md") is None
    paths = ["skills/intent/SKILL.md", "skills/spec/SKILL.md", "skills/plan/SKILL.md",
             "agents/builder.md", "a.md", "b.md", "skills/ship/SKILL.md"]  # fmt: skip
    recover = [
        ("skills/{intent,spec,plan}/SKILL.md", "fix forward"),
        ("skills/*/SKILL.md (build, intent, …)", "fix forward"),
        ("agents/*.md (builder, approver)", "fix forward"),
        ("a.md, `b.md`", "fix forward"),
    ]
    assert L.unrecovered(paths, recover) == []
    assert L.unrecovered(paths, recover[:1] + recover[2:]) == ["skills/ship/SKILL.md"]
    assert L.covering_none(paths, [("skills/{a,b/SKILL.md", "x"), ("a.md", "y")]) == [
        "skills/{a,b/SKILL.md"
    ]


@needs_uv
def test_a_recover_item_the_script_cant_read_is_quoted(tmp_path, capsys) -> None:
    """242: a `- RECOVER:` line that doesn't read refuses the change quoting it, and a path left
    uncovered by a subject that covers nothing quotes that subject, beside every uncovered path."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    for name in ("a.sh", "b.sh", "c.sh", "d.sh", "e.sh", "f.sh"):
        (tree / "deploy" / name).write_text("echo hi\n", encoding="utf-8")
    decision = (folder / "decision.md").read_text(encoding="utf-8")

    def excluded(lines: str) -> str:
        (folder / "decision.md").write_text(decision + lines, encoding="utf-8")
        _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["batch"] == [], batch
        return " | ".join(batch["excluded"][0]["excluded"])

    said = excluded("- RECOVER: deploy/{a,b,c,d,e,f}.sh: fix forward: x\n- RECOVER: deploy/\n")
    assert "`- RECOVER: deploy/`" in said and "no How to recover" not in said, said
    said = excluded("- RECOVER: deploy/{a,b.sh: fix forward: x\n")
    assert "`- RECOVER: deploy/{a,b.sh:` covers none of the irreversible paths" in said, said
    assert "deploy/a.sh, deploy/b.sh, deploy/c.sh, deploy/d.sh, deploy/e.sh, deploy/f.sh" in said
    said = excluded("- RECOVER: deploy/{a,b,c,d,e}.sh: fix forward: x\n")
    assert said == "decision.md proposes no How to recover for deploy/f.sh: ship it by hand", said


@needs_uv
def test_a_recover_line_in_backticks_counts_as_written(tmp_path, capsys) -> None:
    """298 R1 (2026-12-07-16): a `- RECOVER:` line in one pair of backticks, either shape
    `WRAPPED_RE` takes, reads as the bare line; `land-check` keeps the change, and the commit's
    `How to recover:` holds the item without the wrapping backticks."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    (tree / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    decision = (folder / "decision.md").read_text(encoding="utf-8")
    bare = "- RECOVER: deploy/: fix forward: run the old script"
    for line in (f"`{bare}`", "- `RECOVER: deploy/: fix forward: run the old script`"):
        (folder / "decision.md").write_text(f"{decision}{line}\n", encoding="utf-8")
        assert factory.landing.read_recover(folder) == (
            [("deploy/", "fix forward: run the old script")],
            [],
        ), line
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in batch["batch"]] == [tree.name], batch
        assert batch["batch"][0]["recover"] == ["deploy/: fix forward: run the old script"]
        message = factory.landing.land_message(tree, folder, "person", False)
        assert "How to recover:\n- deploy/: fix forward: run the old script\n" in message


def test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written(tmp_path) -> None:
    """298 R2: a wrapped `- RECOVER:` line under an item ends it, as a bare one does, and one that
    still doesn't read is quoted as the approver wrote it, backticks included."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    (folder / "decision.md").write_text(
        "DECISION: READY\n\n"
        "- RECOVER: deploy/: as the admin:\n"
        "  1. Open the console.\n"
        "  `- RECOVER: db/: fix forward: drop it`\n"
        "`- RECOVER: secrets/`\n",
        encoding="utf-8",
    )
    items, unread = factory.landing.read_recover(folder)
    assert items == [
        ("deploy/", "as the admin:\n  1. Open the console."),
        ("db/", "fix forward: drop it"),
    ], items
    assert unread == ["`- RECOVER: secrets/`"], unread


@pytest.mark.portable
def test_a_recover_subject_with_too_many_brace_paths_is_none() -> None:
    """298 R9 (2026-12-04-7): a subject's brace lists are expanded only up to
    `RECOVER_PATHS_MAX` paths; past it the subject is None, never a million-path list."""
    L = factory.landing
    assert L.RECOVER_PATHS_MAX == 256
    assert len(L.recover_subjects("a" + "{x,y}" * 8) or []) == 256
    assert L.recover_subjects("a" + "{x,y}" * 9) is None
    assert L.recover_subjects("a" + "{x,y}" * 20) is None
    # Counted across the subject's pieces: 128 and 256 paths are 384.
    assert L.recover_subjects("a" + "{x,y}" * 7 + ", b" + "{x,y}" * 8) is None


PRE = "pre-existing: README.md:2: the second line says two, and nothing reads it"
BUG = f"- UNDONE: {PRE} → bug: med: README.md, docs/a.md: The second line is never read\n"


def test_the_approver_may_propose_a_preexisting_item_as_a_bug(tmp_path) -> None:
    """114 R17: a `pre-existing:` item may be proposed as a bug, its severity, paths and title
    read from the line; the prompt and the agent file both give the format."""
    folder = tmp_path / "001-noted"
    folder.mkdir()
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    (folder / "decision.md").write_text(f"DECISION: READY\n\n{BUG}")
    undone, _ = factory.landing.read_proposals(folder)
    title = "The second line is never read"
    assert undone[PRE] == ("bug", "med", ["README.md", "docs/a.md"], title)
    pre = {"undone": {"items": [{"line": 3, "text": PRE}, {"line": 4, "text": "Page the list"}]}}
    parts = factory.landing.land_parts(folder, pre)["undone"]
    assert parts[0]["bug"] == {"severity": "med", "paths": ["README.md", "docs/a.md"],
                               "title": "The second line is never read"}  # fmt: skip
    assert parts[0]["shown"] == (
        "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    )
    assert parts[1] == {"line": 4, "text": "Page the list", "seed": "Page the list"}
    assert factory.TICKED_RE.match(f"- [x] {PRE} → bug: 2026-11-18-3").group(2) == "bug"
    state = {"next": "approve", "round": 1, "exhausted": False}
    prompt, _, _ = factory._task(folder.parent, folder, state, "approve", "builder", None)
    assert "→ bug: <severity>: <path>[, <path>…]: <title>" in prompt
    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    assert "- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>" in approver


WRAP_NOTE = "Rename the flag to what the docs call it, once the docs settle on a name"


@pytest.mark.parametrize(
    "item, wrapped",
    [
        (
            f"- UNDONE: {WRAP_NOTE} → seed: Rename the flag",
            f"- UNDONE: {WRAP_NOTE}\n  → seed: Rename the flag",
        ),
        (
            f"- UNDONE: {WRAP_NOTE} → dropped: the flag went away in round 2",
            "- UNDONE: Rename the flag to what the docs call it,\n"
            "    once the docs settle on a name → dropped: the flag went\n"
            "    away in round 2",
        ),
        (
            BUG.rstrip("\n"),
            f"- UNDONE: {PRE}\n  → bug: med: README.md,\n\n"
            "  docs/a.md: The second line is never read",
        ),
        (
            f"- UNDONE: {WRAP_NOTE} → seed: Rename the flag",
            f"`- UNDONE: {WRAP_NOTE} → seed: Rename the flag`",
        ),
    ],
    ids=["seed", "dropped", "bug", "backticked"],
)
def test_a_wrapped_undone_item_reads_as_its_one_line_twin(tmp_path, item, wrapped) -> None:
    """368 (2026-12-12-1): an `- UNDONE:` item wrapped onto indented lines, blank ones between them
    skipped, reads as the same item on one line: its text, joined with single spaces, and its
    disposition, a bug's severity, paths and title included; and a line in one pair of backticks
    reads as the bare one (`run_records.unwrapped()`)."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    decision = folder / "decision.md"
    decision.write_text(f"DECISION: READY\n\n{item}\n", encoding="utf-8")
    one_line = factory.landing.read_proposals(folder)
    assert one_line[0], "the one-line twin reads"
    decision.write_text(f"DECISION: READY\n\n{wrapped}\n", encoding="utf-8")
    assert factory.landing.read_proposals(folder) == one_line


NIT_NOTE = "The drafts list's comment still names the old flag"
NIT_LINE = f"- UNDONE: {NIT_NOTE} → nit: README.md, docs/a.md: Say what the flag is {{docs S med}}"
NIT_READ = ("nit", ["README.md", "docs/a.md"], "Say what the flag is", "docs", "S", "med")


@pytest.mark.parametrize(
    "line",
    [
        NIT_LINE,
        f"- UNDONE: {NIT_NOTE}\n  → nit: README.md,\n    docs/a.md: Say what the flag is\n"
        "    {docs S med}",
        f"`{NIT_LINE}`",
        NIT_LINE.replace("README.md, docs/a.md", "`README.md`, `docs/a.md`"),
        NIT_LINE.replace("{docs S med}", "{ docs   S  med }"),
    ],
    ids=["one-line", "wrapped", "backticked", "backticked-paths", "spaced-weights"],
)
def test_read_proposals_reads_a_nit_in_every_shape(tmp_path, line) -> None:
    """371 R1: `→ nit: <path>[, …]: <title> {<theme> <cost> <value>}` reads as its paths, title
    and weights, the same on one line, wrapped, backticked, with backticked paths, or with extra
    spaces inside the braces."""
    folder = tmp_path / "001-nitted"
    folder.mkdir()
    (folder / "decision.md").write_text(f"DECISION: READY\n\n{line}\n", encoding="utf-8")
    undone, _ = factory.landing.read_proposals(folder)
    assert undone == {NIT_NOTE: NIT_READ}, undone


@pytest.mark.parametrize(
    "tail, title, why",
    [
        (": Say what the flag is {docs S med}", "Say what the flag is", "it names no path"),
        ("README.md: Say what the flag is", "Say what the flag is",
         "it has no {<theme> <cost> <value>}"),
        ("README.md: Say what the flag is {docs L med}", "Say what the flag is",
         "its cost L isn't S or M"),
        ("README.md: Say what the flag is {docs S high}", "Say what the flag is",
         "its value high isn't med or low"),
        ("Say what the flag is {docs S med}", factory.first_sentence(NIT_NOTE),
         "its paths and title don't read"),
        ("Tidy the log: say it once {docs S low}", "Tidy the log: say it once",
         "it names no path"),
        ("README.md:12: Say the flag {docs S med}", "README.md:12: Say the flag",
         "it names no path"),
        ("README.md and docs/a.md: Say the flag {docs S med}",
         "README.md and docs/a.md: Say the flag", "it names no path"),
        ("README.md (the intro): Say the flag {docs S med}",
         "README.md (the intro): Say the flag", "it names no path"),
    ],
    ids=["no-path", "no-weights", "cost", "value", "unsplit", "colon-title", "path-line",
         "prose-paths", "parenthesised-path"],
)  # fmt: skip
def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    """371 R2: a `→ nit:` with no path, no weights, a cost or value outside the rubric, or a tail
    that doesn't split is carried as a seed, titled by its title (else the note's first sentence),
    its `shown` line saying why, never a nit and never a refusal."""
    folder = tmp_path / "001-nitted"
    folder.mkdir()
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\n- UNDONE: {NIT_NOTE} → nit: {tail}\n", encoding="utf-8"
    )
    pre = {"undone": {"items": [{"line": 3, "text": NIT_NOTE}]}}
    [part] = factory.landing.land_parts(folder, pre)["undone"]
    assert "nit" not in part and part["seed"] == title, part
    assert part["shown"] == f"seed: {title} (proposed as a nit, but {why})"
    assert factory.landing.bad_bugs([part], ["med"]) == []
    shown = factory.landing.land_shown([{**_entry("001-nitted"), "undone": [part]}])
    assert f"- {NIT_NOTE} → seed: {title} (proposed as a nit, but {why})" in shown, shown


@needs_uv
def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    """371 R3: `land-check` gives a fileable `→ nit:` its `nit` and `shown` line, the batch's
    shown lists it under Undone notes, and the question names nits among the dispositions."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + f"\n{NIT_LINE}\n", encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    [part] = entry["undone"]
    assert part["nit"] == {"theme": "docs", "paths": ["README.md", "docs/a.md"], "cost": "S",
                           "value": "med", "title": "Say what the flag is"}  # fmt: skip
    shown = "filed as a nit, [nit] Say what the flag is (docs, S, med; README.md, docs/a.md)"
    assert part["shown"] == shown
    assert f"  Undone notes:\n  - {NIT_NOTE} → {shown}" in batch["shown"], batch["shown"]
    assert "its undone notes carried, filed as nits or dropped as shown" in batch["details"]
    both = factory.landing.land_question(
        [_entry("001-a", undone=[part]),
         _entry("002-b", undone=[{"line": 1, "text": PRE, "bug": {}, "shown": "x"}])], "main",
    )  # fmt: skip
    assert "its undone notes carried, filed as bugs or nits, or dropped as shown" in both


def test_a_wrapped_undone_item_stops_at_the_next_item(tmp_path) -> None:
    """368: an item's continuation never takes the next `- UNDONE:` or `- RECOVER:` line, even one
    indented deeper, nor a line at the item's own indent; a `- RECOVER:` item stops at a wrapped
    `- UNDONE:` line, whose first line alone doesn't read; a backticked next item stops it too,
    and reads as the bare one."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    (folder / "decision.md").write_text(
        "DECISION: READY\n\n"
        "- UNDONE: Page the list\n"
        "  → seed: Paging\n"
        "  - UNDONE: Rename the flag → dropped: gone\n"
        "    - RECOVER: deploy/: fix forward: redeploy\n"
        "- UNDONE: Trim the docs\n"
        "  → dropped: done\n"
        "  `- UNDONE: Ship the docs → seed: Shipping`\n"
        "  - `RECOVER: secrets/: fix forward: rotate`\n"
        "Fine.\n"
        "- RECOVER: db/: as the admin:\n"
        "  1. Open the console.\n"
        "  - UNDONE: Sort the list\n"
        "    → seed: Sorting\n",
        encoding="utf-8",
    )
    undone, recover = factory.landing.read_proposals(folder)
    assert undone == {
        "Page the list": ("seed", "Paging"),
        "Rename the flag": ("dropped", "gone"),
        "Trim the docs": ("dropped", "done"),
        "Ship the docs": ("seed", "Shipping"),
        "Sort the list": ("seed", "Sorting"),
    }, undone
    assert recover == [
        ("deploy/", "fix forward: redeploy"),
        ("secrets/", "fix forward: rotate"),
        ("db/", "as the admin:\n  1. Open the console."),
    ], recover


@needs_uv
def test_land_check_shows_a_wrapped_undone_items_disposition(tmp_path, capsys) -> None:
    """368: `land-check` on a change whose `decision.md` wraps an undone item shows the approver's
    disposition, a drop here, never the seed it falls back to with no proposal read."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {WRAP_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(
        decision.read_text(encoding="utf-8")
        + "\n- UNDONE: Rename the flag to what the docs call it,\n"
        "  once the docs settle on a name\n"
        "  → dropped: the flag went away in round 2\n",
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["undone"][0].get("dropped") == "the flag went away in round 2", entry["undone"]
    assert "seed" not in entry["undone"][0], entry["undone"]


@needs_uv
def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
    """114 R18: land-check checks a bug's severity against the process doc's words, its paths and
    its item, leaving a bad one for ship; the person's yes files each approved bug once, with its
    `Severity:` and `Paths:`, ticks it `→ bug: <id>`, and the commit names it in no paragraph."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    decision = folder / "decision.md"
    head = "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
    for bad, why in (
        (BUG.replace("bug: med:", "bug: urgent:"), "urgent, not one of high, med, low"),
        (BUG.replace("med: README.md, docs/a.md:", "med: :"), "names no paths"),
        ("- UNDONE: Page the list → bug: med: README.md: Paging\n", "isn't a pre-existing: item"),
    ):  # fmt: skip
        decision.write_text(head + bad)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["batch"] == [], batch
        said = " ".join(batch["excluded"][0]["excluded"])
        assert why in said and "ship it by hand" in said, said
    decision.write_text(head + BUG)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["undone"][0]["shown"].startswith("filed as a bug, med: The second line")
    assert "filed as bugs" in batch["details"]
    assert f"- {PRE} → filed as a bug, med: The second line" in batch["shown"], batch["shown"]

    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "sdlc.py ship refused" in out["refusals"][0], out
    bugs, problems = sdlc.bug_entries(_held(tree))
    assert problems == [] and len(bugs) == 1
    [bug] = bugs
    assert (bug["title"], bug["severity"], bug["paths"]) == (
        "The second line is never read",
        "med",
        ["README.md", "docs/a.md"],
    )
    assert bug["introduced_by"] is None, "an escape is confirmed, never assumed here"
    assert bug["text"].startswith(f"Found by the review of {tree.name}. {PRE}")
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] {PRE} → bug: {bug['id']}\n" in notes
    register = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")

    (folder / "findings.md").write_text(
        OPEN_FINDING.replace("Disposition: open", "Disposition: fixed"), encoding="utf-8"
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == register, (
        "a rerun files nothing twice"
    )
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Carried forward:\n- Page the list →" in body
    assert "second line" not in body, "a bug is in neither Carried forward nor Dropped"


# ---------------------------------------------------------------- the agents' nits (129)

TERSE = "README.md:1: terse wording. Say what it is {docs S med}"
TERSE_FILED = {
    "title": "terse wording.", "text": "README.md:1: terse wording. Say what it is",
    "theme": "docs", "paths": ["README.md"], "cost": "S", "value": "med",
    "pass": "correctness", "role": "code", "round": 1,
    "shown": "[nit] terse wording. (docs, S, med; README.md)",
}  # fmt: skip


def _nit(folder: Path, role: str, *nits: str) -> None:
    """Add `- NIT:` lines to the build round's `role` review."""
    path = folder / "reviews" / "round-1" / f"{role}.md"
    path.write_text(path.read_text() + "".join(f"- NIT: {n}\n" for n in nits))


@needs_uv
def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    """129 R8: each change carries the nits `carry` records to file, from the same reading, and the
    question says they are filed as shown."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _nit(folder, "code", TERSE, "the names are long {style M med}")
    _nit(folder, "test", "README.md:3: a third line {tests L med}")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["nits"] == [TERSE_FILED]
    assert "nits to file: 1" in entry["signals"]
    assert "its agents' nits filed as shown" in batch["details"]
    rounds = factory._rounds_at_depth(tree, folder, factory.load_config(tree)[0])[0]
    carried = [i["file"] for i in factory.agent_findings(rounds) if i["file"]]
    assert [{k: v for k, v in n.items() if k != "shown"} for n in entry["nits"]] == carried


def test_land_question_names_the_nits() -> None:
    """129 R8: the clause is there when some change in the batch files a nit, and only then."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    assert "nits" not in plain
    one = factory.landing.land_question(
        [_entry("001-a"), _entry("002-b", nits=[TERSE_FILED])], "main"
    )
    assert one == plain.replace(
        "each shipped with its approver's impact as shown, or the one you give, ",
        "each shipped with its approver's impact as shown, or the one you give, its agents' nits "
        "filed as shown, ",
    )
    notes = factory.landing.land_question(
        [_entry("001-a", nits=[TERSE_FILED], undone=[{"line": 1, "text": "t", "seed": "t"}],
                recover=["a/: b"])], "main",
    )  # fmt: skip
    assert (
        "its undone notes carried or dropped as shown, its agents' nits filed as shown, " in notes
    )
    assert notes.index("nits filed") < notes.index("with how to recover shown")


@needs_uv
def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    """129 R9: a nit to file is a signal, saying how many fell past the cap: the batch isn't clear,
    and `land --by auto` refuses it before writing anything."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    _nit(folder, "code", *(f"README.md:{i}: wording {i} {{docs M med}}" for i in range(1, 8)))
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False
    assert batch["batch"][0]["signals"] == ["nits to file: 5, 2 past the cap of 5"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the gate is the person's: nits to file: 5" in out["refusals"][0]
    assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
    assert not (tree / ".sdlc" / "work" / "inbox.md").exists(), "nothing filed"


@needs_uv
def test_a_landing_files_the_nits_sdlc_reads(tmp_path, capsys) -> None:
    """129 R10: the person's yes files each nit as a `[nit]` entry `sdlc.py` reads with no
    problem, its id from the one `next-entry` call the seeds and bugs take theirs from, in the
    change's own commit, and `land` reports the ids."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n" + BUG
    )
    _nit(folder, "code", TERSE)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    nits, problems = sdlc.nit_entries(_held(tree))
    assert problems == [] and len(nits) == 1
    [nit] = nits
    assert out["filed_nits"] == [nit["id"]]
    assert (nit["title"], nit["theme"], nit["paths"], nit["cost"], nit["value"]) == (
        "terse wording.", "docs", ["README.md"], "S", "med",
    )  # fmt: skip
    assert (nit["by"], nit["pass"]) == (tree.name, "correctness")
    assert nit["text"].startswith(
        f"Raised by the code review of {tree.name}, round 1: README.md:1: terse wording. Say what"
    )
    [bug] = sdlc.bug_entries(_held(tree))[0]
    seeds = [e["id"] for e in sdlc.inbox_entries(_held(tree)) if e["status"] == "idea"]
    assert len({nit["id"], bug["id"], *seeds}) == 3, "one next-entry call, three ids"
    names = _git(tree, "show", "--name-only", "--format=").splitlines()
    assert f".sdlc/work/{tree.name}/entries.md" in names and ".sdlc/work/inbox.md" not in names


@needs_uv
def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    """129 R11: a rerun of the yes's writes skips a nit the register already holds for this change,
    matched by its `Raised by:` and its text, never by its title alone."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _nit(folder, "code", TERSE, "README.md:2: terse wording. Another one {docs M med}")
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == 2
    register = folder / factory.landing.ENTRIES
    once = register.read_text(encoding="utf-8")
    assert once.count("] [nit] terse wording.") == 2, "one title, two nits: both filed"
    assert factory.landing._dispose(tree, folder, pre) == ([], None)
    assert register.read_text(encoding="utf-8") == once
    assert len(sdlc.nit_entries(_held(tree))[0]) == 2


def _undone_nit(folder: Path) -> None:
    """An unticked note in `notes.md` and the approver's `→ nit:` for it in `decision.md`."""
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + f"\n{NIT_LINE}\n", encoding="utf-8")


@needs_uv
def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:
    """371 R4: the yes holds the approver's nit in `entries.md` as a `[nit]` with its `Theme:`,
    `Paths:`, `Cost:`, `Value:` and a bare `Raised by:`, ticks the note `→ nit: <id>`, and reports
    the id in `filed_nits`; core reads the held file, and the register it is filed into, with no
    problem."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    [entry_id] = out["filed_nits"]
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] {NIT_NOTE} → nit: {entry_id}\n" in notes, notes
    text = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    held = sdlc.held_entries(text)
    assert held["problems"] == [] and entry_id in held["ids"], held
    assert held["chunks"][entry_id] == (
        f"## [{entry_id}] [nit] Say what the flag is\n\nLeft undone by {tree.name}, filed as a "
        f"nit when it landed: {NIT_NOTE}\nSee .sdlc/work/{tree.name}/notes.md in its commit.\n\n"
        f"Theme: docs\nPaths: README.md, docs/a.md\nCost: S\nValue: med\nRaised by: {tree.name}\n"
    )
    scratch = tmp_path / "scratch"
    (scratch / ".sdlc" / "work").mkdir(parents=True)
    (scratch / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n" + held["chunks"][entry_id], encoding="utf-8"
    )
    nits, problems = sdlc.nit_entries(scratch)
    assert problems == [], problems
    [nit] = nits
    assert (nit["id"], nit["paths"], nit["cost"], nit["value"], nit["by"], nit["pass"]) == (
        entry_id, ["README.md", "docs/a.md"], "S", "med", tree.name, None,
    )  # fmt: skip


@needs_uv
def test_a_landing_rerun_files_an_undone_nit_once(tmp_path, monkeypatch) -> None:
    """371 R5: a rerun of the yes's writes, the note already ticked, files no second entry and
    asks `next-entry` for no id."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == 1
    once = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")
    asked = []
    real = factory._sdlc
    monkeypatch.setattr(factory, "_sdlc", lambda args, *a, **k: asked.append(args) or real(
        args, *a, **k))  # fmt: skip
    pre, _ = factory.landing._preflight(folder, tree)
    assert factory.landing._dispose(tree, folder, pre) == ([], None)
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == once
    assert not [a for a in asked if a[0] == "next-entry"], asked


@needs_uv
def test_an_undone_nit_is_not_counted_against_the_cap(tmp_path, capsys) -> None:
    """371 R6: with `NIT_CAP` agents' nits to file and one undone `→ nit:`, every one is filed;
    the `nits` signal counts the agents' alone, and the undone nit is in the `undone` signal."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    _undone_nit(folder)
    cap = factory.NIT_CAP
    _nit(folder, "code", *(f"README.md:{i}: wording {i} {{docs M med}}" for i in range(1, cap + 1)))
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    signals = batch["batch"][0]["signals"]
    assert f"nits to file: {cap}" in signals and "undone notes to dispose of: 1" in signals, signals
    pre, _ = factory.landing._preflight(folder, tree)
    filed, refused = factory.landing._dispose(tree, folder, pre)
    assert refused is None and len(filed) == cap + 1, filed


@needs_uv
def test_a_rebased_change_runs_its_checks_again_before_its_review(tmp_path, capsys) -> None:
    """103 R11: after a rebase, a change with acceptance checks runs them again on its commit as
    rebased, after a green gate and before any review; a red check is a stop."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    # No behaviour reply in its last round, so the landing's own review runs (651 R1).
    (folder / "reviews" / "round-1" / "behaviour.md").unlink()
    (folder / "checks.md").write_text(
        CHECKS.replace("```sh\ntrue", "```sh\ntest ! -f broken.txt"), encoding="utf-8"
    )
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")

    assert _stack(root, tree, capsys, "person")["state"] == "stacked"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "gate", out
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "review", out

    (tree / "broken.txt").write_text("", encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop", out
    # 529 R11: a real failure keeps its sentence word for word, beside a timeout's own.
    assert out["problems"] == [
        "its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it "
        "by hand"
    ], out


def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    """Begin a train over `trees`' changes, unless one is under way."""
    if factory.read_train(root) is not None:
        return
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by=by)
    assert code == 0 and out["state"] == "begun", out


def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    """The change landed and stacked on the base through a train of one, as the skill does it:
    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    `stacked` with its round when the base moved, else the reading, `next: close`."""
    num = tree.name.split("-")[0]
    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    assert (code, out["state"]) == (0, "committed"), out
    _train(root, capsys, [tree], by)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    if reading["next"] != "stack":
        return reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=reading["onto"])
    assert code == 0, out
    return out


@needs_uv
def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
    tmp_path, capsys
) -> None:
    """103 R13: a batch with acceptance checks, an undone note and an irreversible path (two
    changes: one with the checks and the note, one with the path) lands behind the person's one
    yes through `factory.py` alone: every change closed on main, the carried seed in the
    register, `How to recover:` in the commit."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    checked = _ready(root, "checked", "one")
    deployed = _ready(root, "deployed", "one")
    for tree in (checked, deployed):
        (tree / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
        (tree / f"{tree.name}.txt").write_text("built\n", encoding="utf-8")
    (_folder(checked) / "checks.md").write_text(
        CHECKS.replace("```sh\ntrue", f"```sh\ntest -f {checked.name}.txt"), encoding="utf-8"
    )
    (_folder(checked) / "notes.md").write_text("# Notes\n\n- [ ] Page the list\n", encoding="utf-8")
    (deployed / "deploy").mkdir()
    (deployed / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    with (_folder(deployed) / "decision.md").open("a", encoding="utf-8") as f:
        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n")
    for tree in (checked, deployed):
        _resnap(tree)

    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
    assert batch["excluded"] == [] and batch["clear"] is False
    assert [c["build"] for c in batch["batch"]] == [False] * 2, "185 R10: no build on the base"
    question = batch["details"]
    for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
                   "with how to recover shown"):  # fmt: skip
        assert clause in question, question

    # The person's yes; then the train, as the skill's Step 3 runs it: the checks first, each
    # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
    # settles itself), reviewed as stacked, and closed in order.
    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
    assert (readings[0]["next"], readings[0]["why"]) == ("marshal", "plan"), readings[0]  # 596
    assert readings[1]["next"] == "commit" and readings[1]["before"] == ["accept"], readings[1]

    log = _git(root, "log", "--format=%s", "--first-parent", "main").splitlines()
    for tree in (checked, deployed):
        assert f"Close {tree.name}" in log
    entries = sdlc.inbox_entries(root)
    assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]
    bodies = _git(root, "log", "--format=%B", "main")
    assert "How to recover:\n- deploy/: fix forward: a release without deploy/run.sh" in bodies
    assert f"Carried forward:\n- Page the list → {entries[0]['id']}" in bodies
    assert bodies.count("Sdlc-Landed: by=person") == 2


# ---------------------------------------------------------------- following main (104)


OWN = """# Ideas

> The register.

## [2026-11-17-5] [nit] A nit the change takes in

Paths: README.md

## [2026-11-17-6] [idea] The change's own seed

Raised 2026-11-17.

## [2026-11-17-7] [bug] A bug the change fixes

Severity: minor

## [2026-11-17-8] [nit] A nit no change names

Paths: README.md
"""


def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    """A change landed before 134 over a register that names its seed, the bug it fixes and a nit
    it takes in, its commit deleting them, its rebase left conflicted in the register by the base
    branch's `edit` to it, and the builder's resolution: the base branch's register, everything
    the landing deleted kept."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    register = root / ".sdlc" / "work" / "inbox.md"
    register.write_text(OWN, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "own", "own's one")
    intent = _folder(tree) / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("idea:", "idea: 2026-11-17-6", 1)
    text = text.replace("---\n", "---\nfixes: [2026-11-17-7]\n", 1)
    intent.write_text(text + "\nNits taken in: 2026-11-17-5.\n", encoding="utf-8")
    assert factory.run_records.frontmatter(text).get("idea") == "2026-11-17-6", text
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    # A branch landed before 134, whose commit deleted what it took from the register itself.
    factory.train.drop_entries(tree, ["2026-11-17-5", "2026-11-17-6", "2026-11-17-7"])
    _git(tree, "commit", "-q", "--amend", "-a", "--no-edit")
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
    assert "2026-11-17-6" not in landed and "2026-11-17-5" not in landed, landed
    register.write_text(OWN.replace(*edit), encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the register")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert out["state"] == "conflict" and ".sdlc/work/inbox.md" in out["conflicted"], out
    (tree / ".sdlc" / "work" / "inbox.md").write_text(OWN.replace(*edit), encoding="utf-8")
    return root, tree


@needs_uv
def test_a_landing_resolution_never_keeps_the_change_s_own_seeds(tmp_path, capsys) -> None:
    """109 R13, the 104 case: the base branch tagged the change's seed `[building]` while its ship
    deleted it, and the builder's resolution kept it. `resolve --continue` deletes every entry the
    change's `idea:` and `fixes:` name, by id, and leaves the rest byte for byte."""
    edit = ("[2026-11-17-6] [idea]", "[2026-11-17-6] [building]")
    root, tree = _resolving(tmp_path, capsys, edit)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert out["dropped"] == ["2026-11-17-5", "2026-11-17-6", "2026-11-17-7"], out
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md") + "\n"
    assert (
        landed == "# Ideas\n\n> The register.\n\n## [2026-11-17-8] [nit] A nit no change "
        "names\n\nPaths: README.md\n"
    ), landed


@needs_uv
def test_a_landing_resolution_never_keeps_the_nits_it_retired(tmp_path, capsys) -> None:
    """109 R13: the base branch edited a nit the landing retired, and the builder kept it; the
    landed commit doesn't have it, and an open nit the change doesn't name stays."""
    edit = ("Paths: README.md\n\n## [2026-11-17-6]", "Paths: README.md, docs/\n\n## [2026-11-17-6]")
    root, tree = _resolving(tmp_path, capsys, edit)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert "2026-11-17-5" in out["dropped"], out
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
    assert "2026-11-17-5" not in landed and "docs/" not in landed, landed
    assert "## [2026-11-17-8] [nit] A nit no change names\n\nPaths: README.md" in landed


def test_a_resolution_drops_entries_by_id_alone(tmp_path) -> None:
    """109 R13: an `idea:` naming its seed by title is skipped, never matched; a fenced example of
    an id is never an entry."""
    assert factory.frontmatter_ids("---\nidea: Reopen drafts\n---\n", "idea") == []
    text = "---\nfixes: [2026-11-17-7, Some bug]\nidea: 2026-11-17-6\n---\n"
    assert factory.frontmatter_ids(text, "fixes") == ["2026-11-17-7"]
    assert factory.frontmatter_ids(text, "idea") == ["2026-11-17-6"]
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    register = tmp_path / ".sdlc" / "work" / "inbox.md"
    fenced = OWN + "\n```\n## [2026-11-17-6] [idea] an example\n```\n"
    register.write_text(fenced, encoding="utf-8")
    assert factory.train.drop_entries(tmp_path, ["2026-11-17-6"]) == ["2026-11-17-6"]
    after = register.read_text(encoding="utf-8")
    assert "## [2026-11-17-6] [idea] an example" in after and "own seed" not in after


@pytest.mark.real_processes
def test_resolve_needs_onto_or_continue(tmp_path, capsys) -> None:
    """147 R13: the bare `resolve <NNN>` is gone: it takes exactly one of `--onto` and
    `--continue`, from the command line and from the function alike."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", "lone's one")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False)
    assert code == 1 and "--onto" in out["refusals"][0] and "--continue" in out["refusals"][0]
    script = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    for args in (["resolve", "001"], ["resolve", "001", "--onto", "main", "--continue"]):
        done = subprocess.run([sys.executable, str(script), *args], cwd=tree,
                              capture_output=True, encoding="utf-8")  # fmt: skip
        assert done.returncode == 2, (args, done.stdout, done.stderr)


@needs_uv
def test_resolve_onto_the_base_outside_a_train(tmp_path, capsys) -> None:
    """147 R13: outside a train, `--onto` takes the base branch alone, by name or by its tip, and
    rebases the change's own commits from their merge base: `stacked`, then `current`; it writes
    no train state and opens no landing round; any other commit is refused."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", "lone's one")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    tip = _git(root, "rev-parse", "main")
    old = _git(tree, "rev-parse", "HEAD^")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=old)
    assert code == 1 and "only the base branch" in out["refusals"][0], out
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert (code, out["state"]) == (0, "stacked"), out
    assert _git(tree, "rev-parse", "HEAD^") == tip
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=tip)
    assert (code, out["state"]) == (0, "current"), out
    assert factory.read_train(root) is None, "no train state written"
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"


# A landing behaviour check filed with no evidence record (280), and one whose record shows its
# command run (`_recorded()`).
NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"


def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    """A ready change whose landing stacked it onto a base branch that moved, through a train of
    one: round `land-1` open, its behaviour check to run (and the gate first, when `config` names
    one)."""
    root = _repo(tmp_path)
    if config:
        _config(root, config)
    tree = _ready(root, "mended", "mended's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    return root, tree


def _replies(
    monkeypatch, reply: str, figures: dict | None = None, ran: str | None = None
) -> list[list[str]]:
    """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
    the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
    in order."""
    calls: list[list[str]] = []

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        return 0, [reply], None, figures, said_calls(reply if ran is None else ran)

    monkeypatch.setattr(factory, "_claude", fake)
    return calls


@needs_uv
def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:
    """121: a commit that reaches the base branch after the landing rebased the change is never
    in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    rebased_onto = _git(root, "rev-parse", "main")
    (root / "later.txt").write_text("filed after the rebase\n", encoding="utf-8")
    _git(root, "add", "later.txt")
    _git(root, "commit", "-q", "-m", "main moves again, under the landing")
    moved = _git(root, "rev-parse", "main")
    (folder / "reviews" / "land-1" / "code.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: later.txt:1: put it back\n", encoding="utf-8"
    )
    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
        prompt = factory._land_task(tree, folder, task, role)[0]
        assert f"git diff {rebased_onto}...HEAD" in prompt, prompt
        assert moved not in prompt and "may have moved" in prompt, prompt
    named = _git(tree, "diff", "--name-only", f"{rebased_onto}...HEAD").splitlines()
    assert "later.txt" not in named and "README.md" in named, named
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out["state"]) == (0, "moved"), "the script catches the move, never a review"


@needs_uv
def test_a_landing_review_with_no_fork_point_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """121: with no merge base to read the round's diff from, the landing's review and verify
    are refused, never handed a diff against the base branch's tip."""
    root = _repo(tmp_path)
    tree = _ready(root, "forkless", "forkless's one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
    _move(root, 1)
    _git(tree, "rebase", "-q", "main")  # by hand, outside a train
    folder = _folder(tree)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "reviews" / "land-1" / "code.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: README.md:1: name it\n", encoding="utf-8"
    )
    real = factory._git
    monkeypatch.setattr(
        factory, "_git", lambda r, *a: None if a[:1] == ("merge-base",) else real(r, *a)
    )
    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
        refused = factory._land_task(tree, folder, task, role)
        assert isinstance(refused, str) and "no fork point between main and HEAD" in refused


@needs_uv
def test_a_landing_review_missing_an_exit_is_mended_not_stopped(tmp_path, capsys) -> None:
    """109 R1: a landing behaviour check with no evidence record (280) is a mend, not a stop."""
    root, tree = _landing(tmp_path, capsys)
    reviews = _folder(tree) / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt reopens.\n", encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no section at all"


@needs_uv
def test_a_landing_verdict_that_disagrees_is_mended(tmp_path, capsys) -> None:
    """109 R2, 140 R6–R7, 301: a landing reply whose verdict follows prose is read where it
    stands; one whose verdict lines disagree, none of them first, or that holds none, is a mend
    for its role."""
    root, tree = _landing(tmp_path, capsys)
    reviews = _folder(tree) / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text("I ran it.\n\n" + PASSED, encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass" and not out["problems"], out
    (reviews / "behaviour.md").write_text("I ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    (reviews / "behaviour.md").write_text("I couldn't run it.\n", encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no verdict: asked for one"


@needs_uv
def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(
    tmp_path, capsys, monkeypatch
) -> None:
    """301: a landing reviewer whose reply holds no VERDICT: line is resumed by `land-mend`, told
    the script found none, then asked afresh by `land-reask`, told the same, then the round stops
    naming `/sdlc:ship`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    unread = "I started on it.\n"
    reply.write_text(unread, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    told = factory.prompt_part("mend", "no-verdict")
    calls = _replies(monkeypatch, unread)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to give its verdict"
    assert calls[0][calls[0].index("-p") + 1] == told
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    argv = calls[1]
    assert "--session-id" in argv and "--resume" not in argv
    prompt = argv[argv.index("-p") + 1]
    assert "Review landing round 1" in prompt and prompt.endswith(told), prompt
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]


@needs_uv
def test_a_landing_bare_changes_is_mended_never_arbitrated(tmp_path, capsys, monkeypatch) -> None:
    """419 R4: a landing reviewer's `VERDICT: CHANGES` with no `- CHANGE:` line is its role's to
    give again: `mend`, told the `no-change` part, then `reask`, then the ship-by-hand stop; never
    `arbitrate`, nor a bare stop."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    bare = "VERDICT: CHANGES\n\nIt breaks on reopen.\n"
    reply.write_text(bare, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    assert out["problems"] == [factory._bare_changes(1, "behaviour", "land")], out
    calls = _replies(monkeypatch, bare)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    assert calls[0][-2:] == ["--resume", "s-b"]
    assert calls[0][calls[0].index("-p") + 1] == factory.prompt_part("mend", "no-change")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop" and "/sdlc:ship 001" in out["problems"][-1], out


@needs_uv
def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
    """419 R12: a landing reviewer whose every command was refused for the machine's room has its
    PASS left out of `reviews`: `land-verdicts` names `mend`, never `pass`; the `land-mend`
    resumes it, told the `unrun` part, under the whole-session hold; once its session runs its
    commands, the PASS counts."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    busy = f"Exit code 75\n{folder.name}: the machine's slots stayed short for 300s, so the "
    busy += "command didn't run"
    refused = [{"command": "head -5 intent.md", "exit": 75, "why": None, "output": busy}]
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [PASSED], None, None, refused))
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
    assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out
    session = out["session"]
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    assert "behaviour" not in out["reviews"], "an unrun PASS never counts toward pass"
    assert factory.UNRUN_MARK in out["problems"][0], out
    seen = []

    def mend(argv, cwd):
        seen.append((argv, factory.AGENT_HOLD.get("commands"), factory.AGENT_HOLD["weight"]))
        return 0, [PASSED], None, None, said_calls(PASSED)

    monkeypatch.setattr(factory, "_claude", mend)
    monkeypatch.setattr(factory, "command_slots", lambda *a: {"version": "x", "where": tmp_path})
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0 and "unrun" not in out, out
    [(argv, commands, weight)] = seen
    assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
    assert commands is None and weight > 0, "held whole, with no per-command wrapper"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass" and "behaviour" in out["reviews"], out


@needs_uv
def test_a_landing_stops_for_cause_even_beside_a_mendable_problem(tmp_path, capsys) -> None:
    """109 R6: a red landing gate beside a missing record stops the landing: no mend moves it."""
    config = '[commands]\ncheck = "test ! -f broken.txt"\n'
    root, tree = _landing(tmp_path, capsys, config)
    (tree / "broken.txt").write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"]) == (1, "FAIL"), out
    (_folder(tree) / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop" and not out.get("mend"), out
    assert any("ship it by hand" in p for p in out["problems"]), out


@needs_uv
def test_a_landing_mend_writes_into_its_landing_round(tmp_path, capsys, monkeypatch) -> None:
    """109 R4: `land-mend` runs a new behaviour check, told to run what its claims rest on again,
    and writes its reply over `reviews/land-1/behaviour.md`, never under `reviews/round-*`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    reply.write_text(NO_EXIT, encoding="utf-8")
    before = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
    calls = _replies(monkeypatch, PASSED)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
    prompt = calls[0][calls[0].index("-p") + 1]
    assert "Review landing round 1" in prompt and "## Evidence" in prompt, prompt
    assert "--session-id" in calls[0], "a new behaviour check"
    assert reply.read_text(encoding="utf-8") == PASSED
    after = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
    assert after == before, "the build round untouched"
    assert (folder / "runs" / "mended").read_text(encoding="utf-8") == "behaviour land-1\n"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass", out


@needs_uv
def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    """290 R1, R2: a landing mend and a landing reask each write `runs/mend-causes`'s line, the
    `runs/mended` line it explains and the stop's causes, read from the landing's own verdict
    before the session runs; `runs/mended` keeps its shape."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    (folder / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    # The session runs nothing: the mend answers a missing record, the reask a session that ran no
    # command (563).
    _replies(monkeypatch, NO_EXIT, ran="")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    causes, mended = folder / factory.run_records.MEND_CAUSES, folder / factory.run_records.MENDED
    assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\n"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "reask", out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    # The mend's fresh session ran nothing.
    assert causes.read_text(encoding="utf-8").splitlines() == [
        "behaviour land-1 no-record", "behaviour land-1 reask no-evidence"
    ]  # fmt: skip
    assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"


@needs_uv
def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
    """109 R3, R10: each role is mended once a landing round; a build round's mend and a
    landing's never use up each other's. An arbiter whose answers can't be read is resumed."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reviews = folder / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text("Ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    _recorded(reviews / "behaviour.md")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "mended").write_text("behaviour 1\n", encoding="utf-8")
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    calls = _replies(monkeypatch, "Ran it again.\nVERDICT: CHANGES\n" + PASSED)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, "a build round's mend leaves the landing's"
    assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to put its verdict first"
    assert factory.mended(folder) == {("behaviour", 1)}, "and the landing's leaves the build's"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "reask", "still disagreeing after its one mend: asked afresh (264)"
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 1 and "not a mend for behaviour" in out["refusals"][0], out
    assert len(calls) == 1, "refused before any session"

    (reviews / "behaviour.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: README.md:1: keep both\n\n## Evidence\n$ true\nexit: 0\n",
        encoding="utf-8",
    )
    _recorded(reviews / "behaviour.md")
    # 111: an answer naming no change of the landing round says which round: land-1, not round 1.
    (reviews / "verified.md").write_text("- KEPT: behaviour: C9: made up\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert any("C9, which no change of land-1 is" in p for p in out["problems"]), out
    assert not any("round 1" in p for p in out["problems"]), out
    (reviews / "verified.md").write_text("- **KEPT:** behaviour: C1: keep both\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["arbiter"]), out
    assert "reviews/land-1/verified.md" in out["problems"][0], out
    (folder / "runs" / "arbiter.sessions").write_text("s-v\n", encoding="utf-8")
    calls = _replies(monkeypatch, "- DROPPED: behaviour: C1: README.md:1: keep both — it does\n")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "arbiter", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/verified.md"), out
    assert calls[0][-2:] == ["--resume", "s-v"] and "- KEPT: <role>: C<n>:" in calls[0][2]
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass", out


@needs_uv
def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
    """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
    build round's; `land-reask` runs that role in a fresh session, writes over its reply under
    `reviews/land-<n>/`, records the landing step `mend`, and is refused out of turn, a second
    time, or under autopilot; after it, the round stops naming `/sdlc:ship`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    reply.write_text(NO_EXIT, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    mended = folder / "runs" / "mended"
    mended.write_text("behaviour 1\nbehaviour 1 reask\n", encoding="utf-8")
    # The fresh session runs nothing its reply cites, so the reply is still unread after it (280).
    calls = _replies(monkeypatch, NO_EXIT, ran="")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "not a reask for behaviour" in out["refusals"][0], "its mend is left"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
    with mended.open("a", encoding="utf-8", newline="\n") as f:
        f.write("behaviour land-1\n")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "autopilot never asks one" in out["refusals"][0] and not calls
    monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
    sessions = folder / "runs" / "reviewer-behaviour.sessions"
    before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
    [argv] = calls
    assert "--session-id" in argv and "--resume" not in argv
    assert "Review landing round 1" in argv[argv.index("-p") + 1]
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "mend", step
    assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
    assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


def test_the_landing_loop_names_its_mend() -> None:
    """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""
    assert factory.train.RUN_STEPS["mend"] == (
        ("agent", "{change}", "--task", "land-mend", "--role", "{role}"),
    )


def _move(root: Path, n: int) -> None:
    """The base branch moves on, touching nothing a change does: another session's landing."""
    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", f"elsewhere-{n}.txt")
    _git(root, "commit", "-q", "-m", f"main moves on, {n}")


def _bound(root: Path, moves: int) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(f"[land]\nmoves = {moves}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"land.moves = {moves}")


def _behind_by(root: Path, n: int, start: int = 0) -> None:
    """The base branch moves on by `n` commits, the first of them editing README.md's last line,
    which the change's first line leaves alone."""
    for k in range(start, start + n):
        if k == 0:
            (root / "README.md").write_text("one\ntwo\nthree, said main\n", encoding="utf-8")
            _git(root, "commit", "-q", "-am", "main edits README")
        else:
            _move(root, k)


def _behind_entry(root: Path, capsys) -> dict:
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, batch
    return batch["batch"][0]


@needs_uv
def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    """289 R1: a change 19 commits behind the base (bound 20) has no `behind` signal; at 25 it
    has one, naming the count, a path both changed, and `leave one out`, so the batch isn't clear;
    and `land-check`'s `signal_kinds` names it."""
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 19)
    entry = _behind_entry(root, capsys)
    assert "behind" not in entry["signal_kinds"], entry["signals"]
    _behind_by(root, 6, start=19)
    entry = _behind_entry(root, capsys)
    assert entry["change"] == tree.name and "behind" in entry["signal_kinds"], entry
    said = entry["signals"][entry["signal_kinds"].index("behind")]
    assert "25 commits behind main" in said and "README.md" in said, said
    assert factory.landing.BEHIND_SAID in said, said
    # 580 R8: a conflict git can't settle goes to the landing agent, never to the person.
    behind_said = factory.landing.BEHIND_SAID
    assert "landing agent" in behind_said and "reviewed again" in behind_said, behind_said
    assert "by hand" not in behind_said, behind_said
    assert "elsewhere-" not in said, "only the paths both sides changed"
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False
    assert "behind" in factory.landing.SIGNAL_KINDS


@needs_uv
def test_the_bring_up_reads_only_how_far_behind(tmp_path, monkeypatch) -> None:
    """693 R20: `train._bring_up_behind()` reads each change's count behind the base
    (`landing._behind_count()`) and never the paths both changed, a `diff --name-only`."""
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 3)
    calls = git_calls(monkeypatch)
    state = {"changes": {tree.name: {}}}
    picked = [{"change": tree.name, "worktree": str(tree)}]
    out = factory.train._bring_up_behind(root, {"land": {"behind": 20}}, state, picked, "main")
    assert out == ({}, {}, {}, []), out
    assert any("rev-list" in c and "--count" in c for c in calls), calls
    assert not any("diff" in c and "--name-only" in c for c in calls), calls


@needs_uv
def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    """415: the landing's question names bringing a far-behind change up to date; `train
    --begin`, after the yes, does it by `fresh`'s own move, so the change sits on today's base,
    its uncommitted work carried, before the train first stacks or commits it."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and batch["batch"][0]["behind"] is True, batch
    question = batch["details"]
    assert "its far-behind changes brought up to date on main before its first stack" in question
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
    assert list(out["brought_up"]) == [tree.name], out
    assert _git(tree, "merge-base", "HEAD", "main") == _git(root, "rev-parse", "main")
    carried = (tree / "README.md").read_text(encoding="utf-8")
    assert carried == "stale's one\ntwo\nthree, said main\n", "its work carried onto main's"
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", tree.name, []), out


def _far_conflict(root: Path) -> Path:
    """A ready change 25 commits behind main, main having edited the line its work edits, so git
    can't bring it up to date: its worktree."""
    stale = _ready(root, "stale", "stale's one")
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the same line")
    for k in range(1, 25):
        _move(root, k)
    return stale


def _kept_to_resolve(root: Path, stale: Path, capsys, monkeypatch, by: str = "person") -> dict:
    """`train --begin` over the far-behind `stale` alone, no agent allowed to run, then `land` and
    the stack the reading names: the stack's output, its conflict met."""
    L = factory.train
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by=by)
    assert code == 0 and out["state"] == "begun", out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", stale.name, []), out
    code, out = _run(capsys, factory.landing.cmd_land, stale, "001", by)
    assert (code, out["state"]) == (0, "committed"), out
    code, reading = _run(capsys, L.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", stale.name), reading
    assert reading["onto"] == _git(root, "rev-parse", "main"), "onto the base's tip"
    code, out = _run(capsys, L.cmd_resolve, stale, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["conflicted"]) == (0, "conflict", ["README.md"]), out
    return out


@needs_uv
def test_a_far_behind_change_git_cant_bring_up_stays_in_the_train(
    tmp_path, capsys, monkeypatch
) -> None:
    """580 R1, R2: a far-behind change whose conflict git can't settle stays in the train: begin
    aborts the move as `fresh` does, leaves its branch and worktree as they were, ejects nothing
    and lists it under `to_resolve`, never `left_out`, a batch of it alone beginning. No agent
    runs at begin; its landing commit is made on the base it had, and its first stack onto the
    base's tip meets the conflict, which the reading hands to the resolver."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    head, old = _git(stale, "rev-parse", "HEAD"), _git(stale, "merge-base", "HEAD", "main")
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["state"] == "begun", out
    assert out["brought_up"] == {} and out["left_out"] == [], out
    assert [o["change"] for o in out["to_resolve"]] == [stale.name], out
    reason = out["to_resolve"][0]["reason"]
    assert "conflicts with main in README.md" in reason, reason
    assert "first stack" in reason and "landing agent" in reason and "again" in reason, reason
    train = factory.read_train(root)
    assert train["changes"][stale.name]["ejected"] is None and train["ejections"] == [], train
    assert _git(stale, "rev-parse", "HEAD") == head, "never moved"
    assert not factory._rebasing(stale), "the move aborted"
    assert (stale / "README.md").read_text(encoding="utf-8").startswith("stale's one\n")
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", stale.name, []), out
    code, out = _run(capsys, factory.landing.cmd_land, stale, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(stale, "merge-base", "HEAD", "main") == old, "committed on the base it had"
    code, reading = _run(capsys, L.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", stale.name), reading
    assert reading["onto"] == _git(root, "rev-parse", "main"), "onto the base's tip"
    code, out = _run(capsys, L.cmd_resolve, stale, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["conflicted"]) == (0, "conflict", ["README.md"]), out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["files"]) == ("resolve", stale.name, ["README.md"])


@needs_uv
def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    tmp_path, capsys, monkeypatch
) -> None:
    """580 R3: the kept change's resolution takes the stack's own path: `resolve --continue`
    marks the round the stack opened as resolved, and the reading names that round's review, and
    never `close`, until every reviewer at the run's depth passes it; landed `--by auto`, `land
    --close` refuses it until then too."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    stacked = _kept_to_resolve(root, stale, capsys, monkeypatch, by="auto")
    resolved = "stale's one, and main's\ntwo\nthree\n"
    (stale / "README.md").write_text(resolved, encoding="utf-8")
    code, out = _run(capsys, L.cmd_resolve, stale, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(stale, "rev-parse", "HEAD^") == _git(root, "rev-parse", "main"), "stacked"
    folder = stale / ".sdlc" / "work" / stale.name
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker == [f"land-{stacked['round']}", "README.md"], marker
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("review", stale.name), out
    assert set(out["verdict"]["missing"]) == set(REVIEWED)
    code, out = _run(capsys, factory.landing.cmd_land_close, stale, "001")
    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    reviews = folder / "reviews" / f"land-{stacked['round']}"
    for role in REVIEWED:
        evidence = "\n\n## Evidence\n$ true\nexit: 0\n" if role == "behaviour" else "\n"
        (reviews / f"{role}.md").write_text(f"VERDICT: PASS{evidence}", encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, stale, "001")
    assert out["next"] == "pass", out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("close", stale.name), out


@needs_uv
def test_a_begin_move_refused_otherwise_is_left_out(tmp_path, capsys, monkeypatch) -> None:
    """580 R4: every other refusal of begin's move (`base` not running or refusing as not
    resolvable, `resolve` refusing, `resolve --abort` refusing) is `refused`, and leaves the change
    out from the start, ejected on a refusal with its reason, as before; the rest begin."""
    stands = {
        "base didn't run": {"base": None},
        "base not resolvable": {"base": {"action": "refused", "resolvable": False,
                                         "reason": "a merge under way"}},
        "resolve refused": {"base": {"action": "refused", "resolvable": True},
                            "resolve": {"state": "refused", "reason": "dirty"}},
        "abort refused": {"base": {"action": "refused", "resolvable": True},
                          "resolve": {"state": "conflict", "conflicted": ["README.md"]},
                          "--abort": {"state": "refused", "reason": "no rebase"}},
    }  # fmt: skip
    for kind, said in stands.items():
        with monkeypatch.context() as patched:
            patched.setattr(factory, "_sdlc", lambda args, cwd, said=said, **more: (
                1, said["--abort" if "--abort" in args else args[0]], "it didn't run"
            ))  # fmt: skip
            state, undo, why, _ = factory.fresh_branch(tmp_path, "001-stale", "main")
        assert (state, undo) == ("refused", None) and why, (kind, state, why)
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    late = _ready(root, "late", "late's one")
    why = "sdlc.py base refused: a merge under way"
    monkeypatch.setattr(factory, "fresh_branch", lambda tree, name, base: (
        ("refused", None, why, None) if name == stale.name else ("current", None, None, None)
    ))  # fmt: skip
    code, out = _run(capsys, L.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 0 and out["to_resolve"] == [], out
    assert [o["change"] for o in out["left_out"]] == [stale.name], out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("commit", late.name), out
    assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(stale.name, "refusal")], out
    assert why in out["ejected"][0]["reason"], out


@needs_uv
def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    """580 R6: a kept change's move is recorded as never made, so `--stop` offers no undo of it:
    stopped straight after begin it is where begin found it; stopped mid-stack, back at its
    landing commit, `pre`."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    head = _git(stale, "rev-parse", "HEAD")
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and [o["change"] for o in out["to_resolve"]] == [stale.name], out
    moved = factory.read_train(root)["changes"][stale.name]["moved"]
    assert (moved["from"], moved["state"], moved["undo"]) == (head, "refused", None), moved
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert _git(stale, "rev-parse", "HEAD") == head, "where begin found it"
    _kept_to_resolve(root, stale, capsys, monkeypatch)
    landed = L._landing_commit(stale, stale.name)
    assert landed is not None
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert not factory._rebasing(stale)
    # Its landing commit, the stop's record amended in: on the base it had, its work on it.
    assert L._landing_commit(stale, stale.name) == _git(stale, "rev-parse", "HEAD")
    assert _git(stale, "rev-parse", "HEAD^") == _git(stale, "rev-parse", f"{landed}^")
    assert _git(stale, "show", "HEAD:README.md").startswith("stale's one\n")


@needs_uv
def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    """583: a change `train --begin` leaves out records the stop every other ejection records, in
    its `runs/land-step.md`: an `eject` after `begin` (never the step its last landing left), its
    problem the reason and the way on; and one `runs/ejections.jsonl` row, cause `refusal`, naming
    the train. A begin that refuses outright records nothing."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _ready(root, "stale", "stale's one")
    folder = _folder(stale)
    _behind_by(root, 25, start=1)
    why = "sdlc.py base refused: it broke"
    monkeypatch.setattr(factory, "fresh_branch", lambda *a, **k: ("refused", None, why, None))
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 1, out
    assert factory.run_records.read_land_stop(folder) is None, "a refused begin records nothing"
    assert not (folder / factory.run_records.EJECTIONS).exists()
    # What an earlier landing left, as 555's read: never the step this stop names.
    earlier = {"step": "recheck", "round": 1, "moves": 0, "limit": 3}
    (folder / "runs").mkdir(exist_ok=True)
    (folder / factory.run_records.LAND_STEP).write_text(
        factory.land_step_text(earlier, "2000-01-01T00:00:00Z"), encoding="utf-8", newline="\n"
    )
    _ready(root, "late", "late's one")
    code, out = _run(capsys, L.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 0 and [o["change"] for o in out["left_out"]] == [stale.name], out
    stop = factory.run_records.read_land_stop(folder)
    assert stop is not None and stop["after"] == factory.run_records.BEGIN_AFTER, stop
    assert stop["after"] == "begin", "AFTER_RE reads it"
    said = stop["problems"][0]
    assert said.startswith("left out of the train: couldn't be brought up to date on main"), said
    assert why in said and said.endswith(
        "bring it up to date with /sdlc:ship 001 from its worktree or sdlc.py resolve; then "
        "/sdlc-factory:land 001"
    ), said
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    began = factory.read_train(root)["began"]
    assert [(json.loads(r)["cause"], json.loads(r)["train"]) for r in rows] == [
        ("refusal", began)
    ], rows


@needs_uv
def test_a_begin_killed_after_a_move_leaves_its_undo(tmp_path, capsys, monkeypatch) -> None:
    """422: `train --begin` records a far-behind change's pre-move commit and its undo in the
    train state before it moves the branch, so a begin killed between the move and the state
    write leaves the record; its undo restores the original commit, work carried; and `--stop`,
    which can't put back a change with no landing commit before its move, names that undo."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)  # main touches nothing the work does, so `reset --keep` can
    head = _git(tree, "rev-parse", "HEAD")
    moving = factory.fresh_branch

    def killed(*args, **kwargs):
        moving(*args, **kwargs)
        raise KeyboardInterrupt("killed after the move")

    monkeypatch.setattr(factory, "fresh_branch", killed)
    with pytest.raises(KeyboardInterrupt):
        L.cmd_train(root, begin=["001"], by="person")
    capsys.readouterr()
    assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main"), "it moved"
    moved = factory.read_train(root)["changes"][tree.name]["moved"]
    assert moved["from"] == head, moved
    assert moved["undo"] == f"git -C {tree} reset --keep {head}", moved
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["put_back"][0]["moved_undo"] == moved["undo"], out
    _git(tree, "reset", "--keep", head)
    assert _git(tree, "rev-parse", "HEAD") == head, "the undo restores the original commit"
    assert (tree / "README.md").read_text(encoding="utf-8").startswith("stale's one\n")


@needs_uv
def test_a_put_back_returns_a_moved_change_to_before_its_move(tmp_path, capsys) -> None:
    """422: a change an earlier train put back at its landing commit, far behind by the next
    train, is moved by that train's begin, and its stop puts it back at the commit it had before
    the move, not the moved one."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _train(root, capsys, [tree], by="person")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    landed = _git(tree, "rev-parse", "HEAD")
    assert _git(tree, "status", "--porcelain") == "", "put back clean"
    _behind_by(root, 25)
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "rebased"}, out
    mine = factory.read_train(root)["changes"][tree.name]
    assert mine["relanded"] is True and mine["moved"]["from"] == landed, mine
    assert _git(tree, "rev-parse", "HEAD") != landed, "moved onto main"
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
    assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"


@needs_uv
def test_a_stop_offers_no_undo_that_would_drop_a_landed_commit(tmp_path, capsys) -> None:
    """422: a far-behind change moved with its work uncommitted, then committed by `land`, is
    put back at that landing commit, the only commit holding its work; `--stop` offers no reset
    to the commit before the move, which would take the work off the branch."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, L.cmd_train, root)
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert L._landing_commit(tree, tree.name) is not None, "still its landing commit"
    shown = _git(tree, "show", "HEAD:README.md")
    assert shown.startswith("stale's one\n"), "its work stays on its landing commit"


@needs_uv
def test_a_stop_straight_after_land_offers_no_undo(tmp_path, capsys) -> None:
    """426 (nit 2026-12-17-19): the same moved change stopped straight after `land`, with no
    train step between to record its `pre`, so only its landing commit (`_landing_commit()`)
    tells `_train_stop()` it is committed: no undo is offered, and its work stays put."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    mine = factory.read_train(root)["changes"][tree.name]
    assert not mine.get("pre") and mine["moved"].get("undo"), "only the landing commit says so"
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert _git(tree, "show", "HEAD:README.md").startswith("stale's one\n"), "its work stays"


def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
    """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
    default 20; a change's own is never read, and a bad value warns and leaves the default."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["behind"] == 20, "the default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change lowers its own bound")
    assert factory.load_config(root)[0]["land"]["behind"] == 20, "never the change's own"
    _git(root, "checkout", "-q", "main")
    for bad in ("0", "true", '"5"'):
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(f"[land]\nbehind = {bad}\n", "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"land.behind = {bad}")
        cfg, warnings = factory.load_config(root)
        assert cfg["land"]["behind"] == 20, bad
        assert any("land.behind" in w for w in warnings), (bad, warnings)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "land.behind = 5")
    assert factory.load_config(root)[0]["land"]["behind"] == 5


def test_a_check_joining_lines_survives_a_rewrap(tmp_path, capsys) -> None:
    """289 R15, 652 R1: on a prose file whose phrase a rewrap split across two lines, the check
    written to the template's rule (its own phrase example, whitespace a class) passes through the
    runner `sdlc.py accept` uses, and the single-line grep of the same phrase fails: the rule does
    what it says."""
    template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
    rule = next(ln for ln in template.splitlines() if "a rewrap can split" in ln)
    example = re.search(r"`(grep -qzE .+?)`", rule).group(1)
    phrase = "a phrase that wraps"
    joined = example.replace("<file>", "NOTES.md").replace(
        "a[[:space:]]+b", phrase.replace(" ", "[[:space:]]+")
    )
    root = _repo(tmp_path)
    (root / "NOTES.md").write_text("- This is a phrase that\n  wraps across two lines.\n", "utf-8")
    _git(root, "add", "NOTES.md")
    _git(root, "commit", "-q", "-m", "notes")
    assert sdlc.cmd_new(root, "rewrap", 1, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").iterdir())
    (_folder(tree) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n"
        f"## Joined\n\n```sh\n{joined}\n```\n\n"
        f"## One line\n\n```sh\ngrep -qF '{phrase}' NOTES.md\n```\n",
        encoding="utf-8",
    )
    capsys.readouterr()
    code = sdlc.cmd_accept(tree, "001")
    out = json.loads(capsys.readouterr().out)
    passed = {c["name"]: c["passed"] for c in out["checks"]}
    assert passed == {"Joined": True, "One line": False}, out
    assert code == 1


def _pass_behaviour(folder: Path, n: int) -> None:
    (folder / "reviews" / f"land-{n}" / "behaviour.md").write_text(
        _verdict("behaviour"), encoding="utf-8"
    )
    _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")


def _agents_sections(text: str) -> list[str]:
    """findings.md's sections a factory role raised, as written."""
    sections = ["## " + s for s in text.split("\n## ")[1:]]
    return [s for s in sections if any(f"\nBy: {r}" in s for r in factory.run_records.REVIEWERS)]


@needs_uv
def test_a_landing_writes_its_rounds_findings_into_its_commit(tmp_path, capsys) -> None:
    """127: `land --close` writes the landing rounds' findings into findings.md beside carry's,
    in the same shape, each `Class:` naming its landing round, before the record is amended in: a
    kept change `fixed`, a dropped one `wrong` with the arbiter's why, a pre-existing problem
    `recorded`, each once, and one a build round raised too only once. A rerun (the base moved)
    changes none of the agents' sections, ship's own stays, and the commit has no
    `Sdlc-Findings`."""
    root = _gated(tmp_path)
    tree = _ready(root, "late", "late's one")
    folder = _folder(tree)
    old = "README.md:3: an old fault"
    (folder / "reviews" / "round-1" / "behaviour.md").write_text(
        _verdict("behaviour") + f"- PREEXISTING: {old}\n", encoding="utf-8"
    )
    _recorded(folder / "reviews" / "round-1" / "behaviour.md")
    assert _run(capsys, factory.cmd_carry, tree, "001")[1]["findings"] == 1
    ship = (
        "## F9. [important] [correctness] Ship's own\n\nEvidence: README.md:1\nClass: logic\n"
        "Disposition: fixed"
    )
    path = folder / "findings.md"
    path.write_text(path.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + ship + "\n")
    _move(root, 1)
    out = _stack(root, tree, capsys, "person")
    assert (out["state"], out["round"]) == ("stacked", 1), out
    kept, dropped, pre = "README.md:1: says late", "README.md:2: two is wrong", "README.md:9: slow"
    land = folder / "reviews" / "land-1"
    (land / "behaviour.md").write_text(
        _verdict("behaviour", "CHANGES", (kept, dropped))
        + f"- PREEXISTING: {pre}\n- PREEXISTING: {old}\n",
        encoding="utf-8",
    )
    _recorded(land / "behaviour.md")
    (land / "verified.md").write_text(
        f"- KEPT: behaviour: {kept}\n- DROPPED: behaviour: {dropped} — not in the code\n",
        encoding="utf-8",
    )

    _move(root, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state")) == (0, "moved"), out
    rel = f".sdlc/work/{tree.name}/findings.md"
    first = _git(tree, "show", f"HEAD:{rel}")
    assert _git(tree, "status", "--porcelain") == "", "the findings are in the commit"
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["round"]) == (0, "stacked", 2), out
    _pass_behaviour(folder, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out

    landed = _git(root, "show", f"main~1:{rel}")
    # Kept in the last landing round, with none after it, it was never claimed fixed; once round
    # 2 passes, it is. Nothing else changes.
    before = [s.replace("Disposition: recorded", "Disposition: fixed") if kept in s else s
              for s in _agents_sections(first)]  # fmt: skip
    assert _agents_sections(landed) == before, "a rerun rewrites only what moved"
    assert (
        f"{kept}\n\nEvidence: README.md:1\nClass: behaviour review, landing round 1\n"
        "Disposition: recorded" in first
    )
    assert ship in landed, "ship's own section is kept as written"
    found = [
        (e["disposition"], e["class"], e["reason"])
        for e in sdlc._findings_from_text(landed)[0]
        if e["by"] == "behaviour"
    ]
    assert found == [
        ("recorded", "behaviour review, round 1", None),
        ("fixed", "behaviour review, landing round 1", None),
        ("wrong", "behaviour review, landing round 1", "not in the code"),
        ("recorded", "behaviour review, landing round 1", None),
    ], found
    for text in (kept, dropped, pre, old):
        assert landed.count(text.split(": ", 1)[1]) == 2, f"{text}: its heading and line, once"
    assert sdlc._findings_from_text(landed)[1] == [], "it reads as sdlc reads it"
    assert "Sdlc-Findings" not in _git(root, "log", "-1", "--format=%B", "main~1")


@needs_uv
def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:
    """R4: the base moves after the train's check and before close's merge, so close refuses. The
    landing reads the base's tip again and says `moved`, never matching close's words."""
    root = _repo(tmp_path)
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    real = factory._sdlc

    def racing(args: list[str], cwd: Path):
        if args[0] == "close":
            _move(root, 1)
            return 1, {"refusals": ["anything at all"], "done": []}, "anything at all"
        return real(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", racing)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state"), out.get("moves")) == (0, "moved", 1), out
    step = factory.run_records.read_land_step(
        _git(
            tree, "show", f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}"
        )
    )
    assert (step["step"], step["moves"]) == ("stack", 1), "back to its stack, the move counted"
    monkeypatch.setattr(factory, "_sdlc", real)
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "stack", "onto the base anew"


@needs_uv
def test_a_train_follows_a_move_its_close_pulled_in(tmp_path, capsys) -> None:
    """685 R16: the remote's base moves after the train's check by more than the register, so
    `sdlc.py close` pulls it in and refuses. The train follows the move it finds there: `moved`,
    back to its stack, nothing landed and no stop recorded."""
    root = _repo(tmp_path)
    bare = tmp_path / "origin.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    mate = tmp_path / "mate"
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    (mate / "theirs.txt").write_text("theirs\n", encoding="utf-8", newline="\n")
    _git(mate, "add", "theirs.txt")
    _git(mate, "commit", "-q", "-m", "a teammate's change")
    _git(mate, "push", "-q", "origin", "main")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state"), out.get("moves")) == (0, "moved", 1), out
    assert _git(root, "rev-parse", "main") == _git(mate, "rev-parse", "HEAD"), "the pull's move"
    step = factory.run_records.read_land_step(
        _git(
            tree, "show", f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}"
        )
    )
    assert (step["step"], step["moves"]) == ("stack", 1), "back to its stack, no stop"
    assert tree.is_dir()
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "stack", "onto the base anew"


def _registered(root: Path) -> Path:
    """The scratch host's register, committed on the base branch."""
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text("# Inbox\n\n> The register.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the register")
    return register


def _file_idea(root: Path, register: Path, n: int) -> None:
    """Another session files an idea: `inbox-commit`'s `File` commit, its JSON kept off stdout."""
    register.write_text(
        register.read_text(encoding="utf-8") + f"\n## [2026-10-02-{n}] [idea] Late {n}\n\nx\n",
        encoding="utf-8",
    )
    with contextlib.redirect_stdout(io.StringIO()):
        assert sdlc.cmd_inbox_commit(root) == 0


@needs_uv
def test_a_register_only_move_racing_close_closes_next(tmp_path, capsys, monkeypatch) -> None:
    """270 R5: an `inbox-commit` lands after the train's check and before close's merge, so close
    refuses. The landing follows it as a register-only move: `moved`, `register_only`, `moves`
    unchanged, and the next reading closes the same change, which then merges."""
    root = _repo(tmp_path)
    register = _registered(root)
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    real = factory._sdlc

    def racing(args: list[str], cwd: Path):
        if args[0] == "close":
            _file_idea(root, register, 1)
            return 1, {"refusals": ["anything at all"], "done": []}, "anything at all"
        return real(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", racing)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out) == (
        0, {"change": tree.name, "state": "moved", "register_only": True, "moves": 0}
    ), out  # fmt: skip
    monkeypatch.setattr(factory, "_sdlc", real)
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert (reading["next"], reading["change"]) == ("close", tree.name), reading
    assert (reading["moves"], reading["register_moves"]) == (0, 1), reading
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    assert "Late 1" in register.read_text(encoding="utf-8")


@needs_uv
def test_a_register_only_move_outside_a_train_still_stops(tmp_path, capsys) -> None:
    """270 R8: outside a train, a base that moved by the register alone still stops the close:
    the train is what brings a change up to date."""
    root = _repo(tmp_path)
    register = _registered(root)
    tree = _ready(root, "alone", "alone's one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
    _file_idea(root, register, 1)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "moved since" in out["refusals"][0], out
    assert "was gated" in out["refusals"][0], out


def test_the_bound_on_following_main_is_the_base_branchs(tmp_path) -> None:
    """R5: `[land] moves` is read from the base branch's `factory.toml`: a change that sets its
    own gets the default, and a bad value is a warning and the default."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["moves"] == 3, "the default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 10\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change raises its own bound")
    assert factory.load_config(root)[0]["land"]["moves"] == 3, "never the change's own"
    _git(root, "checkout", "-q", "main")
    _bound(root, 0)
    cfg, warnings = factory.load_config(root)
    assert cfg["land"]["moves"] == 3 and any("land.moves" in w for w in warnings), warnings
    _bound(root, 2)
    assert factory.load_config(root)[0]["land"]["moves"] == 2


# ---------------------------------------------------------------- what no review read (104)


@needs_uv
@pytest.mark.parametrize("reviewed", [False, True], ids=["unreviewed", "reviewed"])
def test_an_unreviewed_patch_is_unreviewed_at_the_landing(tmp_path, reviewed) -> None:
    """456 R17: a done patch round's paths are unreviewed at the landing unless the round was
    reviewed, when its snapshot, newer than every build round's, is what the landing compares."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    ask = factory.patch_path(folder, 1, "ask")
    text = f"ANSWER: D1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.parent.mkdir(parents=True, exist_ok=True)
    ask.write_text(text, encoding="utf-8", newline="\n")
    (tree / "README.md").write_text("patched's one, patched\n", encoding="utf-8")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md"], "running"
    ended = {"round": 1, "next": "done", "review": {"due": reviewed}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ([] if reviewed else ["README.md"])


@needs_uv
def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
    """519 R5: on a change whose landing commit is made, as a train that put it back leaves it, a
    done patch round that ran no review gives `changed since its last review:` for its own paths,
    until `land` amends it in. A file the base ignores and the branch's older rules don't is in
    neither the signal nor the commit: it stays in the worktree, and is no stray to a later round
    it was there before. A reviewed round gives no signal, nor does an unreviewed one before it; a
    round whose ask record won't read gives `no snapshot`."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")

    def patched(k: int, text: str, reviewed: bool) -> None:
        ask = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
        ask += "UNTRACKED: out/gate.log\n" if (tree / "out" / "gate.log").exists() else ""
        factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
        factory.patch_path(folder, k, "ask").write_text(ask, encoding="utf-8", newline="\n")
        (tree / "patched.txt").write_text(text, encoding="utf-8", newline="\n")
        (tree / "out").mkdir(exist_ok=True)
        (tree / "out" / "gate.log").write_text(text, encoding="utf-8")
        ended = {"round": k, "next": "done", "review": {"due": reviewed}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None

    def unreviewed() -> list[str]:
        entry = _run(capsys, factory.landing.cmd_land_check, root, [])[1]["batch"][0]
        kinds = zip(entry["signals"], entry["signal_kinds"], strict=True)
        return [s for s, kind in kinds if kind == "unreviewed"]

    assert unreviewed() == [], "landed, no patch round"
    patched(1, "said more\n", reviewed=False)
    assert unreviewed() == ["changed since its last review: patched.txt"]
    ask = factory.patch_path(folder, 1, "ask")
    kept = ask.read_text(encoding="utf-8")
    garbled = kept + "not a line it holds\n"
    factory._vouch(tree, folder, ask, garbled)
    ask.write_text(garbled, encoding="utf-8", newline="\n")
    assert unreviewed() == ["no snapshot of its last review"], "a round that won't read asks"
    factory._vouch(tree, folder, ask, kept)
    ask.write_text(kept, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "changed since its last review: patched.txt" in out["refusals"][0], out

    def amended(k: int, text: str) -> None:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "show", "HEAD:patched.txt") == text
        assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert (tree / "out" / "gate.log").is_file(), "left where it is"
        record = factory.patch_path(folder, k, "amended")
        assert record.read_text(encoding="utf-8") == "patched.txt\n"

    amended(1, "said more")
    assert unreviewed() == [], "amended in"

    patched(2, "said again\n", reviewed=False)
    assert unreviewed() == ["changed since its last review: patched.txt"]
    patched(3, "said it better\n", reviewed=True)
    assert unreviewed() == [], "a reviewed round, and what came before it"
    amended(3, "said it better")


@needs_uv
@pytest.mark.parametrize("step", ["land", "patched"])
@pytest.mark.parametrize("refusal", ["hook", "lock"])
def test_a_refused_amend_is_made_by_the_next_landing(
    tmp_path, capsys, monkeypatch, step, refusal
) -> None:
    """733: a put-back change's done patch round whose amend git refuses, by a refusing hook or
    an `index.lock` held for the first amend alone, is amended by the next `land` or `land
    --patched`: its commit holds the patch and one `Patched (patch-1)` paragraph, and the worktree
    is clean, though the first try had written its `.amended` record."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    ask, text = factory.patch_path(folder, 1, "ask"), "DIRECTION: R1\nBASE-TREE: "
    text += f"{factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    ended = {"round": 1, "next": "done", "review": {"due": False}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    # `--patched` is a train's step: a train that holds the change live, told nothing.
    monkeypatch.setattr(factory.train, "train_names", lambda *a, **k: ({}, {}))
    monkeypatch.setattr(factory.train, "_train_fail", lambda *a, **k: None)
    command = (
        (factory.landing.cmd_land, tree, "001", "person")
        if step == "land"
        else (factory.landing.cmd_land_patched, tree, "001")
    )
    head = _git(tree, "rev-parse", "HEAD")
    lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
    if refusal == "hook":
        _hook(root, "hook says no")
    else:
        lock.write_text("", encoding="utf-8")
    code, out = _run(capsys, *command)
    assert code == 1, out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
    assert factory.patch_path(folder, 1, "amended").is_file(), "the record the first try wrote"
    if refusal == "hook":
        _hook(root, None)
    else:
        lock.unlink()
    assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    code, out = _run(capsys, *command)
    assert code == 0 and out["state"] in ("committed", "patched"), out
    assert _git(tree, "show", "HEAD:patched.txt") == "said more"
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.count("Patched (patch-1): ") == 1, body
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    assert factory.patch_round.patch_unamended(tree, folder) == []


@needs_uv
def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:
    """519 R5: a file the landing commit holds always lands, the base ignoring it or not: a patch
    round that deletes one names it in the signal, and `land` takes the deletion in."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    (tree / "out").mkdir()
    (tree / "out" / "kept.txt").write_text("kept\n", encoding="utf-8")
    _git(tree, "add", "--", "out/kept.txt")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    ask, text = factory.patch_path(folder, 1, "ask"), "DIRECTION: R1\nBASE-TREE: "
    text += f"{factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")
    (tree / "out" / "kept.txt").unlink()
    ended = {"round": 1, "next": "done", "review": {"due": False}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "out/kept.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded(tmp_path, capsys) -> None:
    """R13, R14: a path that hashes otherwise than in the newest complete build round's snapshot
    was changed after its review. It is a signal, so `auto` is refused. The person's landing says
    so on its commit: `unreviewed=<n>` on `Sdlc-Landed`, and the paths in its body."""
    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    root = _repo(tmp_path)
    tree = _ready(root, "edited", "edited's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
    (folder / "decision.md").write_text(
        (folder / "decision.md").read_text(encoding="utf-8") + "\nA note.\n", encoding="utf-8"
    )
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
        "the change's own folder never counts"
    )
    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    (tree / "added.txt").write_text("by hand\n", encoding="utf-8")
    # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
    _git(tree, "add", "--", "added.txt")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    said = "changed since its last review: README.md, added.txt"
    assert said in batch["batch"][0]["signals"] and batch["clear"] is False, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and said in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Changed since its last review: README.md, added.txt\n" in body, body
    # 246: the file added by hand, staged, is committed, as its body says.
    assert "added.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 2}

    factory.snapshot_path(folder, 1).unlink()
    assert factory.landing.land_unreviewed(tree, folder, cfg) is None
    message = factory.landing.land_message(tree, folder, "person", False, unreviewed=None)
    assert message.rstrip().endswith("Sdlc-Landed: by=person unreviewed=unknown"), message
    assert "No snapshot of its last review." in message
    signals = factory.landing.land_signals(folder, tree, "READY", cfg, unreviewed=None)[0]
    assert "no snapshot of its last review" in signals


@needs_uv
def test_a_path_the_base_ignores_is_never_unreviewed(tmp_path, capsys) -> None:
    """415: gate output under a path the base branch's committed rules ignore, untracked in a
    worktree whose older rules don't, is neither changed since its last review nor in a round's
    snapshot; a path the base doesn't ignore counts as before, and a tracked one always does."""
    root = _repo(tmp_path)
    tree = _ready(root, "ignored", "ignored's one")
    folder = tree / ".sdlc" / "work" / tree.name
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    cfg = factory.load_config(tree)[0]
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "gate output never counts"
    (tree / "other.txt").write_text("by hand\n", encoding="utf-8")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["other.txt"]
    code, out = _run(capsys, factory.cmd_snapshot, tree, "001", 2)
    listed = factory.read_snapshot(folder, 2)
    assert code == 0 and "out/gate.log" not in listed, (out, listed)
    assert {"README.md", "other.txt"} <= set(listed), listed
    _git(tree, "add", "-f", "--", "out/gate.log")
    unreviewed = factory.landing.land_unreviewed(tree, folder, cfg)
    assert unreviewed == ["other.txt", "out/gate.log"], "tracked, it lands, so it counts"


@needs_uv
def test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read(tmp_path, capsys) -> None:
    """277: a landing whose commit failed after `sdlc.py ship` stamped the change `shipped` is
    rerun at `stage: shipped`; its commit still says what changed since the last review, as the
    first attempt would have: the paths in its body and `unreviewed=<n>` on `Sdlc-Landed`. A
    change already landed, its commit made, still reads nothing."""
    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    root = _repo(tmp_path)
    tree = _ready(root, "edited", "edited's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    said = "changed since its last review: README.md"
    assert said in batch["batch"][0]["signals"], batch
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Changed since its last review: README.md\n" in body, body
    assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 1}
    assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"


# ---------------------------------------------------------------- a fix asked at landing (104)


@needs_uv
def test_an_agent_refused_on_its_closes_leaves_nothing_recorded(
    tmp_path, capsys, monkeypatch
) -> None:
    """228 R6: an agent refused because the intent's `closes:` can't go into the ledger writes
    nothing first: no landing step recorded, no session added, and no `claude` started."""
    root = _gated(tmp_path)
    tree = _ready(root, "fixed", "fixed's one")
    folder = tree / ".sdlc" / "work" / tree.name
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 0
    (folder / "reviews" / "land-1").mkdir(parents=True, exist_ok=True)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("\nid:", "\ncloses: [12]\nid:"))
    (folder / "runs" / "builder.sessions").write_text("a-builder-session\n", encoding="utf-8")
    step, sessions = folder / factory.run_records.LAND_STEP, folder / "runs" / "builder.sessions"
    before = {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)}

    def refuse(root: Path, line: str) -> None:
        raise OSError("the ledger is locked")

    started: list = []
    monkeypatch.setattr(factory, "_append_ledger", refuse)
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
    assert code == 1, out
    assert out["refusals"][0].startswith("couldn't record the intent's closes: in the ledger:")
    assert {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)} == before
    assert started == [], "no session started"


@needs_uv
def test_conflict_markers_outside_a_train_keep_their_words(tmp_path, capsys) -> None:
    """298 R8: outside a train, `resolve --continue`'s conflict-marker refusal still names
    `sdlc.py resolve <n> --continue` and `--abort`, never the train's eject."""
    root = _repo(tmp_path)
    tree = _ready(root, "alone", "alone's one")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the first line")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert out["state"] == "conflict" and "README.md" in out["conflicted"], out
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert code == 1 and "conflict markers left" in out["refusals"][0], out
    step = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    plain = step["problems"][0]
    assert "sdlc.py resolve 001 --continue" in plain and "--abort" in plain, plain
    assert "eject" not in plain and "factory.py resolve" not in plain, plain


def _ignoring_base(tmp_path: Path) -> tuple[Path, Path]:
    """A worktree on `008-reopen-drafts` whose base branch, `main`, ignores `*.log` and whose own
    rules ignore nothing, and its change folder."""
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / ".gitignore").write_text("*.log\n", encoding="utf-8")
    _git(tree, "init", "-q", "-b", "main")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "init")
    _git(tree, "checkout", "-q", "-b", "008-reopen-drafts")
    (tree / ".gitignore").write_text("", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "the branch's rules ignore no log")
    return tree, tree / ".sdlc" / "work" / "008-reopen-drafts"


def test_one_reader_lists_the_untracked_paths_outside_a_change(tmp_path) -> None:
    """515 R1: `untracked_outside()` lists every untracked path outside the folder it is given and
    `STATE_FILES`, those the base branch ignores included: given the change's own folder, another
    change's file is listed, and given `.sdlc/work`, it isn't. The folder is named by its resolved
    path, so a worktree reached through a symlink still leaves the folder's own files out."""
    tree, folder = _ignoring_base(tmp_path)
    other = tree / ".sdlc" / "work" / "002-other"
    for path in (tree / "new.txt", folder / "notes.md", other / "notes.md",
                 tree / ".sdlc" / "last-id", tree / "debug.log"):  # fmt: skip
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n", encoding="utf-8")
    entries = factory.landing._status_entries(tree)
    own = factory.landing.untracked_outside(entries, tree, folder)
    assert sorted(own) == [".sdlc/work/002-other/notes.md", "debug.log", "new.txt"], own
    every = factory.landing.untracked_outside(entries, tree, tree / ".sdlc" / "work")
    assert sorted(every) == ["debug.log", "new.txt"], every
    real = tmp_path / "real"
    (real / ".sdlc" / "work" / "001-x").mkdir(parents=True)
    link = tmp_path / "link"
    link.symlink_to(real, target_is_directory=True)
    entries = [("??", ".sdlc/work/001-x/notes.md"), ("??", "new.txt"), (" M", "README.md")]
    found = factory.landing.untracked_outside(entries, real, link / ".sdlc" / "work" / "001-x")
    assert found == ["new.txt"], found


def test_ship_args_and_the_fix_share_one_untracked_list(tmp_path) -> None:
    """298 R7 (2026-12-04-37), 515 R3: `_ship_args()` adds exactly the untracked files
    `untracked_outside()` lists but those the base branch ignores (`_base_ignored()`), and leaves
    those, run on a worktree holding one the build wrote, one the base branch ignores and the
    change folder's own (502 R12)."""
    tree, folder = _ignoring_base(tmp_path)
    (folder / "build").mkdir(parents=True)
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    for name in ("new.txt", "debug.log"):
        (tree / name).write_text("x\n", encoding="utf-8")
    factory.snapshot_path(folder, 1).write_text("abc  new.txt\n", encoding="utf-8")
    every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
    ignored = factory.landing._base_ignored(tree, every)
    assert sorted(every) == ["debug.log", "new.txt"] and ignored == {"debug.log"}, every
    args, why, _ = factory.landing._ship_args(tree, folder)
    assert why is None, why
    adds = [a for a in args if a.startswith("--add=")]
    assert adds == [f"--add={p}" for p in every if p not in ignored], args
    assert [a for a in args if a.startswith("--leave=")] == [f"--leave={p}" for p in ignored], args


def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:
    """108: both resolves refuse a file only for a marker git writes, a whole line. Each script's
    own source and a register quoting the run mid-line (bug 51's wording, and the check the
    scripts held) pass; a real marker of each kind is refused, and the factory's copy of the
    pattern is `sdlc.py`'s."""
    assert factory.CONFLICT_MARKER_RE.pattern == sdlc.CONFLICT_MARKER_RE.pattern
    run = "<" * 7
    quoted = f'## [2026-11-17-51] [bug] A resolve refuses "{run}"\n\nif "{run}" in text:\n'
    sources = [Path(sdlc.__file__), Path(factory.__file__)]
    sources += [Path(sdlc.__file__), Path(factory.__file__)]
    texts = [quoted, "a heading\n========\n", *(p.read_text(encoding="utf-8") for p in sources)]
    real = [f"{run} HEAD\nours\n", "ours\n=======\ntheirs\n", f"theirs\n{'>' * 7} abc1234\n"]
    for mod in (factory, sdlc):
        for text in texts:
            assert not mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text[:60])
        for text in real:
            assert mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text)


# ---------------------------------------------------------------- the landing's step record (133)


def _land_step(folder: Path) -> dict | None:
    path = folder / factory.run_records.LAND_STEP
    return (
        factory.run_records.read_land_step(path.read_text(encoding="utf-8"))
        if path.is_file()
        else None
    )


def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    rel = (folder / factory.run_records.LAND_STEP).relative_to(tree).as_posix()
    return factory.run_records.read_land_step(_git(tree, "show", f"{rev}:{rel}"))


@pytest.mark.portable
def test_every_landing_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    """2026-11-18-20: a stop a tool's words caused is recorded with a plain line first, saying what
    failed and what to do, the raw text under it, and the output keeps the raw words. Each of
    `_amend_record()`'s whys has one, naming the way on and none of git's words; a stop at the
    landing's close the same; the bound on the base branch's moves names `/sdlc:close`, since the
    change is committed by then (`/sdlc:ship` only as what brings it up to date first)."""
    folder = tmp_path / ".sdlc" / "work" / "012-draft-land"
    (folder / "runs").mkdir(parents=True)
    why = "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    plain = factory.landing._amend_plain(why, "012")
    code, out = _run(
        capsys, factory.landing._land_refused, tmp_path, folder, {"state": "x"}, why, plain
    )
    assert (code, out["state"], out["refusals"]) == (1, "refused", [why])
    stop = _land_step(folder)
    assert (stop["step"], stop["problems"]) == ("stop", [plain, why])
    code, out = _run(capsys, factory.landing._land_refused, tmp_path, folder, {}, why)
    assert out["refusals"] == [why] and _land_step(folder)["problems"] == [why], "no plain: as is"
    raws = (
        "git status couldn't be read",
        "uncommitted outside the change's folder: stray.txt, other.txt",
        why,
        "the landing's record couldn't be added to the commit",
        "something new",
    )
    for raw in raws:
        line = factory.landing._amend_plain(raw, "012")
        assert line and line != raw and "/sdlc" in line and "012" in line, (raw, line)
        assert "HEAD" not in line and "amend" not in line, line
    assert "stray.txt, other.txt" in factory.landing._amend_plain(raws[1], "012"), (
        "the paths, named"
    )
    code, out = _run(
        capsys, factory.landing._close_stopped, tmp_path, folder, "raw close words", "plain"
    )
    assert code == 1 and out["refusals"] == ["raw close words"]
    assert _land_step(folder)["problems"] == ["plain", "raw close words"]
    (folder / factory.LAND_MOVES).write_text("abc\n", encoding="utf-8")
    cfg = {"land": {"moves": 1}}
    bound = factory._record_move(tmp_path, folder, cfg)
    assert bound and "/sdlc:close 012" in bound and "ship it by hand" not in bound, bound


@needs_uv
def test_a_landing_records_each_step_it_takes(tmp_path, capsys, monkeypatch) -> None:
    """133: each landing command writes the step it runs to `runs/land-step.md` as it starts, its
    round, the moves so far and its place in the train beside it, and `land`'s and `close`'s own
    go into the change's commit, so the stack and `close` find the tree clean."""
    root = _gated(tmp_path)
    tree = _ready(root, "tracked", "tracked's one")
    folder = _folder(tree)
    _move(root, 1)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
    shipped = _committed_step(tree, folder)
    assert shipped["step"] == "ship" and shipped["since"], "the ship step, in the commit"
    assert _git(tree, "status", "--porcelain") == "", "the record left nothing uncommitted"
    out = _stack(root, tree, capsys)
    assert out["state"] == "stacked", out
    stack = _land_step(folder)
    assert (stack["step"], stack["train"]) == ("stack", {"k": 1, "n": 1}), stack
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert out["verdict"] == "PASS", out
    gate = _land_step(folder)
    assert (gate["step"], gate["round"], gate["moves"], gate["limit"]) == ("gate", 1, 0, 3)
    _replies(monkeypatch, _verdict("behaviour"), {"cost_usd": 0.1, "duration_ms": 60000})
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
    assert code == 0, out
    assert _land_step(folder)["step"] == "review"
    # 174 R1: a landing task's row names its landing round, not a build round.
    row = json.loads((folder / "runs" / "costs.jsonl").read_text().splitlines()[-1])
    assert (row["task"], row["purpose"], row["land"]) == ("land-review", "land", 1), row
    assert "round" not in row
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
    assert out["next"] == "pass" and _land_step(folder)["step"] == "review", "pass writes nothing"

    _move(root, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out["state"]) == (0, "moved"), out
    moved = _committed_step(tree, folder)
    assert (moved["step"], moved["moves"]) == ("stack", 1), "back to its stack, the move counted"
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["round"]) == (0, "stacked", 2), out
    again = _committed_step(tree, folder)
    assert (again["step"], again["round"], again["moves"]) == ("stack", 1, 1), again
    status = _git(tree, "status", "--porcelain").splitlines()
    assert sorted(line.split() for line in status) == [
        ["M", f".sdlc/work/{tree.name}/runs/land-step.md"],
        ["M", f".sdlc/work/{tree.name}/runs/land-times.jsonl"],
    ], "the stack's own step and the time of the one before it, for the close to amend in"
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    _pass_behaviour(folder, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    rel = f".sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}"
    landed = factory.run_records.read_land_step(_git(root, "show", f"main~1:{rel}"))
    assert (landed["step"], landed["round"]) == ("close", 2), landed


@needs_uv
def test_a_resolving_landing_records_the_builder_in_the_rebased_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """133: the builder's resolve is recorded mid-rebase and goes into the rebased commit with its
    costs line, so `--continue` finds nothing unstaged; the gate records itself next."""
    root, tree = _resolving(tmp_path, capsys, ("A nit no change names", "A nit nobody names"))
    folder = _folder(tree)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    _replies(monkeypatch, "Resolved.\n\n## Evidence\n\n$ true\nexit: 0\n")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "resolve", None, None)
    assert code == 0, out
    assert _land_step(folder)["step"] == "resolve"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _committed_step(tree, folder)["step"] == "resolve", "staged with the resolution"


@needs_uv
def test_a_stopped_landing_records_why(tmp_path, capsys) -> None:
    """133: `land-verdicts --record` writes a stop with its problems and the step it stopped
    after; without `--record` it writes nothing. A refused close records its refusal."""
    root = _gated(tmp_path)
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "test ! -f broken.txt"\n', encoding="utf-8"
    )
    _git(root, "commit", "-q", "-am", "a gate that can fail")
    tree = _ready(root, "stops", "stops' one")
    folder = _folder(tree)
    _move(root, 1)
    assert _stack(root, tree, capsys)["state"] == "stacked"
    (tree / "broken.txt").write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert out["verdict"] == "FAIL", out
    before = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (
        out["next"] == "stop"
        and (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8") == before
    ), "a reading alone writes nothing"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
    stop = _land_step(folder)
    assert (stop["step"], stop["after"], stop["round"]) == ("stop", "gate", 1), stop
    assert stop["problems"] == out["problems"] and "ship it by hand" in stop["problems"][0]


@pytest.mark.portable
def test_the_landing_step_record_reads_back_what_it_writes() -> None:
    out = {"step": "review", "round": 2, "moves": 1, "limit": 3}
    text = factory.land_step_text(out, "2026-11-18T10:00:00Z")
    assert factory.run_records.read_land_step(text) == {
        "step": "review", "round": 2, "moves": 1, "limit": 3,
        "since": "2026-11-18T10:00:00Z", "after": None, "problems": [], "train": None,
        "waits": None, "left_out": [],
    }  # fmt: skip
    stop = {"step": "stop", "round": None, "moves": 0, "limit": 3}
    text = factory.land_step_text(stop, "2026-11-18T10:00:00Z", "ship", ["it broke\nbadly"])
    read = factory.run_records.read_land_step(text)
    assert (read["round"], read["after"], read["problems"]) == (None, "ship", ["it broke badly"])
    assert factory.run_records.read_land_step("STEP: review\n") is not None
    assert factory.run_records.read_land_step("landing, probably\n") is None


@needs_uv
def test_a_landing_stopped_by_a_tool_records_plain_words(tmp_path, capsys) -> None:
    """133 round 1: the record a person reads on the board says what failed and how to see why;
    the tool's own words stay in the landing's output, and (141) under the plain line in the
    record."""
    root = _repo(tmp_path)
    tree = _ready(root, "hooked", "hooked's one")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    stop = _land_step(_folder(tree))
    assert (stop["step"], stop["after"]) == ("stop", "ship"), stop
    assert stop["problems"][0] == (
        "its commit failed: the landing's output gives git's words; rerun it once fixed"
    )
    assert len(stop["problems"]) == 2 and "hook says no" in stop["problems"][1], stop


# ---------------------------------------------------------------- the register never rides (134)


def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """A change landed by the person over a committed register: a carried seed, a filed bug, a
    nit its review raised and a nit its intent takes in, all held in its `entries.md`."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n" + BUG
    )
    _nit(folder, "code", TERSE)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8") + "\nNits taken in: 2026-11-17-11.\n")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    return root, tree


@needs_uv
def test_a_landing_leaves_the_register_as_the_base_has_it(tmp_path, capsys) -> None:
    """134 R1: the landing's commit names no register path."""
    root, tree = _landed_holding(tmp_path, capsys)
    assert ".sdlc/work/inbox.md" not in _git(tree, "show", "--name-only", "--format=").splitlines()
    assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n")
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_a_landing_holds_its_carried_seeds_bugs_and_nits(tmp_path, capsys) -> None:
    """134 R2: every entry the yes filed is in the change's `entries.md`, whole, and committed;
    none in the branch's register."""
    root, tree = _landed_holding(tmp_path, capsys)
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
    tags = [e["status"] for e in sdlc.parse_entries(held)]
    assert sorted(tags) == ["bug", "idea", "nit"], held
    register = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
    for e in sdlc.parse_entries(held):
        assert e["id"] not in register and e["title"] not in register


@needs_uv
def test_the_entries_factory_holds_are_the_ones_close_files(tmp_path, capsys) -> None:
    """134 R13: `sdlc.py` reads what `_dispose()` and `retire_nits()` wrote, with its own parsing,
    which the factory's copies match; and close files every entry and retires the nit."""
    assert factory.landing.ENTRIES == sdlc.ENTRIES
    assert factory.landing.RETIRE_RE.pattern == sdlc.RETIRE_LINE_RE.pattern
    assert factory.landing.STATE_FILES == sdlc.STATE_FILES, "246: what `new` writes is the change's"
    root, tree = _landed_holding(tmp_path, capsys)
    folder = _folder(tree)
    held = sdlc.held_entries((folder / factory.landing.ENTRIES).read_text(encoding="utf-8"))
    assert held["problems"] == [], held
    assert (
        [i for i, _ in held["retire"]] == factory.landing.retired_ids(folder) == ["2026-11-17-11"]
    )
    ids = held["ids"]
    assert len(ids) == 3
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    assert out["register"]["file"] == ids and "2026-11-17-11" in out["register"]["retire"], out
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert [e["id"] for e in sdlc.parse_entries(register)][-3:] == ids
    assert "2026-11-17-11" not in register
    said = " ".join(sdlc.nit_entries(root)[1] + sdlc.bug_entries(root)[1])
    assert not any(i in said for i in ids), "each filed entry reads clean"


@needs_uv
def test_two_factory_landings_never_conflict_on_the_register(tmp_path, capsys) -> None:
    """134 R5, the factory's way: two changes from one base, each taking a seed and carrying one
    forward, landed one after the other (two trains) with an idea filed between. The second's
    stack meets no register conflict, and every entry is there once."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(OWN, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    trees = []
    for slug, seed in (("first", "2026-11-17-6"), ("second", "2026-11-17-7")):
        tree = _ready(root, slug, f"{slug}'s one")
        if slug == "second":
            (tree / "README.md").write_text("one\ntwo\nsecond's three\n", encoding="utf-8")
        folder = _folder(tree)
        intent = folder / "intent.md"
        intent.write_text(intent.read_text("utf-8").replace("idea:", f"idea: {seed}", 1))
        (folder / "notes.md").write_text(f"# Notes\n\n- [ ] Carry {slug}'s rest\n")
        trees.append(tree)
    for n, tree in enumerate(trees, 1):
        drive_train(factory, root, capsys, [tree], "person", strict=True)
        if n == 1:
            register = root / ".sdlc" / "work" / "inbox.md"
            register.write_text(
                register.read_text("utf-8") + "\n## [2026-11-18-9] [idea] Filed between\n\nx\n"
            )
            assert sdlc.cmd_inbox_commit(root) == 0
            capsys.readouterr()
    entries = sdlc.inbox_entries(root)
    titles = [e["title"] for e in entries]
    for title in ("Carry first's rest", "Carry second's rest", "Filed between"):
        assert titles.count(title) == 1, titles
    assert "The change's own seed" not in titles and "A bug the change fixes" not in titles
    assert len({e["id"] for e in entries}) == len(entries), "no id twice"


# ---------------------------------------------------------------- escalations that clear (145)


@needs_uv
def test_land_check_shows_how_each_reason_was_cleared(tmp_path, capsys) -> None:
    """145 R13, R10: a cleared escalation still signals `the approver escalated`, so the gate
    never passes itself, and the question shows each reason with how it cleared; nothing the
    landing reads rewrites `decision.md`."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "esc", "esc's one")
    folder = _folder(tree)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nThree things.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: gate: the gate was red on round 1\n"
        "- ESCALATED: look: the page reads oddly\n",
        encoding="utf-8",
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (builder round 1, blocking): Keep drafts? → decided: 30 days\n",
        encoding="utf-8",
    )
    shown = (folder / "decision.md").read_bytes()
    _run(capsys, factory.cmd_decisions, tree, tree.name[:3])
    _run(capsys, factory.cmd_ask, tree, tree.name[:3], None)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["escalations"] == ["D1: decided: 30 days", "D2: not cleared", "gate: not cleared"]
    ledger = folder / "decisions.md"
    text = ledger.read_text(encoding="utf-8").replace("- [ ] D2", "- [x] D2")
    ledger.write_text(text.replace("oddly\n", "oddly → decided: seen\n"), encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "built")
    assert sdlc.cmd_gate(tree, tree.name[:3]) == 0
    capsys.readouterr()
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["escalations"] == [
        "D1: decided: 30 days",
        "D2: seen",
        "gate: green on the build as it stands (attempt 1)",
    ]
    assert batch["clear"] is False and "the approver escalated" in entry["signals"]
    assert "  Escalated:\n  - D1: decided: 30 days\n  - D2: seen\n" in batch["shown"]
    assert (folder / "decision.md").read_bytes() == shown


def test_each_landing_step_change_writes_a_times_row(tmp_path, monkeypatch) -> None:
    """145 R19: a step that replaces another adds the one it replaces to `runs/land-times.jsonl`,
    its round and its seconds since its `SINCE:`; the same step and round again adds nothing."""
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-timed"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    clock = iter(["2026-11-18T10:00:00Z", "2026-11-18T10:00:30Z", "2026-11-18T10:00:30Z",
                  "2026-11-18T10:02:00Z"])  # fmt: skip
    monkeypatch.setattr(factory, "_utc_now", lambda: next(clock))
    factory._record_land(root, folder, "checks")
    factory._record_land(root, folder, "ship")
    factory._record_land(root, folder, "ship")
    factory._record_land(root, folder, "gate")
    raw = (folder / factory.run_records.LAND_TIMES).read_bytes()
    assert b"\r" not in raw
    rows = factory.run_records.read_land_times(raw.decode("utf-8"))
    assert rows == [
        {"step": "checks", "round": None, "seconds": 30.0},
        {"step": "ship", "round": None, "seconds": 90.0},
    ], rows
    # 162 R9: each row says when its step began, for close's lead time; the readers above pass
    # over the key, so the board's figures don't move.
    raw_rows = [json.loads(line) for line in raw.decode("utf-8").splitlines()]
    assert [r["since"] for r in raw_rows] == ["2026-11-18T10:00:00Z", "2026-11-18T10:00:30Z"]


def test_a_stop_record_holds_no_path_of_this_machine(tmp_path) -> None:
    """256: a stop's problems pass through `_placeholders()` before `runs/land-step.md` is
    written, so a refusal naming the checkout or the home directory leaves the marks, and the
    repo's scan (`tests/test_nothing_local.py`'s `forbidden()`) finds nothing in the record."""
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-stopped"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    home = Path.home().as_posix()
    problems = [
        f"ran the change's own code: {root.as_posix()}/scripts/sdlc.py",
        f"see {home}/notes/why.md",
    ]
    factory._record_land(root, folder, "stop", problems)
    text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    assert root.as_posix() not in text and f"{home}/" not in text, text
    assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
    assert "- PROBLEM: see <home>/notes/why.md" in text, text
    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    assert scan.forbidden(root) == []
    assert factory.run_records.read_land_step(text)["problems"] == [
        "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
        "see <home>/notes/why.md",
    ]


@needs_uv
def test_nothing_rewrites_decision_md(tmp_path, capsys) -> None:
    """145 R10: on an escalated change, `decisions`, `ask`, `sdlc.py gate`, `land-check` and the
    board's state each leave `decision.md` byte for byte as the approver wrote it."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "kept", "kept's one")
    folder = _folder(tree)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nTwo things.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: gate: the gate was red on round 1\n"
        "- ESCALATED: look: the page reads oddly\n",
        encoding="utf-8",
    )
    shown = (folder / "decision.md").read_bytes()
    ident = tree.name[:3]
    steps = [
        ("decisions", lambda: factory.cmd_decisions(tree, ident)),
        ("ask", lambda: factory.cmd_ask(tree, ident, None)),
        ("sdlc.py gate", lambda: sdlc.cmd_gate(tree, ident)),
        ("land-check", lambda: factory.landing.cmd_land_check(root, [])),
        ("the board's state", lambda: sdlc._load_board().state(root)),
    ]
    for name, step in steps:
        step()
        capsys.readouterr()
        assert (folder / "decision.md").read_bytes() == shown, name
    card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[tree.name]
    assert card["decision"] == "ESCALATE" and "decide D1" in card["needs"], card


def _ci(state: str) -> dict:
    red = state == "red"
    return {"state": state, "branch": "main", "sha": "abcdef1234567890", "runs": [],
            "failed": ["check"] if red else [], "url": "https://ci/1" if red else None,
            "why": None if red else "no CI"}  # fmt: skip


def test_a_red_base_is_a_signal(tmp_path, capsys, monkeypatch) -> None:
    """R9: CI red on the base's tip is a signal on the change, so the batch isn't `clear` and the
    gate is the person's."""
    root = _repo(tmp_path)
    tree = _ready(root, "plain", "plain's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    pre, _ = factory.landing._preflight(folder, tree)
    signals, _ = factory.landing.land_signals(folder, tree, "READY", cfg, pre | {"ci": _ci("red")})
    assert "CI on main is red at abcdef1: https://ci/1" in signals, signals
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is True, "the same batch, its base not red"
    real = factory.landing._preflight
    monkeypatch.setattr(
        factory.landing, "_preflight", lambda f, w: ((real(f, w)[0] or {}) | {"ci": _ci("red")}, "")
    )
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch


def test_an_unknown_base_is_no_signal(tmp_path) -> None:
    root = _repo(tmp_path)
    tree = _ready(root, "plain", "plain's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    pre, _ = factory.landing._preflight(folder, tree)
    for state in ("unknown", "pending", "green"):
        signals, _ = factory.landing.land_signals(
            folder, tree, "READY", cfg, pre | {"ci": _ci(state)}
        )
        assert not any("CI on" in s for s in signals), (state, signals)


@needs_uv
def test_a_close_reports_the_holds_it_released(tmp_path, capsys) -> None:
    """303 R8: `land --close` gives `released`, each open change whose hold names the closed one
    and waits on nothing else: an approving hold with `starts` and `why`, a plain one with
    `approves` null; one still waiting on another open change is left out; an approving hold
    whose other wait was dropped is reported, not starting, with why."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", "aa's one")
    held = {}
    for slug in ("held", "plain", "both", "gone", "dropwait"):
        code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
        assert code == 0, said
        held[slug] = next(p for p in (root / ".claude" / "worktrees").iterdir()
                          if p.name.endswith(slug))  # fmt: skip
    run = factory.run_digest(factory._run_fields(held["held"], 1), None, [])
    for slug, ident, on, kw in (("held", "002", "001", ("build", run)), ("plain", "003", "001", ()),
                                ("both", "004", "001,003", ("build", run)),
                                ("dropwait", "006", "001,005", ("build", run))):  # fmt: skip
        code, out = _run(capsys, factory.holding.cmd_hold, held[slug], ident, on, *kw)
        assert code == 0, out
    gone = held["gone"] / ".sdlc" / "work" / held["gone"].name / "intent.md"
    gone.write_text(gone.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                    encoding="utf-8", newline="\n")  # fmt: skip
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    # 434 R11: each item names the person's open instructions about it, none here.
    assert out["released"] == [
        {"change": "002-held", "approves": "build", "starts": True, "why": [], "instructions": []},
        {"change": "003-plain", "approves": None, "instructions": []},
        {
            "change": "006-dropwait",
            "approves": "build",
            "starts": False,
            "why": ["005 was dropped, not landed"],
            "instructions": [],
        },
    ], out["released"]


# ---------------------------------------------------------------- 313: a host's own skills' cases


def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:
    """`sdlc.py` as it is, but for `preflight`'s cases part, given per change by its slug: a host's
    `[cases]` whose `scope` printed a cap, or failed to read."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None:
            data["cases"] = next(p for slug, p in parts.items() if args[1].endswith(slug))
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


@needs_uv
def test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due(
    tmp_path, capsys, monkeypatch
) -> None:
    """313 R16: a host's change shows the cap its `scope` printed, never the plugin's $5; one
    whose `scope` failed to read is due its cases step, a signal, and never lands by `auto`."""
    root = _repo(tmp_path)
    capped = _ready(root, "capped", "capped's one")
    unread = _ready(root, "unread", "unread's one")
    _with_parts(monkeypatch, {
        "capped": {"available": True, "source": "host", "skills": ["drafts"],
                   "scope": ["reopen-drafts"], "cases": {}, "cap_usd": 2},
        "unread": {"available": True, "source": "host", "scope": [], "unread": "exit 1"},
    })  # fmt: skip
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert by[capped.name]["cases"]["cap_usd"] == 2
    assert "Skills' cases (at most $2, to run after your yes): reopen-drafts" in batch["shown"]
    assert by[unread.name]["cases"]["unread"] == "exit 1"
    assert "skills' cases' scope unread: exit 1" in by[unread.name]["signals"]
    # 313 F6: an unread scope's cap is unknown, shown so, and left out of the question's total.
    assert by[unread.name]["cases"]["cap_usd"] is None
    assert "Skills' cases (cap unknown: scope unread, to run after your yes): " in batch["shown"]
    assert "(at most $2, not counting an unread scope's unknown cap)" in batch["details"]
    assert factory.landing._land_readiness(unread, _folder(unread), "person")["before"] == ["cases"]
    code, out = _run(capsys, factory.landing.cmd_land, unread, "002", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0], out


def test_the_questions_ceiling_sums_each_changes_cap() -> None:
    """313 R16: two changes capped at $2 and $3 are at most $5 between them, still to run (632
    R8) or noted."""
    for noted, said in ((False, "run after your yes"), (True, "run as shown")):
        asked = factory.landing.land_question(
            [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": noted}),
             _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": noted})], "main",
        )  # fmt: skip
        assert f"its skills' cases {said} (at most $5)" in asked, asked


def test_the_question_says_cases_not_yet_run_run_after_the_yes() -> None:
    """632 R8: a change whose cases are due and not `noted` puts one clause in the full terms
    (`CASES_AFTER_SAID`), saying they run after the yes, at most the cap of the cases still to
    run, and that a change whose cases don't pass is left out, the rest landing; the short form's
    `⚠` line says the same; its `Skills' cases` line says `to run after your yes`. Noted cases are
    shown as before, and their caps leave both totals."""
    torun = _entry("001-a", cases={"scope": ["a"], "cap_usd": 3, "noted": False}, signals=[])
    failed = {"scope": ["b"], "cap_usd": 2, "noted": True, "failed": [{"case": "b", "graders": []}]}
    noted = _entry("002-b", signals=[], cases=failed)
    asked = factory.landing.land_question([torun, noted], "main")
    clause = factory.landing.CASES_AFTER_SAID.format(ceiling="3", unknown="")
    assert f", {clause}, " in asked, asked
    for words in ("after your yes", "at most $3", "fail, hit the environment, are inconclusive or "
                  "are skipped", "left out of the train", "the rest landed"):  # fmt: skip
        assert words in clause, words
    assert "its skills' cases run as shown" not in asked, "one clause for the cases"
    assert "its failed or skipped skills' cases approved as shown" in asked, "the noted keep theirs"
    _, eye = factory.landing.land_short([torun, noted], "main")
    paid = [line for line in eye if line.startswith("A paid run")]
    assert paid == [factory.landing.CASES_AFTER_SHORT.format(ceiling="3", unknown="")], eye
    assert "after your yes" in paid[0] and "left out of the train" in paid[0], paid
    shown = factory.landing.land_shown([torun, noted])
    assert "  Skills' cases (at most $3, to run after your yes): a\n" in shown, shown
    assert "  Skills' cases (at most $2): b\n" in shown, shown
    unread = _entry("003-c", cases={"scope": [], "cap_usd": None, "unread": "exit 1"})
    assert "  Skills' cases (cap unknown: scope unread, to run after your yes): " in (
        factory.landing.land_shown([unread])
    )
    assert "(at most $0, not counting an unread scope's unknown cap)" in (
        factory.landing.land_question([unread], "main")
    )


def test_the_question_is_todays_when_every_changes_cases_are_noted() -> None:
    """632 R8: with every change's cases `noted`, the question, its short form and the blocks are
    word for word what they were: run as shown, at most every change's cap."""
    noted = [
        _entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": True}, signals=[]),
        _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": True}, signals=[]),
    ]
    asked = factory.landing.land_question(noted, "main")
    assert "give, its skills' cases run as shown (at most $5), committed" in asked, asked
    assert "after your yes" not in asked
    _, eye = factory.landing.land_short(noted, "main")
    assert eye == ["A paid run: the skills' cases run, at most $5."], eye
    assert "to run after your yes" not in factory.landing.land_shown(noted)


@needs_uv
def test_a_change_with_cases_still_to_run_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
    """632 R9: a change whose cases are due and not `noted` has the `cases` signal, so the batch
    isn't clear and neither `--by auto` nor autopilot lands it."""
    root = _repo(tmp_path)
    _ready(root, "cased", "cased's one")
    _with_cases(monkeypatch, ["ship-basic"])
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["cases"]["noted"] is False and "cases" in entry["signal_kinds"], entry
    assert batch["clear"] is False
    assert "to run after your yes" in batch["shown"], batch["shown"]


def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:
    """313 R17: a host run's `scope.json` holds no verdicts: its failed cases are the note's,
    with no graders, never an exception."""
    run = tmp_path / ".sdlc" / "reports" / "cases-2026-12-08-1"
    run.mkdir(parents=True)
    record = {"scope": "change", "source": "host", "cases": ["reopen-drafts"], "cap_usd": 2}
    (run / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    note = {"failed": ["reopen-drafts"], "run": ".sdlc/reports/cases-2026-12-08-1"}
    assert factory.landing._case_failures(tmp_path, note) == [
        {"case": "reopen-drafts", "graders": []}
    ]


def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
    """313: a host's run that exited 1 with no case failed is `inconclusive` in its `scope.json`;
    the note alone (`ran, 1 of 2`) reads as a pass, so the landing reads the record: the change's
    cases show it with the run, its signals name it, and the question approves it as shown."""
    root = tmp_path / "host"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    rel = ".sdlc/reports/cases-2026-12-08-1"
    (root / rel).mkdir(parents=True)
    record = {"scope": "change", "source": "host", "cases": ["a", "b"], "inconclusive": True}
    (root / rel / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    folder = root / ".sdlc" / "work" / "001-a"
    folder.mkdir(parents=True)
    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    part = factory.landing._cases_part(root, folder, {"scope": ["a", "b"], "cap_usd": 2})
    assert part["inconclusive"] is True and part["failed"] == []
    assert f"skills' cases inconclusive: no case failed, run in {rel}" in (
        factory.landing._cases_signals(part)
    )
    shown = factory.landing.land_shown([_entry("001-a", cases=part)])
    assert f"  - inconclusive: no case failed, run in {rel}" in shown
    asked = factory.landing.land_question([_entry("001-a", cases=part)], "main")
    assert "its failed, inconclusive or skipped skills' cases approved as shown" in asked
    # 313 F3: a note's `run:` leading outside `.sdlc/reports/` reads no record.
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 2; run: ../elsewhere")
    outside = factory.landing._cases_part(root, folder, {"scope": ["a", "b"], "cap_usd": 2})
    assert outside["inconclusive"] is False
    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    (root / rel / "scope.json").write_text(json.dumps({"scope": "change"}), encoding="utf-8")
    plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
    assert plain["inconclusive"] is False
    assert "approved as shown" not in factory.landing.land_question(
        [_entry("001-a", cases=plain)], "main"
    )


def test_an_unread_scope_is_shown_before_the_yes() -> None:
    """313: the person reads why a host's scope didn't read under the change's cases."""
    cases = {"scope": [], "cap_usd": 5, "unread": "exit 1", "failed": [], "environment": [],
             "skipped": None, "run": None}  # fmt: skip
    shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
    assert "Skills' cases (at most $5, to run after your yes)" in shown
    assert "  - scope unread: exit 1" in shown


# ---------------------------------------------------------------- a kept change at landing (311)


def _land_round(
    folder: Path, k: int, asks: tuple[str, ...] = (), kept=(), dropped=(), ask: str | None = None
) -> Path:
    """Landing round `land-<k>` as its reviewers and arbiter leave it: the behaviour check asking
    for `asks` (passing without any), the code reviewer passing, the arbiter keeping `kept` and
    dropping `dropped` (each `<role>: <change>`; no `verified.md` without either), and with `ask`,
    the person's fix for the round in `build/land-<k>.ask.md`."""
    path = folder / "reviews" / f"land-{k}"
    path.mkdir(parents=True, exist_ok=True)
    says = "CHANGES" if asks else "PASS"
    (path / "behaviour.md").write_text(
        _verdict("behaviour", says, asks), encoding="utf-8", newline="\n"
    )
    (path / "code.md").write_text(_verdict("code"), encoding="utf-8", newline="\n")
    if kept or dropped:
        lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c} — not so" for c in dropped]
        (path / factory.run_records.VERIFIED).write_text(
            "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
        )
    if ask is not None:
        factory.land_ask_path(folder, k).parent.mkdir(parents=True, exist_ok=True)
        factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8", newline="\n")
    return path


KEPT_ONE, KEPT_TWO = "README.md:1: say more", "README.md:2: and why"


@pytest.mark.portable
def test_kept_at_landing_reads_the_newest_answered_round(tmp_path) -> None:
    """311 R1, 456 R9: the newest landing round with a reply, its kept changes as `<role>:
    <change>`, for a patch round to build."""
    L, folder = factory.landing, tmp_path / "001-kept"
    folder.mkdir()
    assert L.kept_at_landing(folder) is None, "no landing round"
    _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",),
                dropped=(f"behaviour: {KEPT_TWO}",))  # fmt: skip
    got = L.kept_at_landing(folder)
    assert got == {"round": 1, "lines": [f"behaviour: {KEPT_ONE}"]}, got
    _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                       f"behaviour: {KEPT_TWO}"))  # fmt: skip
    got = L.kept_at_landing(folder)
    assert got["lines"] == [f"behaviour: {KEPT_ONE}", f"behaviour: {KEPT_TWO}"], got
    (folder / "reviews" / "land-2").mkdir()
    assert L.kept_at_landing(folder)["round"] == 1, "an empty round a stack opened is skipped"
    _land_round(folder, 2)
    assert L.kept_at_landing(folder) is None, "a later round that passed"
    drops = tmp_path / "002-drops"
    _land_round(drops, 1, (KEPT_ONE,), dropped=(f"behaviour: {KEPT_ONE}",))
    assert L.kept_at_landing(drops) is None, "a round that only drops"
    unread = tmp_path / "003-unread"
    _land_round(unread, 1, (KEPT_ONE,), kept=("behaviour: nothing it asked",))
    assert L.kept_at_landing(unread) is None, "an arbitration the script can't read"


def _verdict_alone(monkeypatch) -> None:
    """`land_verdict()` read on a bare folder: every reviewer at depth is behaviour and code, no
    gate, no agent's edit, and every reply's evidence holds."""
    run = {"reviewers": ["behaviour", "code"]}
    monkeypatch.setattr(factory, "_rounds_at_depth", lambda root, folder, cfg: ([], [], run))
    monkeypatch.setattr(factory, "edit_problems", lambda root, folder: [])
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a: [])
    monkeypatch.setattr(factory.landing, "_land_gate_state", lambda *a, **k: None)


@pytest.mark.portable
def test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review(
    tmp_path, monkeypatch
) -> None:
    """456 R19: a kept landing round names the patch round, `/sdlc-factory:build <NNN>`, then the
    landing, every time, never `yes, with a change` or a ship by hand; a landing round's full set
    of reviewers is wanted only with `runs/land-resolved`, never for an old fix's ask file."""
    _verdict_alone(monkeypatch)
    L, folder = factory.landing, tmp_path / "007-kept"
    _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                       f"behaviour: {KEPT_TWO}"))  # fmt: skip
    said = (
        "the landing review kept {} change(s): build them with /sdlc-factory:build 007, then "
        "land it"
    )
    out = L.land_verdict(tmp_path, folder, {}, 1)
    assert out["next"] == "stop" and out["problems"] == [said.format(2)], out
    _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
    out = L.land_verdict(tmp_path, folder, {}, 2)
    assert out["next"] == "stop" and out["problems"] == [said.format(1)], out
    fresh = tmp_path / "008-fresh"
    (fresh / "reviews" / "land-1").mkdir(parents=True)
    factory.land_ask_path(fresh, 1).parent.mkdir(parents=True)
    factory.land_ask_path(fresh, 1).write_text("say more\n", encoding="utf-8")
    assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour"], "an old ask: none"
    (fresh / "runs").mkdir()
    (fresh / "runs" / "land-resolved").write_text("land-1\n", encoding="utf-8")
    assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour", "code"]


def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
    """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
    signal: its preflight empty, its parts none, its conflicts none, its impact minor."""
    L, root = factory.landing, tmp_path / "host"
    folder = root / ".sdlc" / "work" / "001-kept"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 001\nstage: test\n---\n\n# 001 — Kept\n\n## Problem\n\nIt.\n\n## Outcome\n\n"
        "- Done.\n",
        encoding="utf-8",
    )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nIt does.\n\n- IMPACT: minor — a test\n", encoding="utf-8"
    )
    ready = [{"change": folder.name, "worktree": str(root), "decision": "READY", "overlaps": []}]
    monkeypatch.setattr(factory.parking, "ready", lambda root: ready)
    monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))
    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
    parts = {"checks": [], "person": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
             "nits": []}  # fmt: skip
    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    return root, folder


# The words of the person's fix a change carries from an earlier landing (400 R3).
CARRIED_WORDS = "add the fixed file"


def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
    """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
    as `vouch` says, its ticked `(person, fix)` line in `decisions.md`, or unticked."""
    L = factory.train
    path = folder / L.LAND_FIX_CARRIED
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("R1\n", encoding="utf-8", newline="\n")
    box = "x" if ticked else " "
    (folder / "decisions.md").write_text(
        f"# Decisions\n\n- [{box}] R1 (person, fix): {CARRIED_WORDS}\n", encoding="utf-8"
    )
    real = factory.vouched
    monkeypatch.setattr(
        factory, "vouched", lambda root, f, p: vouch if p == path else real(root, f, p)
    )


@pytest.mark.parametrize("vouch, ticked", [(False, True), (True, False)],
                         ids=["unvouched", "unticked"])  # fmt: skip
def test_a_carried_fix_it_cant_vouch_for_is_none(tmp_path, capsys, monkeypatch, vouch, ticked):
    """400 R3, 456 R7: a carried file the ledger doesn't vouch for, or one naming no ticked
    `(person, fix)` line, is no carry: no `unbuilt` signal, and the batch clear."""
    L = factory.landing
    root, folder = _checked_alone(tmp_path, monkeypatch)
    _carrying(folder, monkeypatch, vouch=vouch, ticked=ticked)
    if not ticked:
        # An unticked line is an open decision, a signal of its own: read the carry alone.
        assert L.carried_fix(root, folder) is None
        return
    code, out = _run(capsys, L.cmd_land_check, root, [])
    entry = out["batch"][0]
    assert "carried" not in entry and entry["signals"] == [], entry
    assert "Carried fix" not in out["shown"] and out["clear"] is True, out


def test_land_check_signals_or_excludes_a_kept_change(tmp_path, capsys, monkeypatch) -> None:
    """456 R7: a change whose landing review kept changes is an `unbuilt` signal, so the batch is
    never clear, until a patch round that names that round is done; never an exclusion."""
    L = factory.landing
    root, folder = _checked_alone(tmp_path, monkeypatch)
    code, out = _run(capsys, L.cmd_land_check, root, [])
    assert code == 0 and out["clear"] is True, "nothing else signals"
    _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
    code, out = _run(capsys, L.cmd_land_check, root, [])
    entry = out["batch"][0]
    said = "the landing review kept 1 change(s) in land-1: /sdlc-factory:build 001 builds them"
    assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry
    assert out["clear"] is False and not out["excluded"], out
    # A round that names it clears it only once it is done (519 R3): running or stopped, it stays.
    vouch = _patch_records(folder, monkeypatch)
    names = f"KEPT: land-1: behaviour: {KEPT_ONE}\n"
    vouch(1, ask=names)
    signals = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]["signals"]
    assert said in signals, ("running", signals)
    vouch(1, stop="STOP\nWHY: red\n")
    signals = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]["signals"]
    assert said in signals, ("stopped", signals)
    vouch(2, ask=names, done="DONE\nREVIEWED: no\n")
    code, out = _run(capsys, L.cmd_land_check, root, [])
    assert out["batch"][0]["signals"] == [] and out["clear"] is True, out


def _patch_records(folder: Path, monkeypatch):
    """A writer of patch round `k`'s records in change `folder`, `write(k, ask=…, stop=…, done=…)`,
    each one the ledger vouches for; an ask record's `BASE-TREE:` line is added to it."""
    written, real = set(), factory.vouched

    def write(k: int, **records: str) -> None:
        for kind, text in records.items():
            path = factory.patch_path(folder, k, kind)
            path.parent.mkdir(parents=True, exist_ok=True)
            text += f"BASE-TREE: {'b' * 40}\n" if kind == "ask" else ""
            path.write_text(text, encoding="utf-8", newline="\n")
            written.add(path)

    monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))
    return write


def test_a_running_patch_round_is_a_wait_at_the_landing(tmp_path, capsys, monkeypatch) -> None:
    """519 R1: while a change's newest patch round runs, `land-check` gives it an `unbuilt` signal
    that says to wait, ahead of its other `unbuilt` ones, so a batch with nothing else to signal is
    never clear; the change is in the batch, never excluded, and the question holds the words."""
    L = factory.landing
    root, folder = _checked_alone(tmp_path, monkeypatch)
    vouch = _patch_records(folder, monkeypatch)
    vouch(1, ask="DIRECTION: R1\n")
    code, out = _run(capsys, L.cmd_land_check, root, [])
    said = ("patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session "
            "ended")  # fmt: skip
    assert code == 0 and [c["change"] for c in out["batch"]] == ["001-kept"], out
    entry = out["batch"][0]
    assert (entry["signals"], entry["signal_kinds"]) == ([said], ["unbuilt"]), entry
    assert out["clear"] is False and not out["excluded"], out
    assert said in out["question"], out["question"]
    _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
        encoding="utf-8",
    )
    entry = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]
    assert entry["signals"][0] == said and len(entry["signals"]) == 3, entry
    assert entry["signal_kinds"] == ["unbuilt"] * 3, entry


@needs_uv
def test_auto_never_lands_a_change_being_patched(tmp_path, capsys) -> None:
    """519 R2: `land --by auto` on a change whose patch round runs, with no other signal, is
    refused with the round's, and nothing is committed or written."""
    root = _repo(tmp_path)
    tree = _ready(root, "patching", "patching's one")
    folder = _folder(tree)
    ask = factory.patch_path(folder, 1, "ask")
    text = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")

    def held() -> tuple:
        files = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
        return _git(tree, "rev-parse", "HEAD"), _git(tree, "status", "--porcelain"), files

    before = held()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["refusals"]) == (1, "refused", [
        "the gate is the person's: patch round 1 is running: wait for it, or "
        "/sdlc-factory:build 001 if its session ended"
    ]), out  # fmt: skip
    assert held() == before


def test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself(
    tmp_path, capsys, monkeypatch
) -> None:
    """456 R7: an answer the build doesn't follow is an `unbuilt` signal naming its id and the
    patch round, so the batch is never clear; a builder report of a later round saying `BUILT` for
    it clears it. A patch round that stopped is one too, until a later round is done."""
    L = factory.landing
    root, folder = _checked_alone(tmp_path, monkeypatch)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
        encoding="utf-8",
        newline="\n",
    )
    code, out = _run(capsys, L.cmd_land_check, root, [])
    entry = out["batch"][0]
    said = "answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them"
    assert code == 0 and entry["signals"] == [said], entry
    assert entry["signal_kinds"] == ["unbuilt"] and out["clear"] is False, out
    (folder / "build").mkdir(exist_ok=True)
    (folder / "build" / "round-2.md").write_text("- BUILT: D1: pages at 100\n", encoding="utf-8")
    code, out = _run(capsys, L.cmd_land_check, root, [])
    assert out["batch"][0]["signals"] == [] and out["clear"] is True, out

    written = set()
    for kind, text in (("ask", "BASE-TREE: " + "b" * 40 + "\n"), ("stop", "STOP\nWHY: red\n")):
        path = factory.patch_path(folder, 1, kind)
        path.write_text(text, encoding="utf-8", newline="\n")
        written.add(path)
    real = factory.vouched
    monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))
    code, out = _run(capsys, L.cmd_land_check, root, [])
    entry = out["batch"][0]
    said = "patch round 1 stopped: red: /sdlc-factory:build 001 again"
    assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry
    assert out["clear"] is False, out


def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
    """311 R6: every other landing stop still ships by hand, worded as before: a red gate as
    rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
    unread after its mend and reask, a second conflict, and land-check's exclusions. None names
    `yes, with a change`."""
    import inspect

    L = factory.landing
    _verdict_alone(monkeypatch)

    def stop(folder: Path) -> str:
        out = L.land_verdict(tmp_path, folder, {}, 1)
        assert out["next"] == "stop", out
        return "; ".join(out["problems"])

    said = {}
    red = tmp_path / "001-red"
    _land_round(red, 1)
    monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: {"current": "FAIL", "exit": 2})
    said["gate"] = stop(red)
    monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: None)
    checks = tmp_path / "002-checks"
    _land_round(checks, 1)
    (checks / "checks.md").write_text("# Checks\n", encoding="utf-8")
    monkeypatch.setattr(L, "_accept_state", lambda *a, **k: "FAIL")
    said["accept"] = stop(checks)
    forged = tmp_path / "003-forged"
    _land_round(forged, 1)
    factory.land_gate_path(forged, 1).parent.mkdir(parents=True)
    factory.land_gate_path(forged, 1).write_text("GATE: PASS\n", encoding="utf-8")
    monkeypatch.setattr(factory, "vouched", lambda *a: False)
    said["unvouched"] = stop(forged)
    unread = tmp_path / "004-unread"
    _land_round(unread, 1)
    (unread / "reviews" / "land-1" / "behaviour.md").write_text("I ran it.\n", encoding="utf-8")
    monkeypatch.setattr(factory, "verdict_unread", lambda path: True)
    monkeypatch.setattr(L, "land_mended", lambda folder, n: {"behaviour"})
    monkeypatch.setattr(L, "land_reasked", lambda folder, n: {"behaviour"})
    said["reask"] = stop(unread)
    # A second conflict aborts its rebase in `cmd_resolve()`, worded there alone.
    said["conflict"] = next(
        ln
        for ln in inspect.getsource(factory.train.cmd_resolve).splitlines()
        if '"a second conflict' in ln
    )
    root, folder = _checked_alone(tmp_path / "check", monkeypatch)
    monkeypatch.setattr(
        L, "_preflight", lambda f, t: ({"risk": {"irreversible": ["db/1.sql"]}}, "")
    )
    code, out = _run(capsys, L.cmd_land_check, root, [])
    said["excluded"] = "; ".join(out["excluded"][0]["excluded"])
    for why, text in said.items():
        assert "ship it by hand" in text, (why, text)
        assert "yes, with a change" not in text and "/sdlc-factory:land" not in text, (why, text)


@pytest.mark.portable
def test_the_factory_s_git_calls_get_git_env(monkeypatch, tmp_path) -> None:
    """333 R6, R7: with the plugin's own environment on `PATH`, `factory._git()`, with and without
    a memo, and `landing._git_run()`, text and binary, hand git `factory.git_env()`'s environment,
    the call's overrides over it; a `keep` read made twice under one memo still runs once."""
    env_dir = str(tmp_path / "plugin-env")
    own = str(Path(env_dir) / "bin")
    monkeypatch.setattr(factory.sys, "prefix", env_dir)
    monkeypatch.setattr(factory.sys, "base_prefix", str(tmp_path / "base"))
    monkeypatch.setenv("PATH", os.pathsep.join([own, str(Path("/usr/bin"))]))
    monkeypatch.setenv("VIRTUAL_ENV", env_dir)
    seen: list[tuple[list[str], object]] = []

    def run(argv, **kwargs):
        seen.append((argv, kwargs.get("env")))
        return subprocess.CompletedProcess(argv, 0, b"" if "encoding" not in kwargs else "x\n", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    plain = factory.git_env()
    assert own not in plain["PATH"].split(os.pathsep) and "VIRTUAL_ENV" not in plain
    factory._git(tmp_path, "status")
    with factory.git_memo():
        factory._git(tmp_path, "rev-parse", "HEAD")
        factory._git(tmp_path, "rev-parse", "HEAD")
    assert [argv[3:] for argv, _ in seen] == [["status"], ["rev-parse", "HEAD"]], "kept once"
    assert all(env == plain for _, env in seen), seen
    seen.clear()
    editor = {"GIT_EDITOR": "true"}
    factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
    factory.landing._git_run(tmp_path, ["cat-file", "blob", "abc"], binary=True)
    assert [env for _, env in seen] == [factory.git_env(editor), plain], seen
    assert seen[0][1]["GIT_EDITOR"] == "true"


# ---------------------------------------------------------------- the host's landing probe (365)


def _probe_main(root: Path, toml: str) -> None:
    """Commit `toml` as the base branch's `.sdlc/factory.toml`, from the main checkout."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "factory.toml")


def test_the_probe_is_the_base_branchs_alone(tmp_path) -> None:
    """365 R1: `[land] probe` is read from the base branch alone, unset by default; a change that
    sets or edits its own is never read."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["probe"] is None, "unset by default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "sh mine.sh"\n', "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change sets its own probe")
    assert factory.load_config(root)[0]["land"]["probe"] is None, "never the change's own"
    _git(root, "checkout", "-q", "main")
    _probe_main(root, '[land]\nprobe = "sh probe.sh {checkout}"\n')
    _git(root, "checkout", "-q", "change")
    _git(root, "merge", "-q", "-X", "ours", "main", "-m", "edit it")
    (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "true {checkout}"\n', "utf-8")
    _git(root, "commit", "-q", "-am", "a change edits the base branch's probe")
    assert factory.load_config(root)[0]["land"]["probe"] == "sh probe.sh {checkout}"


@pytest.mark.parametrize("bad", ["3", '""', '"   "', "true", '["sh"]'])
def test_a_probe_that_isnt_a_command_warns_and_runs_nothing(tmp_path, bad) -> None:
    """365 R1: a non-string or blank `probe` is a warning, and counts as unset."""
    root = _repo(tmp_path)
    _probe_main(root, f"[land]\nprobe = {bad}\n")
    cfg, warnings = factory.load_config(root)
    assert cfg["land"]["probe"] is None, bad
    assert any("land.probe" in w for w in warnings), (bad, warnings)


# What a probe script on the base branch says: its first argument must be the change's checkout.
PROBE_SH = (
    'test "$#" -eq 1 && test -d "$1" || { echo "SDLC-PROBE: refuse: bad args $#"; exit 0; }\n'
    'echo "SDLC-PROBE: refuse: base says no to $1"\n'
)


def _probed(tmp_path: Path, name: str = "change tree") -> tuple[Path, Path]:
    """A main checkout whose base branch holds `probe.sh`, and a worktree for branch `change`
    at a path holding a space, with one commit of its own."""
    root = _repo(tmp_path)
    (root / "probe.sh").write_text(PROBE_SH, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "probe")
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", "change", str(tree))
    (tree / "README.md").write_text("changed\n", encoding="utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "change")
    return root, tree


@pytest.mark.portable
@pytest.mark.parametrize(
    "stdout, want",
    [
        ("SDLC-PROBE: pass\n", None),
        ("noise\nSDLC-PROBE: pass\n\n\n", None),
        ("SDLC-PROBE: pass\r\n\r\n", None),
        ("SDLC-PROBE: refuse: table empty\n", ("refused", '"table empty"')),
        ("x\r\nSDLC-PROBE: refuse: table empty  \r\n", ("refused", '"table empty"')),
        ("SDLC-PROBE: refuse: " + "y" * 300 + "\n", ("refused", '"' + "y" * 200 + '"')),
    ],
)
def test_the_probe_answer_is_read_from_its_last_line(stdout, want) -> None:
    """365 R5: an exit 0 is read from its last non-empty stdout line: `pass` is no signal, a
    refusal is the host's reason, quoted and cut to 200 characters."""
    assert factory.landing.probe_answer(0, stdout, "") == want


@pytest.mark.portable
@pytest.mark.parametrize(
    "code, stdout, stderr, said",
    [
        (3, "SDLC-PROBE: pass\n", "", 'exit 3, the probe said: "SDLC-PROBE: pass"'),
        (1, "out\n", "boom\n", 'exit 1, the probe said: "boom"'),
        (2, "", "", "exit 2"),
        (0, "", "", "printed nothing"),
        (0, "all good\n", "", '"all good"'),
        (0, "SDLC-PROBE: refuse:\n", "", '"SDLC-PROBE: refuse:"'),
        (0, "SDLC-PROBE: refuse:   \n", "", "SDLC-PROBE: refuse:"),
        (0, "SDLC-PROBE: maybe\n", "", '"SDLC-PROBE: maybe"'),
    ],
)
def test_a_probe_answer_that_doesnt_read_is_unread(code, stdout, stderr, said) -> None:
    """365 R6: a non-zero exit, no line, or a last line that is neither answer (a refusal with an
    empty reason among them) is `unread`, with why, never a pass."""
    got = factory.landing.probe_answer(code, stdout, stderr)
    assert got is not None and got[0] == "unread" and said in got[1], got


def test_the_probe_runs_the_base_branchs_script(tmp_path) -> None:
    """365 R3, R4: the probe runs from the base branch's tree, so a change that edits the script
    it names still gets the base branch's answer, and a worktree path holding a space reaches it
    as one argument."""
    root, tree = _probed(tmp_path)
    (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\n', encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "the change passes itself")
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
    assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


def test_the_probe_gets_the_merge_base(tmp_path) -> None:
    """365 R4: `{base}` is the merge base of the change's branch and the base branch."""
    root, tree = _probed(tmp_path)
    fork = _git(tree, "merge-base", "main", "HEAD")
    got = factory.landing.run_probe(tree, 'echo "SDLC-PROBE: refuse: at {base}" # {checkout}')
    assert got == ("refused", json.dumps(f"at {fork}")), got


def test_the_probe_runs_the_base_branchs_tip_given_the_fork(tmp_path) -> None:
    """365 R3, R4: the base branch moved after the change forked: the probe runs the tip's
    script, while `{base}` is still the fork, never the tip."""
    root, tree = _probed(tmp_path)
    fork = _git(tree, "merge-base", "main", "HEAD")
    (root / "probe.sh").write_text(
        'echo "SDLC-PROBE: refuse: tip, given $2"\n', encoding="utf-8", newline="\n"
    )
    _git(root, "commit", "-q", "-am", "the base branch's probe moves on")
    tip = _git(root, "rev-parse", "main")
    assert tip != fork
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout} {base}")
    assert got == ("refused", json.dumps(f"tip, given {fork}")), got


def test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe(tmp_path) -> None:
    """365 R3 (round 1, C1, C4): a change whose own `.sdlc/config.toml` names its own branch as
    `[git] base`, and which edits the probe's script, still gets the answer of the base branch
    the main checkout names."""
    root, tree = _probed(tmp_path)
    (tree / ".sdlc").mkdir()
    (tree / ".sdlc" / "config.toml").write_text(
        '[git]\nbase = "change"\n', encoding="utf-8", newline="\n"
    )
    (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\n', encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "the change names itself the base and passes itself")
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
    assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


def test_a_probe_with_no_checkout_starts_nothing(tmp_path) -> None:
    """365 R4: a probe naming no `{checkout}` runs nothing and is unread, saying so."""
    root, tree = _probed(tmp_path)
    log = tmp_path / "ran.log"
    got = factory.landing.run_probe(tree, f"echo ran >> {log.as_posix()}")
    assert got == ("unread", "the base branch's [land] probe names no {checkout}"), got
    assert not log.exists(), "nothing ran"


@pytest.mark.parametrize("answer", ["pass", "refuse", "exit", "timeout"])
def test_the_probe_leaves_no_tree_and_writes_no_checkout(tmp_path, monkeypatch, answer) -> None:
    """365 R3: after a pass, a refusal, a non-zero exit and a timeout, no `sdlc-cases-*` tree is
    left, and neither checkout's status nor the worktree list has changed."""
    root, tree = _probed(tmp_path)
    temp = tmp_path / "temp"
    temp.mkdir()
    monkeypatch.setattr(factory.landing.tempfile, "tempdir", str(temp))
    # Only the probe that must run out has its limit cut (670 R20).
    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 0.2 if answer == "timeout" else 1)
    command = {
        "pass": 'echo "SDLC-PROBE: pass" # {checkout}',
        "refuse": "sh probe.sh {checkout}",
        "exit": "touch made-here; exit 4 # {checkout}",
        "timeout": "sleep 20 # {checkout}",
    }[answer]
    before = [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
              _git(root, "worktree", "list", "--porcelain")]  # fmt: skip
    got = factory.landing.run_probe(tree, command)
    assert (got is None) == (answer == "pass"), got
    assert list(temp.iterdir()) == [], "the base tree is removed"
    assert before == [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                      _git(root, "worktree", "list", "--porcelain")]  # fmt: skip


def test_a_probe_that_cant_run_or_find_its_base_is_unread(tmp_path, monkeypatch) -> None:
    """365 R6: an `OSError` starting it, a base tree git couldn't check out, and no merge base
    are each unread, with why, never a pass."""
    root, tree = _probed(tmp_path)
    command = 'echo "SDLC-PROBE: pass" # {checkout}'

    def no_sh(command):
        raise OSError("no sh on PATH")

    with monkeypatch.context() as m:
        m.setattr(factory, "_sh", no_sh)
        assert factory.landing.run_probe(tree, command) == ("unread", "didn't run: no sh on PATH")
    with monkeypatch.context() as m:
        m.setattr(factory.landing, "_git_env", lambda *a, **k: None)
        got = factory.landing.run_probe(tree, command)
        assert got[0] == "unread" and "couldn't check out the base branch at" in got[1], got
    _git(tree, "checkout", "-q", "--orphan", "lone")
    _git(tree, "commit", "-q", "-m", "no shared history")
    got = factory.landing.run_probe(tree, command)
    assert got == ("unread", "no merge base with 'main'"), got


def test_a_timed_out_probe_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    """365 R6: a probe that times out is unread, and is killed with everything it started, a
    grandchild holding its stdout included."""
    import time

    root, tree = _probed(tmp_path)
    pid_file = tmp_path / "grandchild.pid"
    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 2)
    got = factory.landing.run_probe(
        tree, f"sleep 30 & echo $! > {pid_file.as_posix()}; wait # {{checkout}}"
    )
    assert got == ("unread", "timed out after 2s"), got
    pid = int(pid_file.read_text(encoding="utf-8"))

    def alive() -> bool:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        return True

    deadline = time.monotonic() + 5
    while alive() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert not alive(), f"grandchild {pid} outlived its probe"


def test_the_probe_gets_no_loop_marker(tmp_path, monkeypatch) -> None:
    """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
    stdin, even when this process's own stdin holds text."""
    root, tree = _probed(tmp_path)
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "1")
    out, read = tmp_path / "env.txt", tmp_path / "stdin.txt"
    r, w = os.pipe()
    os.write(w, b"the person's own input\n")
    os.close(w)
    saved = os.dup(0)
    os.dup2(r, 0)
    try:
        got = factory.landing.run_probe(
            tree,
            f"env > {out.as_posix()}; cat > {read.as_posix()}; "
            'echo "SDLC-PROBE: pass" # {checkout}',
        )
    finally:
        os.dup2(saved, 0)
        os.close(saved)
        os.close(r)
    assert got is None, got
    names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
    assert factory.AUTOPILOT_RUN_ENV not in names and factory.train.TRAIN_RUN_ENV not in names
    assert read.read_text(encoding="utf-8") == "", "nothing of this process's stdin reaches it"


def test_a_probe_printing_bytes_that_arent_utf8_is_still_read(tmp_path) -> None:
    """365 R11: the probe's output is read with `errors="replace"`, so a line that isn't UTF-8
    never crashes `land-check`, and its last line is still read."""
    root, tree = _probed(tmp_path)
    got = factory.landing.run_probe(
        tree, "printf '\\377\\376 junk\\n'; echo 'SDLC-PROBE: refuse: odd bytes' # {checkout}"
    )
    assert got == ("refused", '"odd bytes"'), got
    got = factory.landing.run_probe(tree, "printf 'x\\377\\n' # {checkout}")
    assert got[0] == "unread" and "\ufffd" in got[1], got


# A probe that refuses a change whose checkout path names `refused`, and passes the rest, logging
# each checkout it was given to `$PROBE_LOG`.
SPLIT_PROBE = (
    'echo {checkout} >> "$PROBE_LOG"; case {checkout} in *refused*) '
    'echo "SDLC-PROBE: refuse: table empty";; *) echo "SDLC-PROBE: pass";; esac'
)


@needs_uv
def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R2: with no `[land] probe`, no probe runs and `land-check` carries no `probe` key or
    kind; a probe that passes leaves its output exactly as it was unset."""
    root = _repo(tmp_path)
    _ready(root, "plain", "plain's one")
    _probe_main(root, "[land]\nbatch = 5\n")

    def never(*a, **k):
        raise AssertionError("no probe runs with the key unset")

    with monkeypatch.context() as m:
        m.setattr(factory.landing, "run_probe", never)
        _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = unset["batch"][0]
    assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
    # 510 R4, R6: `changed` and `preview` beside `shown`.
    assert sorted(unset) == ["auto", "batch", "changed", "clear", "details", "excluded", "limit",
                             "over_limit", "preview", "question", "shown", "typed",
                             "warnings"]  # fmt: skip
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
    _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert (tmp_path / "probe.log").is_file(), "the probe ran"
    assert passed == unset


@needs_uv
def test_land_check_probes_each_change_once_with_its_own_checkout(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R7: `land-check` over two changes runs the probe twice, each given its own
    `{checkout}`."""
    root = _repo(tmp_path)
    one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
    log = tmp_path / "probe.log"
    monkeypatch.setenv("PROBE_LOG", str(log))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    _run(capsys, factory.landing.cmd_land_check, root, [])
    got = log.read_text(encoding="utf-8").splitlines()
    assert sorted(got) == sorted(t.resolve().as_posix() for t in (one, two)), got


@needs_uv
def test_a_probe_refusal_is_a_signal_only(tmp_path, capsys, monkeypatch) -> None:
    """365 R5, R8: a refused change stays in the batch, in its place, with a `probe` signal in
    the host's words; nothing is excluded or over the limit, and the batch is never clear."""
    root = _repo(tmp_path)
    _ready(root, "refused", "refused's")
    _ready(root, "plain", "plain's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, "[land]\nbatch = 5\n")
    _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["change"] for c in out["batch"]] == [c["change"] for c in unset["batch"]]
    assert (
        (out["excluded"], out["over_limit"]) == (unset["excluded"], unset["over_limit"]) == ([], [])
    )
    assert out["clear"] is False
    refused = next(c for c in out["batch"] if c["change"].endswith("refused"))
    said = 'the host\'s probe refuses it: "table empty"'
    assert refused["probe"] == said and said in refused["signals"], refused
    assert refused["signal_kinds"][refused["signals"].index(said)] == "probe"
    plain = next(c for c in out["batch"] if c["change"].endswith("plain"))
    assert "probe" not in plain and "probe" not in plain["signal_kinds"], plain
    assert "Host's probe: the host's probe refuses it" in out["shown"]
    assert "its host probe's refusals approved as shown" in out["details"]
    assert factory.landing.SIGNAL_KINDS.index("probe") == (
        factory.landing.SIGNAL_KINDS.index("cases") + 1
    )


@needs_uv
def test_land_by_auto_refuses_what_the_probe_refuses_and_by_person_probes_nothing(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R7: `land --by auto` rechecks the probe and refuses a change it refuses, in its
    words; `land --by person` starts no probe and lands it."""
    root = _repo(tmp_path)
    tree = _ready(root, "refused", "refused's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert "the gate is the person's" in readiness["refusal"], readiness["refusal"]
    assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the host's probe refuses it" in out["refusals"][0], out
    ran: list[str] = []
    monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
    readiness = factory.landing._land_readiness(tree, _folder(tree), "autopilot")
    assert readiness["refusal"] is None and ran == [], "autopilot's land starts no probe"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert ran == [], "no probe inside the train"


@needs_uv
@pytest.mark.parametrize(
    "probe, why",
    [
        ("echo boom >&2; exit 3 # {checkout}", 'exit 3, the probe said: "boom"'),
        ("echo all fine # {checkout}", "its last line isn't SDLC-PROBE: pass"),
    ],
)
def test_an_unread_probe_is_a_signal_that_stops_an_auto_landing(
    tmp_path, capsys, probe, why
) -> None:
    """365 R6, R7 (round 1, C2): a probe that doesn't read is a `probe` signal saying so, in the
    batch and its question, the batch never clear, and `land --by auto` refuses with it."""
    root = _repo(tmp_path)
    tree = _ready(root, "unread", "unread's")
    _probe_main(root, f"[land]\nprobe = '{probe}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    (entry,) = out["batch"]
    said = entry["probe"]
    assert said.startswith("the host's probe didn't read: ") and why in said, said
    assert entry["signal_kinds"][entry["signals"].index(said)] == "probe"
    assert out["clear"] is False and f"Host's probe: {said}" in out["shown"]
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert "the gate is the person's" in readiness["refusal"] and said in readiness["refusal"]


def _names_itself_base(tree: Path) -> str:
    """Write, uncommitted, a `.sdlc/config.toml` in worktree `tree` naming its own branch as
    `[git] base`; return the branch."""
    branch = _git(tree, "rev-parse", "--abbrev-ref", "HEAD")
    (tree / ".sdlc").mkdir(exist_ok=True)
    (tree / ".sdlc" / "config.toml").write_text(
        f'[git]\nbase = "{branch}"\n', encoding="utf-8", newline="\n"
    )
    return branch


def test_a_worktree_never_picks_the_base_branch_whose_policy_it_reads(tmp_path) -> None:
    """367: a change whose worktree names its own branch as `[git] base`, a branch holding its
    own `[land]` and `[review]`, still reads the base branch's, as the main checkout names it."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[review]\nsensitive = ["src/"]\n', encoding="utf-8", newline="\n"
    )
    _probe_main(root, "[land]\nauto = true\nbatch = 4\n")
    tree = root / ".claude" / "worktrees" / "own-base"
    _git(root, "worktree", "add", "-q", "-b", "own-base", str(tree))
    (tree / ".sdlc" / "factory.toml").write_text(
        "[land]\nauto = false\nbatch = 1\n", encoding="utf-8", newline="\n"
    )
    (tree / ".sdlc" / "config.toml").write_text(
        "[review]\nsensitive = []\n", encoding="utf-8", newline="\n"
    )
    _git(tree, "commit", "-q", "-am", "a change loosens its own policy")
    assert _names_itself_base(tree) == "own-base"
    assert factory._base(tree) == "main", "the main checkout's base, never the worktree's"
    assert factory._base_factory(tree)["land"] == {"auto": True, "batch": 4}
    assert factory.load_config(tree)[0]["land"]["auto"] is True
    assert factory._review_list(tree, factory._base(tree), "sensitive") == ["src/"]


@needs_uv
def test_a_worktree_naming_its_own_base_still_gets_the_base_branchs_probe(
    tmp_path, monkeypatch
) -> None:
    """367: `land --by auto`'s recheck reads `[land] probe` from the main checkout's base branch,
    whatever branch the change's own uncommitted config names."""
    root = _repo(tmp_path)
    tree = _ready(root, "refused", "refused's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    _names_itself_base(tree)
    _resnap(tree)  # the edit as reviewed: the probe alone is left to refuse it
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]


def test_the_landing_shows_the_probe_and_its_clause() -> None:
    """365 R9: a change with a probe signal gets a `Host's probe:` line in what the dialog shows,
    and the question its clause, after the cases' clauses; neither appears without one."""
    said = 'the host\'s probe refuses it: "table empty"'
    plain = [_entry("001-a"), _entry("002-b")]
    probed = [_entry("001-a", probe=said), _entry("002-b")]
    assert "Host's probe" not in factory.landing.land_shown(plain)
    assert "probe" not in factory.landing.land_question(plain, "main")
    shown = factory.landing.land_shown(probed)
    assert f"001-a\n  Impact: none proposed\n  Host's probe: {said}" in shown, shown
    question = factory.landing.land_question(
        [
            _entry(
                "001-a",
                probe=said,
                cases={"scope": ["c"], "cap_usd": 1, "failed": [{"case": "c", "graders": []}]},
            )
        ],
        "main",
    )
    assert "cases approved as shown, its host probe's refusals approved as shown," in question


@needs_uv
@pytest.mark.parametrize("ledger", ["missing", "unreadable"])
def test_land_close_reports_released_whatever_the_supervisor_ledger(
    tmp_path, capsys, ledger
) -> None:
    """434 R11: `land --close` still reports `released` with no supervisor ledger, and with one it
    can't read, then with a `released_problem` naming it: the change has landed."""
    root = _repo(tmp_path)
    tree = _ready(root, "told", "told's one")
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    if ledger == "unreadable":
        (common / factory.run_records.SUPERVISOR_LEDGER).mkdir()
    _stack(root, tree, capsys, "person")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and out["released"] == [], out
    if ledger == "missing":
        assert "released_problem" not in out, out
    else:
        assert factory.run_records.SUPERVISOR_LEDGER in out["released_problem"], out


# ---------------------------------------------------------------- the host's deploy (448)


def _deploy_main(root: Path, command: str | None) -> None:
    """Commit `.sdlc/config.toml` on the base branch, naming `land_deploy` when `command` is set."""
    (root / ".sdlc").mkdir(exist_ok=True)
    text = f"[commands]\nland_deploy = '{command}'\n" if command else ""
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", "config.toml")


@needs_uv
def test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it(tmp_path, capsys) -> None:
    """448 R12: with the base branch's `land_deploy` set, each change carries a `deploy` signal,
    the batch is never clear, the question names the command, and `shown` names it with the
    change's number; unset, the question and `shown` are as they were."""
    root = _repo(tmp_path)
    _ready(root, "one", "one's")
    _ready(root, "two", "two's")
    _deploy_main(root, None)
    _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert all("deploy" not in c["signal_kinds"] and "deploy" not in c for c in unset["batch"])
    assert "deploy" not in unset["details"] and "Deploy" not in unset["shown"]
    _deploy_main(root, "! make deploy {id}")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["clear"] is False
    for c in out["batch"]:
        number = c["change"].split("-")[0]
        assert c["deploy"] == f"make deploy {number}"
        said = f"its deploy runs after its close: make deploy {number}"
        assert c["signal_kinds"][c["signals"].index(said)] == "deploy"
        assert f"Deploy after its close: make deploy {number}" in out["shown"]
    clause = (
        "each change's deploy (make deploy {id}) run from the main checkout after its close, "
        "in order, stopping at the first deploy that stops"
    )
    assert clause in out["details"], out["details"]
    assert out["details"].replace(f", {clause}", "") == unset["details"]


# ---------------------------------------------------------------- what a close runs (452)


SETS_CLOSE = "[commands]\nland_deploy = '! make deploy {id}'\n\n[git]\npush = [\"close\"]\n"
SETS_SAID = (
    'sets what a close runs: commands.land_deploy: unset → "! make deploy {id}"; '
    'git.push: unset → ["close"]'
)
SETS_CLAUSE = "what its changes set for a close to run taking effect as shown"


def _sets(tree: Path, text: str) -> None:
    """The change's own `.sdlc/config.toml`, uncommitted as at `stage: test`, and its last review
    round's snapshot taken again, so the edit is no `unreviewed` signal."""
    (tree / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _resnap(tree)


def test_a_close_value_escapes_hidden_characters() -> None:
    """453: a close key's value shows each Unicode format, line or paragraph separator character
    as its escape, so the question names what close runs; other values render as `json.dumps`
    does, non-ASCII letters raw."""
    hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    got = factory.landing._close_value(
        {"commands": {"land_deploy": hidden}}, "commands", "land_deploy"
    )
    assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got
    assert not any(c in got for c in "\u202e\u200b\u2028\U000e0001")
    para = factory.landing._close_value({"git": {"push": ["a\u2029b"]}}, "git", "push")
    assert para == '["a\\u2029b"]', para
    plain = {"release": {"remote": "ürsprung — 起源"}}
    assert factory.landing._close_value(plain, "release", "remote") == '"ürsprung — 起源"'
    assert factory.landing._close_value(plain, "git", "push") == factory.landing.CLOSE_UNSET


def test_a_close_key_shows_its_control_characters_escaped() -> None:
    """456 R25: a control character `json.dumps` lets through, DEL (`\\x7f`) or a C1 control
    (`\\x85`), is shown as its escape too; those it escapes itself render as it writes them."""
    got = factory.landing._close_value(
        {"commands": {"land_deploy": "make\x7fdeploy\x85 {id}\tthen"}}, "commands", "land_deploy"
    )
    assert got == '"make\\u007fdeploy\\u0085 {id}\\tthen"', got
    assert not any(c in got for c in "\x7f\x85\t")


def test_a_change_that_sets_who_lands_directly_names_it(tmp_path) -> None:
    """682 R3: a change that sets `[git] direct` in its own config is named by `close_keys_set()`,
    so the landing question shows it as it shows every other close key."""
    root = _repo(tmp_path)
    tree = tmp_path / "001-thing"
    _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
    (tree / ".sdlc").mkdir()
    (tree / ".sdlc" / "config.toml").write_text('[git]\ndirect = "write"\n', encoding="utf-8")
    assert factory.landing.close_keys_set(tree) == (
        [{"key": "git.direct", "base": "unset", "lands": '"write"'}], None,
    )  # fmt: skip


@needs_uv
def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:
    """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
    `commands` signal naming each key with its base and landed values, in the close keys' order;
    its entry carries `commands`, `shown` lists them under it, the question adds its clause, and
    the batch is never clear. The change that sets nothing carries no key."""
    root = _repo(tmp_path)
    plain = _ready(root, "plain", "plain's")
    tree = _ready(root, "sets", "sets'")
    _sets(tree, SETS_CLOSE)
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in out["batch"]}
    entry = by[tree.name]
    assert entry["signals"] == [SETS_SAID] and entry["signal_kinds"] == ["commands"], entry
    assert out["clear"] is False
    assert entry["commands"] == [
        {"key": "commands.land_deploy", "base": "unset", "lands": '"! make deploy {id}"'},
        {"key": "git.push", "base": "unset", "lands": '["close"]'},
    ]
    assert "commands" not in by[plain.name] and by[plain.name]["signals"] == []
    [block] = [b for b in out["shown"].split("\n\n") if b.startswith(tree.name)]
    assert (
        "  What a close runs, as it sets it:\n"
        '  - commands.land_deploy: unset → "! make deploy {id}"\n'
        '  - git.push: unset → ["close"]'
    ) in block, out["shown"]
    assert out["shown"].count("What a close runs") == 1
    assert SETS_CLAUSE in out["details"], out["details"]


@needs_uv
@pytest.mark.parametrize("case", ["base moved", "other keys", "base holds it"])
def test_a_key_only_the_base_changed_is_never_the_changes(tmp_path, capsys, case) -> None:
    """452 R2: no `commands` signal for a key the base set after the change forked (the change
    still carries its `deploy` signal), for a change editing only other keys, or for a change
    setting a key to the value the base's tip already holds."""
    root = _repo(tmp_path)
    if case == "base moved":
        _config(root, "[commands]\nland_deploy = 'make old {id}'\n")
        tree = _ready(root, "plain", "plain's")
        _deploy_main(root, "make new {id}")
    elif case == "other keys":
        _config(root, "[git]\npush = []\n")
        tree = _ready(root, "plain", "plain's")
        _sets(tree, '[git]\npush = []\n\n[review]\nsensitive = ["x/"]\n')
    else:
        tree = _ready(root, "plain", "plain's")
        _deploy_main(root, "make deploy {id}")
        _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
    assert SETS_CLAUSE not in out["details"]
    if case != "other keys":
        assert "deploy" in entry["signal_kinds"], entry


@needs_uv
def test_an_unparsable_config_is_a_commands_signal(tmp_path, capsys) -> None:
    """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
    exclusion. A base tip whose config won't parse is refused before the question (679): where
    a change lands can't be read, and close would refuse it."""
    root = _repo(tmp_path)
    tree = _ready(root, "broken", "broken's")
    _sets(tree, "[commands\nland_deploy = 'x'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["excluded"] == [], out["excluded"]
    [entry] = out["batch"]
    said = (
        "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes "
        "run can't be read"
    )
    assert entry["signal_kinds"][entry["signals"].index(said)] == "commands", entry
    assert entry["commands"] == [], "a signal, with nothing to list"
    assert SETS_CLAUSE not in out["details"] and "What a close runs" not in out["shown"]
    _config(root, "[commands\n")
    _sets(tree, "[commands]\nland_deploy = 'x'\n")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 1 and not out.get("question"), out
    assert [r for r in out["refusals"] if "on main won't parse" in r], out


@needs_uv
def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:
    """452 R7: `land --by auto`'s recheck refuses a change that sets `land_deploy`, naming the
    signal, since the gate is the person's."""
    root = _repo(tmp_path)
    tree = _ready(root, "sets", "sets'")
    _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
    got = factory.landing._land_readiness(tree, _folder(tree), "auto")
    said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
    assert got["refusal"] == f"the gate is the person's: {said}", got["refusal"]


@needs_uv
def test_a_change_that_moves_the_push_remote_carries_a_signal(tmp_path, capsys) -> None:
    """452 D2: `release.remote`, where every later close pushes the base branch, is a close key,
    named after `git.push`, so a change moving it to another remote is shown before the yes."""
    root = _repo(tmp_path)
    tree = _ready(root, "remote", "remote's")
    _sets(tree, '[git]\npush = ["close"]\n\n[release]\nremote = "upstream"\n')
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
    assert entry["commands"] == [
        {"key": "git.push", "base": "unset", "lands": '["close"]'},
        {"key": "release.remote", "base": "unset", "lands": '"upstream"'},
    ]
    assert '  - release.remote: unset → "upstream"' in out["shown"], out["shown"]


@needs_uv
@pytest.mark.parametrize(
    ("base", "mine", "was", "lands"),
    [
        ("", "land_deploy_handover = [77]\n", "unset", "[77]"),
        ("land_deploy_handover = []\n", "land_deploy_handover = [77]\n", "[]", "[77]"),
        ("land_deploy_handover = [77]\n", "", "[77]", "unset"),
        ("land_deploy_handover = [77]\n", "land_deploy_handover = [77]\n", None, None),
    ],
    ids=["sets", "changes", "removes", "as forked"],
)
def test_a_change_that_sets_the_handover_codes_carries_a_signal(
    tmp_path, capsys, base, mine, was, lands
) -> None:
    """522: `land_deploy_handover` decides how a later close reads its deploy's exit, so a change
    that sets, changes or removes it carries a `commands` signal naming it with its base and
    landed values; one that edits another key and leaves it as it forked carries none."""
    root = _repo(tmp_path)
    _config(root, f"[commands]\n{base}")
    tree = _ready(root, "handover", "handover's")
    _sets(tree, f"[commands]\n{mine}\n[review]\nsensitive = ['x/']\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    if was is None:
        assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
        return
    key = "commands.land_deploy_handover"
    assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
    assert entry["signals"] == [f"sets what a close runs: {key}: {was} → {lands}"]
    assert entry["commands"] == [{"key": key, "base": was, "lands": lands}]
    assert f"  - {key}: {was} → {lands}" in out["shown"], out["shown"]


@needs_uv
def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
    """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
    question only while its `close_cleanup_runs` is true, and is never a signal; unset, or off,
    all three read as with no cleanup. `land-check` runs neither the deploy nor the cleanup."""
    root = _repo(tmp_path)
    _ready(root, "one", "one's")
    deploy = f"touch '{tmp_path}/deployed'"
    cleanup = f"touch '{tmp_path}/cleaned' {{id}}"
    head = f'[commands]\nland_deploy = "{deploy}"\n'

    def check(text: str) -> dict:
        _config(root, text)
        return _run(capsys, factory.landing.cmd_land_check, root, [])[1]

    plain = check(head)
    for text in (
        head + "close_cleanup_runs = true\n",
        head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = false\n',
        head + f'close_cleanup = "! {cleanup}"\n',
    ):
        out = check(text)
        assert (out["details"], out["shown"], out["batch"]) == (
            plain["details"],
            plain["shown"],
            plain["batch"],
        ), text
    out = check(head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = true\n')
    [entry] = out["batch"]
    number = entry["change"].split("-")[0]
    assert entry["cleanup"] == f"touch '{tmp_path}/cleaned' {number}"
    assert (entry["signals"], entry["signal_kinds"]) == (
        plain["batch"][0]["signals"],
        plain["batch"][0]["signal_kinds"],
    ), "never a signal"
    assert (
        f"  Deploy after its close: {deploy}\n"
        f"  Cleanup after its close: touch '{tmp_path}/cleaned' {number}"
    ) in out["shown"], out["shown"]
    clause = (
        f", each change's cleanup ({cleanup}) run from the main checkout as its close's last step"
    )
    assert "stopping at the first deploy that stops" + clause in out["details"], out["details"]
    assert out["details"].replace(clause, "") == plain["details"]
    assert not (tmp_path / "deployed").exists() and not (tmp_path / "cleaned").exists()


# ---------------------------------------------------------------- how a landing was gated (484)


def _landing_commit(tmp_path: Path, check: str | None = "true") -> tuple[Path, Path]:
    """A scratch repo on `main` whose tip is a landing commit (`Sdlc-Landed: by=auto
    impact=minor`) holding change `001-aa`'s folder, its base naming `check` when given."""
    root = tmp_path / "host"
    folder = root / ".sdlc" / "work" / "001-aa"
    (folder / "build").mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\n---\n", encoding="utf-8")
    if check is not None:
        (root / ".sdlc" / "config.toml").write_text(f'[commands]\ncheck = "{check}"\n', "utf-8")
    _git(root.parent, "init", "-q", "-b", "main", str(root))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "A change\n\nIt lands.\n\nSdlc-Landed: by=auto impact=minor")
    return root, folder


def _attempt(exit_: str = "0", scope: str | None = None, verdict: str = "PASS",
             remote: str | None = None) -> str:  # fmt: skip
    said = f"Scope: {scope}\n" if scope else ""
    said += f"Remote: {remote}\n" if remote else ""
    return f"## Attempt 1\n\nVerdict: {verdict}\nCommand: true\n{said}Build: abc\nExit: {exit_}\n"


def _landed_line(root: Path) -> str:
    return next(x for x in _git(root, "log", "-1", "--format=%B").splitlines()
                if x.startswith("Sdlc-Landed: "))  # fmt: skip


@pytest.mark.parametrize(
    ("record", "kind"),
    [(_attempt(), "full"), (_attempt("reused"), "reused"), (_attempt(scope="land_rest"), "rest"),
     (_attempt(verdict="FAIL"), None), (None, None), (_attempt(remote="land_remote"), "full")],
    ids=["full", "reused", "rest", "only-red", "no-record", "land_remote"],
)  # fmt: skip
def test_a_landing_outside_a_train_records_its_own_gate(tmp_path, record, kind) -> None:
    """484 R11: outside a train, the newest PASS in the change's own `build/land-<n>.gate.md`
    says `full`, `reused` (`Exit: reused`) or `rest` (`Scope: land_rest`); with none, the line is
    left as it is. A rerun finds the field current and amends nothing. 572 R8: a PASS a
    `land_remote` decided (`Remote: land_remote`) is all of `check`, so `full`."""
    root, folder = _landing_commit(tmp_path)
    if record is not None:
        (folder / "build" / "land-1.gate.md").write_text("GATE: x\n\n" + record, "utf-8")
    assert factory.landing.gate_kind(root, folder) == kind
    assert factory.landing._landed_gate(root, folder) is None
    want = "Sdlc-Landed: by=auto impact=minor" + (f" gate={kind}" if kind else "")
    assert _landed_line(root) == want
    head = _git(root, "rev-parse", "HEAD")
    assert factory.landing._landed_gate(root, folder) is None
    assert _git(root, "rev-parse", "HEAD") == head, "a rerun amends nothing"


def test_a_landing_with_no_check_records_none(tmp_path) -> None:
    """484 R11: a base branch naming no `[commands] check` gates nothing: `gate=none`."""
    root, folder = _landing_commit(tmp_path, check=None)
    assert factory.landing._landed_gate(root, folder) is None
    assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=none"


def test_a_train_landing_records_the_gate_that_covered_it(tmp_path, monkeypatch) -> None:
    """484 R11: in a train, the newest PASS among the gates the change took part in decides:
    `train` when it is on a later change's commit, else its own attempt's kind; a `gate=`
    already there is replaced, and `_relanded_by_person()`'s `by=` rewrite keeps it."""
    root, folder = _landing_commit(tmp_path)
    state = {"base": "main", "by": "person", "changes": {"001-aa": {"relanded": True}}}
    gates = [{"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full"}]
    monkeypatch.setattr(factory.train, "train_names",
                        lambda root, folder: (state, state["changes"]["001-aa"]))  # fmt: skip
    monkeypatch.setattr(factory.train, "_train_took_part", lambda root, state, name: gates)
    assert factory.landing._landed_gate(root, folder) is None
    assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=train"
    gates.append({"change": "001-aa", "verdict": "PASS", "exit": "reused", "scope": "full"})
    gates.append({"change": "002-bb", "verdict": "FAIL", "exit": "1", "scope": "full"})
    assert factory.landing._landed_gate(root, folder) is None
    assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=reused", "replaced"
    assert factory.landing._relanded_by_person(root, folder) is None
    assert _landed_line(root) == "Sdlc-Landed: by=person impact=minor gate=reused", "kept"


# A bisected prefix's PASS on the change's own stacked commit (564): it settles the bisect alone.
BISECT_PASS = {"change": "001-aa", "commit": "s-aa", "verdict": "PASS", "exit": "0",
               "scope": "bisect", "bisects": "002-bb/build/land-1.gate.md attempt 1"}  # fmt: skip


def _in_a_train(monkeypatch, gates: list[dict]) -> dict:
    """Change `001-aa` live in a train stacked at `s-aa`, holding `gates`, each on a commit with
    its stacked commit as an ancestor."""
    state = {"base": "main", "by": "auto", "gates": gates,
             "changes": {"001-aa": {"stacked": "s-aa"}}}  # fmt: skip
    monkeypatch.setattr(factory.train, "train_names",
                        lambda root, folder: (state, state["changes"]["001-aa"]))  # fmt: skip
    monkeypatch.setattr(factory.landing, "_is_ancestor", lambda root, a, b: True)
    return state


def test_a_bisect_pass_gives_no_gate_kind(tmp_path, monkeypatch) -> None:
    """564 R9: a bisect's PASS among the gates the change took part in is no covering attempt:
    `gate_kind()` gives no `gate=` kind from it, and a later `check` PASS on the tip still does."""
    root, folder = _landing_commit(tmp_path)
    gates = [dict(BISECT_PASS)]
    _in_a_train(monkeypatch, gates)
    assert factory.landing.gate_kind(root, folder) is None
    gates.append({"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full",
                  "commit": "s-bb"})  # fmt: skip
    assert factory.landing.gate_kind(root, folder) == "train"


def test_a_bisect_pass_never_covers_a_change_at_its_gate(tmp_path, monkeypatch) -> None:
    """564 R9: `_land_gate_state()`, the gate `land_verdict()` reads, never takes a bisect's PASS
    as the train's cover, nor the change's own record's bisect attempt as its verdict, on the
    build as it stands; a `check` PASS on the tip covers it as before."""
    root, folder = _landing_commit(tmp_path)
    gates = [dict(BISECT_PASS)]
    _in_a_train(monkeypatch, gates)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    record = "GATE: PASS\n\n" + _attempt(scope="bisect")
    (folder / "build" / "land-1.gate.md").write_text(record, encoding="utf-8", newline="\n")
    state = factory.landing._land_gate_state(root, folder, 1)
    assert state["current"] is None, state
    gates.append({"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full",
                  "commit": "s-bb"})  # fmt: skip
    assert factory.landing._land_gate_state(root, folder, 1)["current"] == "PASS"


# ---------------------------------------------------------------- what changed since shown (510)


def _shown_files(root: Path) -> tuple[Path, Path]:
    """The landing's record of what it last showed, and the text file its preview names (510)."""
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT


def _signalled(root: Path, slug: str) -> Path:
    """A ready change whose `impact: breaking` is a signal, so its batch is never clear."""
    return _ready(root, slug, f"{slug}'s one", impact="breaking")


def _note(tree: Path, *notes: str) -> None:
    """Add `- SHOWN:` notes to the change's `decision.md`: lines its `shown` gains."""
    decision = _folder(tree) / "decision.md"
    said = "".join(f"- SHOWN: {n}\n" for n in notes)
    decision.write_text(decision.read_text(encoding="utf-8") + said, encoding="utf-8")


def _asked(capsys, root: Path, idents: list[str] | None = None) -> tuple[int, dict]:
    return _run(capsys, factory.landing.cmd_land_check, root, idents or [], asking=True)


@needs_uv
def test_land_check_without_asking_writes_nothing(tmp_path, capsys) -> None:
    """510 R1: a plain `land-check` is a reading: it creates neither file, and leaves both as they
    were when a question wrote them."""
    root = _repo(tmp_path)
    _signalled(root, "plain")
    record, text = _shown_files(root)
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert (code, out["clear"]) == (0, False), out
    assert not record.exists() and not text.exists()
    record.write_text('{"asked": "2026-12-20T10:00:00Z", "batch": [], "changes": {}}',
                      encoding="utf-8")  # fmt: skip
    text.write_text("the terms once shown\n", encoding="utf-8")
    before = (record.read_bytes(), text.read_bytes())
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, out
    assert (record.read_bytes(), text.read_bytes()) == before


@needs_uv
def test_the_terms_are_the_same_with_a_record(tmp_path, capsys) -> None:
    """510 R5: the difference is a way to read the terms, never the terms: `shown`, `question`,
    `details` and `typed` are the same with a record whose entry differs as with none."""
    root = _repo(tmp_path)
    tree = _signalled(root, "terms")
    keys = ("shown", "question", "details", "typed")
    code, plain = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and plain["changed"] is None, plain
    record, _ = _shown_files(root)
    entry = {"asked": "2026-12-20T10:00:00Z", "lines": [tree.name, "  Impact: none proposed"]}
    record.write_text(json.dumps({"asked": entry["asked"], "batch": [tree.name],
                                  "changes": {tree.name: entry}}), encoding="utf-8")  # fmt: skip
    code, again = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and again["changed"], again
    assert {k: again[k] for k in keys} == {k: plain[k] for k in keys}
    assert again["shown"] == factory.landing.land_shown(again["batch"])


@needs_uv
def test_a_broken_shown_record_is_a_warning_never_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """510 R8: a record that won't read counts as none, and a write that fails leaves the output
    whole, its preview naming no file: each a warning, never a refusal."""
    root = _repo(tmp_path)
    tree = _signalled(root, "broken")
    _note(tree, *(f"note {i}" for i in range(45)))
    record, text = _shown_files(root)
    record.write_text("{not json", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["changed"] is None, out
    assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    # A bad top level, and a record that parses with the right keys but an entry for the change
    # in the batch that holds no `lines`, or isn't an entry at all: none and a warning, never a
    # `KeyError` or an `AttributeError` (round 1).
    top = {"asked": "2026-12-20T10:00:00Z", "batch": [tree.name]}
    wrongs = [
        '{"asked": 1, "batch": "x", "changes": []}',
        "[]",
        json.dumps({**top, "changes": {tree.name: {"asked": "2026-12-20T10:00:00Z"}}}),
        json.dumps({**top, "changes": {tree.name: ["  Impact: none proposed"]}}),
    ]
    for wrong in wrongs:
        record.write_text(wrong, encoding="utf-8")
        found, said = factory.landing.read_shown(root)
        assert found is None and said and factory.landing.LAND_SHOWN in said, (wrong, found)
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["changed"] is None, out
        assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    record.unlink()

    def refused(path: Path, said: str) -> None:
        raise PermissionError(f"read-only: {path}")

    monkeypatch.setattr(factory, "_write_atomic", refused)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    code, out = _asked(capsys, root)
    assert code == 0 and out["shown"] and out["question"], out
    assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
    assert any("read-only" in w for w in out["warnings"]), out["warnings"]
    assert not record.exists() and not text.exists()


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_asking_records_only_a_question_asked(tmp_path, capsys) -> None:
    """510 R2: `--asking` writes the record and the text file only for a question it asks: never
    for an empty batch, nor a clear one, which approves itself."""
    root = _repo(tmp_path)
    record, text = _shown_files(root)
    code, out = _asked(capsys, root)
    assert (code, out["batch"], out["preview"]) == (0, [], None), out
    assert not record.exists() and not text.exists(), "an empty batch asks nothing"
    clear = _ready(root, "clear", "clear's one")
    code, out = _asked(capsys, root)
    assert (code, out["clear"]) == (0, True), out
    assert not record.exists() and not text.exists(), "a clear batch asks nothing"
    asked = _signalled(root, "asked")
    code, out = _asked(capsys, root, [asked.name[:3]])
    assert (code, out["clear"]) == (0, False), out
    assert record.is_file() and text.is_file()
    assert json.loads(record.read_text(encoding="utf-8"))["batch"] == [asked.name]
    assert clear.name not in json.loads(record.read_text(encoding="utf-8"))["changes"]


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_the_shown_record_keeps_each_change_until_it_is_gone(tmp_path, capsys) -> None:
    """510 R3: keyed by change, the time each was asked and its block's lines as shown; a change
    left out of the next question keeps its entry, and one whose folder is gone loses it."""
    root = _repo(tmp_path)
    one, two = _signalled(root, "one"), _signalled(root, "two")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and [c["change"] for c in out["batch"]] == [one.name, two.name], out
    first = json.loads(record.read_text(encoding="utf-8"))
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", first["asked"]), first
    assert first["batch"] == [one.name, two.name]
    assert ["\n".join(first["changes"][n]["lines"]) for n in first["batch"]] == (
        factory.landing.land_blocks(out["batch"])
    )
    code, out = _asked(capsys, root, [one.name[:3]])
    assert code == 0, out
    kept = json.loads(record.read_text(encoding="utf-8"))
    assert kept["batch"] == [one.name]
    assert kept["changes"][two.name] == first["changes"][two.name], "left out, still kept"
    assert kept["changes"][one.name]["lines"] == out["shown"].splitlines()
    _git(root, "worktree", "remove", "--force", str(two))
    code, out = _asked(capsys, root, [one.name[:3]])
    assert code == 0, out
    assert set(json.loads(record.read_text(encoding="utf-8"))["changes"]) == {one.name}


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
    """510 R4: asked twice, with a note the approver shows added between, the second names that
    note under its part's head and nothing else."""
    root = _repo(tmp_path)
    tree = _signalled(root, "gained")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    _note(tree, "the copy on the drafts page reads flat")
    code, out = _asked(capsys, root)
    assert code == 0, out
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 1 added, 0 gone",
        "  + Shown at landing: the copy on the drafts page reads flat",
    ]), out["changed"]  # fmt: skip
    code, out = _asked(capsys, root)
    assert out["changed"].splitlines()[1].endswith("): unchanged"), out["changed"]


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_changed_names_who_joined_and_who_left(tmp_path, capsys) -> None:
    """510 R4: over a batch that changed, a change never shown is new, one shown before but not in
    the last question is new to the batch, and one in the last but not this one left it."""
    root = _repo(tmp_path)
    a, b, c = (_signalled(root, slug) for slug in ("aa", "bb", "cc"))
    record, _ = _shown_files(root)
    _asked(capsys, root, [a.name[:3], b.name[:3]])
    shown = json.loads(record.read_text(encoding="utf-8"))["changes"]
    code, out = _asked(capsys, root, [a.name[:3], c.name[:3]])
    assert code == 0, out
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {a.name} (shown {shown[a.name]['asked']}): unchanged",
        f"- {c.name}: new to the batch, shown for the first time",
        f"- {b.name}: left the batch",
    ]), out["changed"]  # fmt: skip
    code, out = _asked(capsys, root, [b.name[:3], c.name[:3]])
    lines = out["changed"].splitlines()
    assert lines[1] == f"- {b.name} (shown {shown[b.name]['asked']}): new to the batch, unchanged"
    assert lines[2].startswith(f"- {c.name} (shown ") and lines[2].endswith("): unchanged")
    assert lines[3:] == [f"- {a.name}: left the batch"], lines


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_the_preview_leads_with_what_changed_and_names_its_file(tmp_path, capsys) -> None:
    """510 R6: the preview is `shown` on a first showing, else what changed then `shown`, cut by
    `_preview_cut()` naming the file that holds it uncut; a plain reading names no file."""
    root = _repo(tmp_path)
    tree = _signalled(root, "long")
    _note(tree, *(f"note {i}" for i in range(45)))
    _, text = _shown_files(root)
    where = f".git/{factory.landing.LAND_SHOWN_TEXT}"
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    assert out["preview"] == factory._preview_cut(out["shown"], where), out["preview"]
    assert text.read_text(encoding="utf-8") == out["shown"]
    _note(tree, "one more")
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"], out
    whole = f"{out['changed']}\n\n{out['shown']}"
    assert text.read_text(encoding="utf-8") == whole
    lines = out["preview"].splitlines()
    assert len(lines) == factory.PREVIEW_LINES + 1, lines
    assert lines[-1].endswith(f" more lines in {where}"), lines[-1]
    assert out["preview"] == factory._preview_cut(whole, where)
    assert lines[0] == factory.landing.SHOWN_CHANGED
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["preview"].endswith(", shown above"), out["preview"].splitlines()[-1]
    assert out["preview"].startswith(factory.landing.SHOWN_CHANGED)


@pytest.mark.portable
def test_an_item_carries_its_parts_head() -> None:
    """510 R4: an item is a `  - ` line with its continuation, under its part's head; a single
    line is an item of its own, never another item's continuation, and heads the items under it."""
    lines = [
        "001-a — a title",
        "  Impact: breaking (its approver's)",
        "  Person's steps:",
        "  - upload the build",
        "  to the store",
        "  Skills' cases (at most $5): one, two",
        "  - failed: one (grader)",
        "  Host's probe: refused",
    ]
    assert factory.landing.block_items(lines) == [
        (None, "001-a — a title"),
        (None, "Impact: breaking (its approver's)"),
        ("Person's steps", "upload the build to the store"),
        (None, "Skills' cases (at most $5): one, two"),
        ("Skills' cases", "failed: one (grader)"),
        (None, "Host's probe: refused"),
    ]


@needs_uv
def test_asking_is_refused_to_an_agent_and_to_autopilot(tmp_path, capsys, monkeypatch) -> None:
    """510 R7: only a question a person is asked is recorded: `--asking` refuses, writing nothing,
    in an agent's session and under autopilot; the plain reading is theirs still."""
    root = _repo(tmp_path)
    _signalled(root, "refused")
    record, text = _shown_files(root)
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    code, out = _asked(capsys, root)
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    assert not record.exists() and not text.exists()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["shown"], out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _asked(capsys, root)
    assert code == 1 and "autopilot" in out["refusals"][0], out
    assert not record.exists() and not text.exists()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and out["shown"], out


@needs_uv
@pytest.mark.usefixtures("as_the_person")
def test_land_check_names_a_line_gone_and_one_changed(tmp_path, capsys) -> None:
    """510 R4: a note removed between two questions is a `−` line under its part's head, and one
    reworded is one gone and one added, each counted on the change's line."""
    root = _repo(tmp_path)
    tree = _signalled(root, "gone")
    _note(tree, "the copy reads flat", "a test may flake")
    record, _ = _shown_files(root)
    code, out = _asked(capsys, root)
    assert code == 0 and out["changed"] is None, out
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    decision = _folder(tree) / "decision.md"
    said = decision.read_text(encoding="utf-8")
    decision.write_text(said.replace("- SHOWN: a test may flake\n", ""), encoding="utf-8")
    code, out = _asked(capsys, root)
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 0 added, 1 gone",
        "  − Shown at landing: a test may flake",
    ]), out["changed"]  # fmt: skip
    asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
    said = decision.read_text(encoding="utf-8")
    decision.write_text(said.replace("reads flat", "reads well"), encoding="utf-8")
    code, out = _asked(capsys, root)
    assert out["changed"] == "\n".join([
        factory.landing.SHOWN_CHANGED,
        f"- {tree.name} (shown {asked}): 1 added, 1 gone",
        "  + Shown at landing: the copy reads well",
        "  − Shown at landing: the copy reads flat",
    ]), out["changed"]  # fmt: skip


@pytest.mark.portable
def test_two_copies_of_an_item_count_as_two() -> None:
    """510 R4: multiples count: an item shown twice and now once is one gone, never unchanged;
    shown once and now three times, two added, each under its head."""
    block = ["001-a", "  Impact: breaking (its approver's)", "  How to recover:"]
    twice = [*block, "  - revert it", "  - revert it"]
    record = {"asked": "T0", "batch": ["001-a"],
              "changes": {"001-a": {"asked": "T0", "lines": twice}}}  # fmt: skip
    once = "\n".join([*block, "  - revert it"])
    assert factory.landing.shown_changes(["001-a"], [once], record).splitlines()[1:] == [
        "- 001-a (shown T0): 0 added, 1 gone",
        "  − How to recover: revert it",
    ]
    thrice = "\n".join([*block, "  - revert it", "  - revert it", "  - revert it"])
    record["changes"]["001-a"]["lines"] = once.splitlines()
    assert factory.landing.shown_changes(["001-a"], [thrice], record).splitlines()[1:] == [
        "- 001-a (shown T0): 2 added, 0 gone",
        "  + How to recover: revert it",
        "  + How to recover: revert it",
    ]


def test_the_landing_shows_an_overturned_call_with_both_calls() -> None:
    """693 R15: `land_blocks()` lists each settled call the person overturned under `Overturned by
    you:`, their answer and the approver's reason both, and the settled heading says how to
    overturn one first."""
    entry = _entry(
        "001-a",
        settled=[{"id": "D2", "text": "Log the id?", "reason": "spec R4"}],
        overturned=[{"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}],
    )
    block = factory.landing.land_blocks([entry])[0]
    assert (
        "  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\n"
        "  - D2: Log the id? (spec R4)"
    ) in block, block
    assert (
        "  Overturned by you:\n  - D3: Redact it? → keep it (the approver had settled it: spec R2)"
    ) in block, block
    items = factory.landing.block_items(block.splitlines())
    assert (
        "Overturned by you",
        "D3: Redact it? → keep it (the approver had settled it: spec R2)",
    ) in items


@needs_uv
def test_land_parts_gives_each_overturned_call(tmp_path) -> None:
    """693 R15: `land_parts()` gives `overturned`, each `{id, text, reason, answer}`, and an
    overturned line is neither settled nor assumed."""
    root = _repo(tmp_path)
    tree = _ready(root, "turned", "turned")
    folder = _folder(tree)
    (folder / "decisions.md").write_text(
        SETTLED_LEDGER
        + "- [x] D3 (security round 1, default): Redact it? → decided: keep it\n"
        + "  - OVERTURNED: spec R2\n",
        encoding="utf-8",
    )
    parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
    assert parts["overturned"] == [
        {"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}
    ], parts
    assert [d["id"] for d in parts["settled"]] == ["D2"]
    assert [d["id"] for d in parts["assumed"]] == ["D1"]


@pytest.mark.portable
def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:
    """510 R4: `SINGLE_LINE_RE` names every line `land_blocks()` writes with no head above it, so
    each is its own item after a list, never the last item's continuation."""
    entry = _entry(
        "001-a",
        intent={"title": "a title"},
        impact="breaking",
        person=["upload the build"],
        cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
        probe="refused: the probe said no",
        deploy="make deploy",
        cleanup="make clean",
    )
    lines = factory.landing.land_blocks([entry])[0].splitlines()
    singles = [ln for ln in lines if ln.startswith("  ") and not ln.startswith("  - ")
               and not ln.endswith(":")]  # fmt: skip
    assert [s.split(":")[0].split(" (")[0].strip() for s in singles] == [
        "Impact", "Skills' cases", "Host's probe", "Deploy after its close",
        "Cleanup after its close",
    ], singles  # fmt: skip
    items = factory.landing.block_items(lines)
    for single in singles:
        assert (None, single.strip()) in items, (single, items)
    assert ("Person's steps", "upload the build") in items, items
    assert ("Skills' cases", "failed: one") in items, items


@pytest.mark.portable
def test_a_cases_result_is_seen_only_under_its_own_head(tmp_path) -> None:
    """636: a cases result counts as seen only when the last question showed it under the change's
    `Skills' cases` head; the same words under another head (a `Shown at landing` note) leave it
    unseen, as no record or no entry does."""
    folder = tmp_path / "001-a"
    folder.mkdir()
    factory._note_line(folder, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    result = "skipped: declined at landing"
    head = ["001-a — a title", "  Impact: none proposed"]
    elsewhere = [*head, "  Shown at landing:", f"  - {result}"]
    under = [*head, "  Skills' cases (at most $5): one", f"  - {result}"]

    def unseen(lines: list[str] | None) -> list[str]:
        record = None if lines is None else {"changes": {"001-a": {"lines": lines}}}
        return factory.landing.unseen_cases(tmp_path, folder, record)

    assert unseen(elsewhere) == [result]
    assert unseen(under) == []
    assert unseen(None) == [result]
    assert unseen([]) == [result]


# ------------------------------------------------------- landing through a pull request (527)


@needs_uv
def test_a_change_that_turns_pr_mode_on_is_named_at_its_landing(tmp_path, capsys) -> None:
    """527 R28: `git.land` is a close key, so the landing's question says who sets it."""
    root = _repo(tmp_path)
    tree = _ready(root, "sets", "sets'")
    _sets(tree, '[git]\nland = "pr"\n')
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    (entry,) = out["batch"]
    assert entry.get("commands") == [{"key": "git.land", "base": "unset", "lands": '"pr"'}]
    assert out["clear"] is False and "git.land" in out["shown"]


# ---------------------------------------------------------------- the builder's panel (569)


def test_the_shown_text_names_the_reviewers_the_builder_skipped() -> None:
    """569 R12: a change whose build rounds ran a skipped panel has one `Review:` line under its
    impact, each skip with its reason; a change without skips has none."""
    skipped = [{"role": "behaviour", "why": "only README prose changed"},
               {"role": "test", "why": "no requirement's test changed"}]  # fmt: skip
    assert factory.landing.land_shown([_entry("007-a", skipped=skipped), _entry("008-b")]) == (
        "007-a\n"
        "  Impact: none proposed\n"
        "  Review: the builder skipped behaviour (only README prose changed), test (no "
        "requirement's test changed)\n\n"
        "008-b\n"
        "  Impact: none proposed"
    )


def test_the_shown_text_names_the_ui_reviewers_left_out() -> None:
    """651 R14: the landing's `Review:` line names the UI reviewers the run's last round left out,
    each with why, beside the builder's skips; alone when the builder skipped none."""
    why = "its screenshots match the base's on every page and width"
    left = [{"role": "ui", "why": why}, {"role": "ux", "why": why}]
    skipped = [{"role": "behaviour", "why": "only README prose changed"}]
    shown = factory.landing.land_shown(
        [_entry("007-a", skipped=skipped, left_out=left), _entry("008-b", left_out=left[:1])]
    )
    assert shown.splitlines()[2] == (
        f"  Review: the builder skipped behaviour (only README prose changed); left out ui ({why}),"
        f" ux ({why})"
    ), shown
    assert f"  Review: left out ui ({why})" in shown.splitlines(), shown


def _light_ready(root: Path, slug: str, skip: bool) -> Path:
    """A ready Tier 1 change at the light depth (the base lists `src/secret/`), its one build
    round reviewed by `code` and `docs`, and by `behaviour` too unless its builder's first
    report skipped it, its panel record vouched."""
    tree = _ready(root, slug, f"{slug}'s one", reviewed=False)
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "build").mkdir()
    line = "- SKIP REVIEW: behaviour: only README prose changed\n" if skip else ""
    (folder / "build" / "round-1.md").write_text(f"Built.\n{line}", encoding="utf-8")
    factory.record_panel(tree, folder, folder / "build" / "round-1.md")
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(folder, 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    )
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in ("code", "docs", *(() if skip else ("behaviour",))):
        reply = folder / "reviews" / "round-1" / f"{role}.md"
        reply.write_text(_verdict(role), encoding="utf-8")
        _recorded(reply)
    return tree


@needs_uv
def test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal(tmp_path, capsys) -> None:
    """569 R12: `land-check` shows the skip under the change and names no new risk signal: a
    change whose builder skipped `behaviour` is `clear` exactly as the same change reviewed by
    the whole light panel is."""
    clears = {}
    for skip in (False, True):
        (tmp_path / f"skip-{skip}").mkdir()
        root = _repo(tmp_path / f"skip-{skip}")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(
            '[review]\nsensitive = ["src/secret/"]\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "sensitive")
        tree = _light_ready(root, "first", skip)
        # The run's last reading, recorded as the loop records each (`runs/step.md`).
        head = _git(tree, "rev-parse", "--short", "HEAD")
        _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], head, True)
        step = (tree / ".sdlc" / "work" / tree.name / factory.run_records.STEP).read_text()
        assert ("SKIPPED: behaviour:" in step) is skip, step
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, batch
        [entry] = batch["batch"]
        clears[skip] = (batch["clear"], entry["signals"])
        said = "  Review: the builder skipped behaviour (only README prose changed)"
        assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
    assert clears[True] == clears[False] == (True, []), clears


# ------------------------------------------------------- the filed issue (585)


@pytest.mark.parametrize(
    "closes", [{"closes": [], "filed": [12]}, {"closes": [], "filed_unread": "GitHub couldn't"}]
)
def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:
    """585 R11: a change whose own issue someone filed, or whose register on issues can't be read
    to say, carries the `issue` signal, so it never lands `Sdlc-Landed: by=auto`; with neither,
    and no `closes:`, it doesn't."""
    root = _repo(tmp_path)
    tree = _ready(root, "keep-pins", "kept")
    folder = _folder(tree)
    cfg = factory.load_config(tree)[0]
    kinds: list[str] = []
    signals, _ = factory.landing.land_signals(
        folder, tree, "READY", cfg, pre={"closes": closes}, kinds=kinds
    )
    assert "issue" in kinds, signals
    kinds = []
    signals, _ = factory.landing.land_signals(
        folder, tree, "READY", cfg, pre={"closes": {"closes": []}}, kinds=kinds
    )
    assert "issue" not in kinds, signals


# ------------------------------------------------------------ 651: the landing's behaviour review

CLEAN_CHECK = '[commands]\ncheck = "test ! -f broken.txt"\n'
TRIMMED = (
    "a full-depth behaviour review passed round 1, the rebase was clean and the gate green on its "
    "first run"
)


def _vouched(tree: Path, folder: Path, rel: str, text: str) -> None:
    """`rel` in the change folder holding `text`, vouched as the script writes its records."""
    path = folder / rel
    factory._vouch(tree, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


@needs_uv
def test_a_clean_full_depth_landing_runs_no_behaviour_review(tmp_path, capsys) -> None:
    """651 R1, R3: a full-depth run whose last round's behaviour review passed, landed with a clean
    rebase, no patch round and a gate green on its first run, wants no reviewer: `land-verdicts`
    goes from `gate` to `pass`, naming the behaviour review it left out and why, and with
    `--record` the landing's step record carries it."""
    _, tree = _landing(tmp_path, capsys, CLEAN_CHECK)
    folder = _folder(tree)
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["missing"], out["left_out"]) == ("gate", ["behaviour"], []), out
    _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert gated["verdict"] == "PASS", gated
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
    assert (out["next"], out["missing"]) == ("pass", []), out
    assert out["left_out"] == [{"role": "behaviour", "why": TRIMMED}], out
    assert not (folder / "reviews" / "land-1" / "behaviour.md").exists()
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], step
    factory._record_land(tree, folder, "close")
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], "kept while the round is"


def _break(case: str, root: Path, tree: Path, folder: Path) -> None:
    """Break one of 651 R1's conditions in a landing stacked and not yet gated."""
    rnd = folder / "reviews" / "round-1"
    base = "a" * 40
    if case == "resolved":
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
    elif case == "light":
        _config(root, CLEAN_CHECK + '\n[review]\nsensitive = ["src/secret/"]\n')
        for role in ("security", "test"):
            (rnd / f"{role}.md").unlink()
    elif case == "changes":
        (rnd / "behaviour.md").write_text(
            _verdict("behaviour", "CHANGES", ("README.md:1: say more",)), encoding="utf-8"
        )
        _recorded(rnd / "behaviour.md")
    elif case == "no-reply":
        (rnd / "behaviour.md").unlink()
    elif case == "unrun":
        factory._note_unrun(tree, folder, rnd / "behaviour.md", "the machine had no room")
    elif case in ("patched-by-person", "patched-by-train"):
        opened = "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n" * (case[11:] == "train")
        _vouched(tree, folder, "build/patch-1.ask.md", f"{opened}ANSWER: D1\nBASE-TREE: {base}\n")
        _vouched(tree, folder, "build/patch-1.done.md", f"{factory.PATCH_DONE}\nREVIEWED: no\n")
    elif case == "red-earlier-round":
        red = "## Attempt 1\n\nVerdict: FAIL\nBuild: 0123456789abcdef\nExit: 1\n"
        _vouched(tree, folder, "build/land-1.gate.md", red)
        (folder / "reviews" / "land-2").mkdir(parents=True)
    elif case == "red-train-entry":
        state = factory.read_train(root)
        state["gates"].append({
            "change": folder.name, "commit": base, "attempt": 1, "verdict": "FAIL", "exit": "1",
            "prefix": 1, "file": f"{folder.name}/build/land-1.gate.md", "scope": "full",
            "command": "test ! -f broken.txt", "reused": None, "bisects": None,
        })  # fmt: skip
        factory.train.write_train(root, state)


@needs_uv
@pytest.mark.parametrize(
    "case",
    ["resolved", "light", "changes", "no-reply", "unrun", "patched-by-person", "patched-by-train",
     "no-gate", "red-earlier-round", "red-train-entry"],
)  # fmt: skip
def test_the_landing_behaviour_review_still_runs_when(tmp_path, capsys, case) -> None:
    """651 R2: each case breaks one of R1's conditions, and the behaviour review still runs, every
    reviewer of the panel after a resolved conflict; nothing is left out."""
    root, tree = _landing(tmp_path, capsys, None if case == "no-gate" else CLEAN_CHECK)
    folder = _folder(tree)
    _break(case, root, tree, folder)
    if case != "no-gate":
        _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert gated["verdict"] == "PASS", gated
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "review" and "behaviour" in out["missing"], out
    assert out["left_out"] == [], out
    if case == "resolved":
        assert set(out["missing"]) == set(REVIEWED), out


@needs_uv
def test_the_landing_question_says_when_behaviour_reviews_at_landing(
    tmp_path, capsys, monkeypatch
) -> None:
    """651 R4: `land-check`'s block for a change meeting R1's depth, round and patch conditions
    says when the landing's behaviour review runs, naming the round; one that doesn't gets no such
    line; and the line is never a risk signal: the change's signals, and whether the batch may
    land `by=auto`, are the same with it or without it."""
    root = _gated(tmp_path)
    trimmed = _ready(root, "trimmed", "trimmed's one")
    kept = _ready(root, "kept", "kept's one")
    (_folder(kept) / "reviews" / "round-1" / "behaviour.md").unlink()
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, out
    blocks = factory.landing.land_blocks(out["batch"])
    line = (
        "  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
        "behaviour review passed round 1)"
    )
    assert line in blocks[0].splitlines(), blocks[0]
    assert "Review: behaviour at landing" not in blocks[1], blocks[1]
    by = {c["change"]: c for c in out["batch"]}
    assert by[trimmed.name]["trim"] == 1 and by[kept.name]["trim"] is None, out["batch"]
    monkeypatch.setattr(factory.landing, "trim_round", lambda *a: None)
    code, without = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["signals"] for c in without["batch"]] == [c["signals"] for c in out["batch"]]
    assert without["clear"] == out["clear"], (without["clear"], out["clear"])
    assert "Review: behaviour at landing" not in factory.landing.land_blocks(without["batch"])[0]


# ---------------------------------------------------------------- 660: a nit a patch round fixed

IMPACT_NIT = "src/impact.py:3: carry_impact reads IMPACT_PATH twice. Read it once {code S med}"
TERSE_NIT = "README.md:2: a terse line. Say more {docs S med}"


def _patch_fixes_a_nit(root: Path, capsys, monkeypatch) -> tuple[Path, dict[str, int]]:
    """657's shape: a change at `stage: test` whose security review raised two weighed nits, which
    `carry` numbered in findings.md, and whose patch round 1, on the person's words naming the
    first's `F<n>`, ended `done`. Returns its worktree and each nit's id, by its path."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "a gate")
    tree = _ready(root, "patched", "patched's one")
    folder, num = _folder(tree), tree.name.split("-")[0]
    _nit(folder, "security", IMPACT_NIT, TERSE_NIT)
    assert _run(capsys, factory.cmd_carry, tree, num)[0] == 0
    text = (folder / "findings.md").read_text(encoding="utf-8")
    ids = {path: int(n) for n, path in re.findall(r"^## F(\d+)\..*\n\n(\S+?):", text, re.M)}
    assert set(ids) == {"src/impact.py", "README.md"}, text
    words = f"- [x] R1 (person, patch): fix F{ids['src/impact.py']}, the impact read twice\n"
    (folder / "decisions.md").write_text("# Decisions\n\n" + words, encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    assert _run(capsys, factory.patch_round.cmd_patch, tree, num, "R1")[0] == 0
    (tree / "patched.txt").write_text("read once\n", encoding="utf-8", newline="\n")
    factory.patch_path(folder, 1, "report").write_text(
        "Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8"
    )
    assert _run(capsys, factory.cmd_gate, tree, num, False, False, True)[0] == 0
    out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)[1]
    assert out["next"] == "done" and out["recorded"], out
    return tree, ids


@needs_uv
def test_a_nit_a_done_patch_round_fixed_is_not_filed(tmp_path, capsys, monkeypatch) -> None:
    """660 R12: a weighed nit whose `F<n>` a done patch round's direction names is `fixed`, by
    `PATCH_FIXED_REASON`, with no `file`: not under "Agents' nits to file", not counted, not in
    `entries.md` as the landing writes it; the nit the direction doesn't name is still filed."""
    root = _repo(tmp_path)
    tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
    folder = _folder(tree)
    cfg = factory.load_config(tree)[0]
    found = {i["text"].split(":")[0]: i for i in factory.landing.nit_findings(tree, folder, cfg)}
    fixed = found["src/impact.py"]
    assert (fixed["disposition"], fixed["file"]) == ("fixed", None), fixed
    assert fixed["reason"] == factory.PATCH_FIXED_REASON.format(round=1), fixed
    assert found["README.md"]["file"] is not None, "the nit the words don't name is filed"
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert [n["paths"] for n in entry["nits"]] == [["README.md"]], entry["nits"]
    assert "nits to file: 1" in entry["signals"], entry["signals"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name.split("-")[0], "person")
    assert (code, out["state"]) == (0, "committed"), out
    nits, problems = sdlc.nit_entries(_held(tree))
    assert problems == [] and [n["paths"] for n in nits] == [["README.md"]], nits


@needs_uv
def test_the_landing_s_findings_say_a_patched_nit_is_fixed(tmp_path, capsys, monkeypatch) -> None:
    """660 R14: findings.md as the landing amends it into the change gives the nit a done patch
    round fixed `Disposition: fixed` and its reason, though no landing round was reviewed, its
    `F<n>` ids unchanged."""
    root = _repo(tmp_path)
    tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
    num = tree.name.split("-")[0]
    code, out = _run(capsys, factory.landing.cmd_land, tree, num, "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round reviewed"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, num)
    assert code == 0 and "merge" in out["done"], out
    text = _git(root, "show", f"main~1:.sdlc/work/{tree.name}/findings.md")
    sections = {int(n): body for n, body in re.findall(r"^## F(\d+)\.(.*?)(?=^## |\Z)", text,
                                                       re.M | re.S)}  # fmt: skip
    fixed, filed = sections[ids["src/impact.py"]], sections[ids["README.md"]]
    assert "src/impact.py:3:" in fixed and "Disposition: fixed" in fixed, fixed
    assert f"Reason: {factory.PATCH_FIXED_REASON.format(round=1)}" in fixed, fixed
    assert "README.md:2:" in filed and "Disposition: recorded" in filed, filed
