"""The factory's landing: a batch of ready changes shipped, committed, brought up to date and
closed through `sdlc.py`'s own commands, which `factory.py` runs from its own version beside it.
Here: finding that `sdlc`, the steps run in-process (349), the commit message, a batch end to
end, the step record, the register, a kept change at landing, how a landing was gated, a landing
through a pull request and the issue it files. What the question shows, the checks it runs and
the base it follows each have a file of their own.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    ROOT,
    _folder,
    _recorded,
    git_calls,
    needs_uv,
)
from in_process import REAL_PROCESS_TESTS, InProcessRefused
from land_helpers import (
    BUG,
    CHECKS,
    OWN,
    PRE,
    REGISTER,
    REVIEWED,
    SETTLED_LEDGER,
    TERSE,
    _config,
    _forge,
    _gated,
    _git,
    _hook,
    _land_step,
    _move,
    _named,
    _nit,
    _pass_behaviour,
    _plugin,
    _ready,
    _replies,
    _repo,
    _resnap,
    _run,
    _sets,
    _stack,
    _train,
    _verdict,
    _with_cases,
    factory,
    sdlc,
)
from train_driver import drive_train
from train_helpers import _closes, _three

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


# ---------------------------------------------------------------- finding its own sdlc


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
    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto signals=none")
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
        "Landing signals unrecorded: it landed outside a train.\n\n"
        "Refs #8\nSdlc-Landed: by=person signals=unknown\n"
    )
    assert "Sdlc-Findings" not in message


def _landed_fields(message: str) -> dict:
    """The `Sdlc-Landed` line of `message`, read back as the metrics contract reads it."""
    return sdlc.metrics.parse_trailers(message)["landed"]


@pytest.mark.parametrize(
    "by, entry, joined, field, why",
    [
        ("person", {"signals": ["finding", "checks"]}, False, "finding,checks", None),
        ("person", {"signals": []}, False, "none", None),
        ("auto", None, False, "none", None),
        ("auto", {"signals": None}, True, "none", None),
        ("autopilot", {"signals": ["sensitive"]}, False, "sensitive", None),
        ("autopilot", {"signals": None, "signals_unread": "SIGNALS_NOT_PASSED"}, False, "unknown",
         "SIGNALS_NOT_PASSED"),
        ("person", {"signals": None, "signals_unread": "SIGNALS_NO_RECORD"}, False, "unknown",
         "SIGNALS_NO_RECORD"),
        ("person", None, False, "unknown", "SIGNALS_OUTSIDE"),
        ("person", {"signals": ["src/a.py"]}, False, "unknown", "SIGNALS_UNKNOWN_KIND"),
        ("person", {"signals": None, "signals_unread": "a path: src/a.py"}, False, "unknown",
         "SIGNALS_NO_RECORD"),
    ],
)  # fmt: skip
def test_a_landed_commit_records_the_kinds_that_made_it_ask(
    tmp_path, by, entry, joined, field, why
) -> None:
    """817 R5: `signals=` follows every field the commit writes: the member entry's kinds, `none`
    for `by=auto` (a joined change's included) and `unknown` outside a train or where the entry
    holds no reading, the body then saying why in fixed words; only `SIGNAL_KINDS` words, `none`
    and `unknown` ever go in the field, and never a path."""
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nIt can't.\n",
        encoding="utf-8",
    )
    if entry and (named := entry.get("signals_unread")):
        entry = {**entry, "signals_unread": getattr(factory.landing, named, named)}
    message = factory.landing.land_message(
        tmp_path, folder, by, False, unreviewed=["a.py"], joined=joined, entry=entry
    )
    landed = _landed_fields(message)
    assert landed["signals"] == field and list(landed)[-1] == "signals", landed
    assert message.rstrip().splitlines()[-1].endswith(f"unreviewed=1 signals={field}"), message
    said = factory.landing.SIGNALS_UNREAD_SAID
    if why:
        line = said.format(why=getattr(factory.landing, why))
        assert f"\n\n{line}\n\n" in message, message
        assert message.index("Changed since its last review") < message.index(line)
    else:
        assert "Landing signals unrecorded" not in message, message
    assert "src/a.py" not in message
    if joined:
        assert "Sdlc-Landed: by=auto joined=mid-train unreviewed=1 signals=none" in message


@needs_uv
def test_each_landing_in_a_train_records_its_kinds_through_close(
    tmp_path, capsys, monkeypatch
) -> None:
    """817 R5: a person's train records each change's kinds from its question, `none` for one
    with no signal, a first commit a hook refused writing the same line on its rerun; an
    autopilot train records the loop's own; after each close, `gate=` is the line's last field."""
    root, trees = _three(tmp_path)
    capsys.readouterr()
    names = [t.name for t in trees]
    shown = {n: {"asked": "2027-01-01T10:00:00Z", "lines": [n], "checks_sha": None}
             for n in names[:2]}  # fmt: skip
    shown[names[0]]["kinds"] = ["finding", "checks"]
    shown[names[1]]["kinds"] = []
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    (common / factory.landing.LAND_SHOWN).write_text(json.dumps(
        {"asked": "2027-01-01T10:00:00Z", "batch": names[:2], "changes": shown}
    ), encoding="utf-8")  # fmt: skip
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names[:2], by="person")
    assert (code, out["state"]) == (0, "begun"), out
    reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "commit")[-1]
    assert (reading["next"], reading["change"]) == ("commit", names[0]), reading
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, trees[0], "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, trees[0], "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    first = _git(trees[0], "log", "-1", "--format=%B")
    assert first.rstrip().splitlines()[-1] == "Sdlc-Landed: by=person signals=finding,checks"
    drive_train(factory, root, capsys, strict=True)
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names[2:], by="autopilot",
                     signals=["003=sensitive,open"])  # fmt: skip
    assert (code, out["state"]) == (0, "begun"), out
    drive_train(factory, root, capsys, strict=True)
    landed = {n: _landed_fields(_git(root, "log", "-1", "--format=%B", sha))
              for n, sha in _closes(root).items()}  # fmt: skip
    assert [(landed[n]["by"], landed[n]["signals"]) for n in names] == [
        ("person", "finding,checks"), ("person", "none"), ("autopilot", "sensitive,open"),
    ], landed  # fmt: skip
    assert all(list(fields)[-1] == "gate" for fields in landed.values()), landed
    assert all(list(fields)[-2] == "signals" for fields in landed.values()), landed


# ---------------------------------------------------------------- a batch, end to end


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


# ---------------------------------------------------------------- the landing's step record (133)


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
        "waits": None, "left_out": [], "patched": None,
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
    signal: its preflight empty, its parts none, its conflicts none, its impact minor, and its
    patch rounds' owners read, none (828)."""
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
    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])
    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
    owners = {"owned": {}, "after": {}, "before": {}}
    monkeypatch.setattr(factory.round_edits, "round_owners", lambda root, folder: owners)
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
    it clears it (a kept default: a changed one waits for a build sent it, 760). A patch round
    that stopped is one too, until a later round is done."""
    L = factory.landing
    root, folder = _checked_alone(tmp_path, monkeypatch)
    kept = factory.run_records.KEPT_ANSWER
    (folder / "decisions.md").write_text(
        f"# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: {kept}\n",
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
    already there is replaced, and `_relanded_by_person()`'s `by=` rewrite keeps it, its
    `signals=` written before it (817 R6)."""
    root, folder = _landing_commit(tmp_path)
    mine = {"relanded": True, "signals": ["checks"]}
    state = {"base": "main", "by": "person", "changes": {"001-aa": mine}}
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
    kept = "Sdlc-Landed: by=person impact=minor signals=checks gate=reused"
    assert _landed_line(root) == kept, "kept"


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


def _round(tree: Path, k: int, writes: dict[str, str], end: str = "done") -> None:
    """Patch round `k` on change `tree` at `stage: test`: its ask record as `cmd_patch` writes it,
    every untracked path outside the folder listed, then `writes` written and the round ended
    `end`, its records as `_record_patch_end()` leaves them (733): a person's `done` or `stop`, a
    train's `train-stop` (`stop_train_round()`), or a paired upper round set `aside`
    (`train._set_aside()`, 752)."""
    folder = _folder(tree)
    work = factory.work_rel(tree) + "/"
    there = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []
    text = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    text += "".join(f"UNTRACKED: {p}\n" for p in sorted(there) if not p.startswith(work))
    if end in ("train-stop", "aside"):
        text += "OPENED-BY: train 2026-12-31T00:00Z\n"
    if end == "aside":
        text += "PAIRED-BELOW: 009-low\n"
    ask = factory.patch_path(folder, k, "ask")
    ask.parent.mkdir(parents=True, exist_ok=True)
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")
    for name, said in writes.items():
        (tree / name).write_text(said, encoding="utf-8", newline="\n")
    if end == "train-stop":
        assert factory.patch_round.stop_train_round(tree, folder, "put back") is None
        assert factory.patch_state(tree, folder)["state"] == "stopped"
        return
    if end == "aside":
        out, why = factory.train._set_aside(tree, folder, ["a.txt"])
        assert out is not None, why
        return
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


def _before_round(tree: Path, *strays: str) -> Path:
    """Change `tree` with `scratch.txt` untracked before patch round 1 opened, which the round
    then changed, and each of `strays` untracked and none of the round's: its folder."""
    (tree / "scratch.txt").write_text("mine\n", encoding="utf-8")
    for name in strays:
        (tree / name).write_text("stray\n", encoding="utf-8")
    _round(tree, 1, {"scratch.txt": "mine, by the round\n"})
    return _folder(tree)


@needs_uv
@pytest.mark.parametrize("snapshot", [True, False])
def test_a_first_landing_names_a_file_a_patch_round_changed(tmp_path, capsys, snapshot) -> None:
    """843 R14: at a first landing, a file there before patch round 1 opened that the round
    changed is refused naming the round and the path, with the way that keeps the round's edit
    (`FIRST_BEFORE_WAY`), with or without a snapshot of the build round; the board's plain line
    gives the same way, and neither says `remove`. The landing stages nothing and leaves `stage:
    test`."""
    root = _repo(tmp_path)
    tree = _ready(root, "firsts", "firsts' one")
    folder = _before_round(tree)
    if not snapshot:
        factory.snapshot_path(folder, factory.build_round(folder)).unlink()
    owners = factory.round_edits.round_owners(tree, folder)
    assert owners["before"] == {"scratch.txt": 1}, owners
    flags, why, plain = factory.landing._ship_args(tree, folder, owners)
    said = factory.landing.BEFORE_SAID.format(k=1)
    assert why == f"{said}: scratch.txt: {factory.landing.FIRST_BEFORE_WAY}, then rerun the landing"
    assert plain == factory.landing.FIRST_BEFORE_PLAIN and flags == [], plain
    assert factory.landing.FIRST_BEFORE_WAY in plain, plain
    assert "remove" not in why and "remove" not in plain, (why, plain)
    index = _git(tree, "ls-files", "-s")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"], out["refusals"]) == (1, "refused", [why]), out
    assert _git(tree, "ls-files", "-s") == index, "nothing staged"
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")


@needs_uv
@pytest.mark.parametrize("snapshot", [True, False])
def test_a_first_landing_words_a_round_s_file_and_a_stray_apart(tmp_path, capsys, snapshot) -> None:
    """843 R16: a round's file beside an ordinary stray is one refusal naming each in its own
    words, the stray's today's and first; the plain line gives the round's file R14's way and
    `remove each, or stage it with git add` only for the others."""
    root = _repo(tmp_path)
    tree = _ready(root, "mixed", "mixed' one")
    folder = _before_round(tree, "stray.txt")
    if not snapshot:
        factory.snapshot_path(folder, factory.build_round(folder)).unlink()
    owners = factory.round_edits.round_owners(tree, folder)
    flags, why, plain = factory.landing._ship_args(tree, folder, owners)
    rest = (
        "untracked outside the change's folder, not in the build's snapshot: stray.txt"
        if snapshot
        else "untracked outside the change's folder, with no snapshot of build round 1 to say "
        "whether the build wrote them: stray.txt"
    )
    mine = (f"{factory.landing.BEFORE_SAID.format(k=1)}: scratch.txt: "
            f"{factory.landing.FIRST_BEFORE_WAY}, then rerun the landing")  # fmt: skip
    assert why == f"{rest}; {mine}", why
    assert plain == f"{factory.landing.FIRST_BEFORE_PLAIN}; {factory.landing.OTHERS_UNSNAPPED}"
    first, others = plain.split("; ", 1)
    assert "remove" not in first and "remove each, or stage it with git add" in others, plain
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["refusals"]) == (1, [why]), out


@needs_uv
@pytest.mark.parametrize("first", ["done", "stop", "train-stop", "aside"])
def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
    """733: a file an earlier patch round wrote, done or stopped, a person's round or a train's
    (752), is still the rounds' own though it is untracked as the next round opens: the landing
    commits it. A round set aside wrote it when the tree its aside record names holds it, though
    the set-aside removed it and it was put back by hand."""
    root = _repo(tmp_path)
    tree = _ready(root, "rounds", "rounds' one")
    _round(tree, 1, {"made.txt": "made\n"}, end=first)
    if first == "aside":
        assert not (tree / "made.txt").exists()
        (tree / "made.txt").write_text("made\n", encoding="utf-8")
    _round(tree, 2, {"made.txt": "made again\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:made.txt") == "made again"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
@pytest.mark.parametrize("first", ["stop", "train-stop", "aside"])
def test_a_file_added_after_a_round_ended_unfinished_is_refused(tmp_path, capsys, first) -> None:
    """752: a file added to the worktree after a patch round stopped, a person's or a train's, or
    was set aside, and before the next round opened, is refused by name at the landing once that
    next round is done, in the words used for any other stray; what the stopped round wrote is
    not."""
    root = _repo(tmp_path)
    tree = _ready(root, "later", "later's one")
    _round(tree, 1, {"made.txt": "made\n"}, end=first)
    (tree / "scratch.txt").write_text("mine\n", encoding="utf-8")
    _round(tree, 2, {"patched.txt": "said more\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    said = "untracked outside the change's folder, not in the build's snapshot: scratch.txt"
    assert out["refusals"][0] == said, out


@needs_uv
def test_a_stopped_round_with_no_snapshot_wrote_nothing(tmp_path, capsys) -> None:
    """752: a round that stopped with no snapshot of its own, as one before this change did,
    counts as having written nothing the landing can prove: its file is refused by name. 814 R9:
    its stop record names no tree either, as a round stopped before 752 left it."""
    root = _repo(tmp_path)
    tree = _ready(root, "unsnapped", "unsnapped's one")
    _round(tree, 1, {"made.txt": "made\n"}, end="stop")
    folder = _folder(tree)
    factory.patch_path(folder, 1, "snapshot").unlink()
    stop = factory.patch_path(folder, 1, "stop")
    text = "".join(f"{x}\n" for x in stop.read_text(encoding="utf-8").splitlines()
                   if not x.startswith("STOP-TREE: "))  # fmt: skip
    factory._vouch(tree, folder, stop, text)
    stop.write_text(text, encoding="utf-8", newline="\n")
    _round(tree, 2, {"patched.txt": "said more\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    said = "untracked outside the change's folder, not in the build's snapshot: made.txt"
    assert out["refusals"][0] == said, out


@pytest.mark.parametrize("first", ["stop", "train-stop"])
def test_a_stopped_rounds_snapshot_makes_it_no_done_round(tmp_path, first) -> None:
    """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
    never in `done_patches()`."""
    root = _repo(tmp_path)
    tree = _ready(root, "stopped", "stopped's one")
    folder = _folder(tree)
    _round(tree, 1, {"made.txt": "made\n"}, end=first)
    snap = factory.patch_path(folder, 1, "snapshot")
    assert factory.vouched(tree, folder, snap), snap
    assert "made.txt" in (factory.read_snapshot_file(snap) or {})
    assert factory.patch_state(tree, folder)["state"] == "stopped"
    assert factory.done_patches(tree, folder) == set()


def test_a_stop_with_no_base_branch_is_recorded_alone(tmp_path, monkeypatch) -> None:
    """752: with no base branch to snapshot against, a stop is still recorded, with no snapshot,
    so the landing refuses what the round wrote rather than guesses."""
    root = _repo(tmp_path)
    tree = _ready(root, "baseless", "baseless' one")
    folder = _folder(tree)
    monkeypatch.setattr(factory, "_base", lambda root: None)
    _round(tree, 1, {"made.txt": "made\n"}, end="stop")
    assert factory.patch_state(tree, folder)["state"] == "stopped"
    assert not factory.patch_path(folder, 1, "snapshot").exists()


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


# ---------------------------------------------------------------- 846: a stop counts its rounds


def _stopped_folder(tmp_path: Path, rounds: list[int]) -> tuple[Path, Path]:
    """Change 001 at `stage: test` with an ask record for each of `rounds`, none vouched."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-stopped"
    (folder / "build").mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    for k in rounds:
        factory.patch_path(folder, k, "ask").write_text("BASE-TREE: x\n", encoding="utf-8")
    return root, folder


@pytest.mark.parametrize("step", ["stop", "eject"])
def test_a_stop_records_how_many_patch_rounds_came_before_it(tmp_path, step) -> None:
    """846 R1: a `stop` or an `eject` records `PATCH-ROUNDS: <k>`, the highest round any ask record
    names, vouched or not, and 0 with none; no other step records the line."""
    root, folder = _stopped_folder(tmp_path, [1, 2])
    factory._record_land(root, folder, step, ["red"])
    text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    assert "PATCH-ROUNDS: 2\n" in text, text
    assert factory.run_records.read_land_step(text)["patched"] == 2
    assert factory.run_records.read_land_stop(folder)["patched"] == 2

    root, folder = _stopped_folder(tmp_path / "none", [])
    factory._record_land(root, folder, step, ["red"])
    text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    assert "PATCH-ROUNDS: 0\n" in text, text

    root, folder = _stopped_folder(tmp_path / "checks", [1])
    factory._record_land(root, folder, "checks")
    text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    assert "PATCH-ROUNDS" not in text, text
    assert factory.run_records.read_land_step(text)["patched"] is None


def test_a_stop_from_before_the_count_still_reads(tmp_path) -> None:
    """846 R2: a record in the shape written before `PATCH-ROUNDS:` reads `patched: None`, with the
    `after` and `problems` it read before."""
    folder = tmp_path / "001-old"
    (folder / "runs").mkdir(parents=True)
    old = "STEP: stop\nROUND: 1\nMOVES: 0\nLIMIT: 3\nSINCE: 2026-12-01T00:00:00Z\nAFTER: gate\n"
    (folder / factory.run_records.LAND_STEP).write_text(old + "- PROBLEM: red\n", encoding="utf-8")
    assert factory.run_records.read_land_stop(folder) == {
        "after": "gate", "problems": ["red"], "patched": None,
    }  # fmt: skip
    step = factory.run_records.read_land_step(old)
    assert step["patched"] is None and step["after"] == "gate" and step["problems"] == []
