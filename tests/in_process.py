"""The landing's child processes run in the test's own process (349): `factory._sdlc()`'s
`sdlc.py` call and the train loop's steps (`train._run_one()`, `train._run_group()`), each
through the same `main()` the child would run, under the argv, working directory and environment
the child would get, and everything put back after.

It takes the test file's loaded `factory` and `sdlc` modules as arguments, as `train_driver.py`
does, and loads no script itself: `factory.py` never imports `sdlc.py`, and only a test bridges
the two. The train's test files (`tests/test_close_lock.py`, `test_train.py`, `test_train_gate.py`,
`test_train_loop.py`, `test_train_marshal.py`, `test_train_patch.py` and `test_train_resolve.py`),
the landing's (`test_land.py`, `test_land_question.py`, `test_land_checks.py` and
`test_land_base.py`), `test_factory_seed.py` and `test_factory_spike.py` turn it on for every test
but the boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child
processes and proves the boundary the rest stand in for; a few tests elsewhere turn it on for
themselves alone, and `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to
stand in for (670).
Not a test module: imported by name.
"""

from __future__ import annotations

import io
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

# The tests that keep real child processes, each proving a process boundary the in-process mode
# stands in for, in whichever test file: the one list of them. Each carries
# `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named` holds the markers in every
# test file naming the marker and this list to each other.
REAL_PROCESS_TESTS = frozenset(
    {
        "test_train_loop.py::test_train_run_records_each_step",
        "test_train_loop.py::test_train_run_starts_a_rounds_reviewers_together",
        "test_train_marshal.py::test_a_pairs_build_group_starts_both_builders_together",
        "test_train_loop.py::test_train_run_cancels_between_steps",
        "test_train_loop.py::test_a_killed_train_run_resumes",
        "test_train_loop.py::test_a_train_run_killed_at_its_gate_resumes",
        "test_train_loop.py::test_a_killed_train_run_resumes_on_windows",
        "test_train_patch.py::test_a_killed_round_resumes_from_its_records",
        "test_close_lock.py::test_a_close_that_hands_off_runs_under_the_parents_hold",
        "test_close_lock.py::test_the_parent_lets_go_when_the_child_says_so",
        "test_close_lock.py::test_a_child_that_never_says_so_is_held_until_it_exits",
        "test_close_lock.py::test_a_parent_that_fails_while_waiting_stops_the_child",
        "test_close_lock.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit",
        "test_train_loop.py::test_a_read_after_a_child_is_gits",
        "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
        "test_land_base.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory",
        "test_land_base.py::test_resolve_needs_onto_or_continue",
        "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
        "test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several",
        "test_factory_seed.py::test_open_seed_writes_the_approved_intent",
        "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record",
        "test_factory_spike.py::test_spike_runs_only_git_and_sdlc",
        "test_factory_spike.py::test_spike_runs_through_the_cli",
    }
)

# The module-level caches a fresh process starts empty, emptied before each call: `(module,
# name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).
RESET = (
    ("sdlc", "_TRUNKS"),
    ("sdlc", "_BASE_NAMES"),
    ("sdlc", "_COMMON_DIRS"),
    ("sdlc", "_TRACKERS"),
    ("sdlc", "_BASE_CONFIGS"),
    ("factory", "_COMMON_DIRS"),
    ("factory", "_MAIN_CHECKOUTS"),
    ("factory", "_BASE_FILES"),
    ("retro", "_READERS"),
)
# The module-level names bound to an empty value that are no cache, each with its reason;
# `test_every_module_cache_is_reset_or_named` fails on any other.
EXEMPT = {
    "COMMANDS": "filled at import, by each `@command`",
    "LOOP_MARKERS": "put back after each call, as the call found it",
    "BUSY_HELD": "emptied for each call, as a child starts holding no lock, and put back after",
    # Two scripts' memos by one name (609): each call starts with none, as a process does.
    "_GIT_MEMO": "factory.py's: a step starts with none and leaves the parent's emptied; "
    "sdlc.py's: none outside `git_memo()`, which only retro.py's calls open and which sets it "
    "back to none on the way out, an exception included",
    "_LOCK_DEPTH": "checked: a call is refused while it shows `_main_lock()` held",
    "RETIRED_KEYS": "a constant table no code writes",
    "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
    "_LAST_READING": "rewritten by `_read_memory()` with each reading, before any reader takes it",
    "factory": "a binding, set to `factory.py`'s globals as the module loads",
    "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
    # `board.py`'s caches: `sdlc.py` binds no `board`, and loads it afresh for each `board` call
    # (`_load_board()`), so each call starts them empty (605).
    "_HISTORY": "board.py's, loaded afresh by each `board` call",
    "_PULLS": "board.py's, loaded afresh by each `board` call",
    "_PULLS_READING": "board.py's, loaded afresh by each `board` call",
    "_ISSUES": "board.py's, loaded afresh by each `board` call",
}

_DEPTH = [0]
_REAL_POPEN = subprocess.Popen
SCRIPTS = frozenset({"sdlc.py", "factory.py"})
# Either script's file name as a word of a shell command: alone, or ending a path.
_NAMES_SCRIPT = re.compile(r"""(?:^|[\s"'/\\])(?:sdlc|factory)\.py(?=$|[\s"';&|)])""")


class InProcessRefused(AssertionError):
    """An in-process call met state a real child would never share: the test fails, naming it."""


def inside() -> bool:
    """Whether an in-process call is under way: `git_calls()` counts none of its git calls."""
    return _DEPTH[0] > 0


def _script_argv(args) -> bool:
    """Whether `args` starts `sdlc.py` or `factory.py`, runs `uv` with `--script`, or is an
    `sh -c` whose command names either script (673). Git's own argv may name either file as a
    path it reads, so git is never one."""
    argv = [args] if isinstance(args, (str, bytes, os.PathLike)) else list(args)
    names = [Path(os.fsdecode(a)).name for a in argv]
    if not names or Path(names[0]).stem == "git":
        return False
    texts = [os.fsdecode(a) for a in argv]
    uv = Path(names[0]).stem == "uv" and "--script" in texts
    sh = Path(names[0]).stem == "sh" and texts[1:2] == ["-c"] and len(texts) > 2
    return uv or any(n in SCRIPTS for n in names) or (sh and bool(_NAMES_SCRIPT.search(texts[2])))


class _Guarded(_REAL_POPEN):
    """`subprocess.Popen`, refusing a script process outside the boundary set (R7): `run`,
    `check_output` and `Popen` itself all start through it."""

    def __init__(self, args, *rest, **kwargs) -> None:
        if _script_argv(args):
            raise InProcessRefused(
                f"a script process outside the boundary set: {args!r}; run it in-process, or "
                "mark the test real_processes and add it to REAL_PROCESS_TESTS"
            )
        super().__init__(args, *rest, **kwargs)


def _bound(factory, sdlc, name: str):
    if name == "factory":
        return factory
    return sdlc if name == "sdlc" else getattr(sdlc, name, None)


@contextmanager
def _as_a_child(factory, sdlc, argv: list[str], cwd: Path, env: dict[str, str], step: bool):
    """The process state a child would start with, for the `with` block: `sys.argv`, the working
    directory, `os.environ` (cleared and refilled from `env`), an empty stdin, stdout and stderr
    captured into the two `io.StringIO`s it yields, `factory.LOOP_MARKERS` and `BUSY_HELD` empty,
    the caches a fresh process starts empty (`RESET`) emptied. Refused while `_main_lock()` is
    held: a child would not share it. A `factory.py` step starts with no memo, so its own
    `main()` opens a fresh one, and leaves the parent's memo, the same object, emptied, as the
    process boundary leaves it (385 R6). All put back in a `finally`, an exception included,
    which propagates."""
    depth = sdlc.closing._lock_depth()
    if any(depth.values()):
        held = ", ".join(k for k, v in depth.items() if v)
        raise InProcessRefused(f"an in-process call under a held _main_lock() ({held})")
    memo = factory._GIT_MEMO
    for module, name in RESET:
        found = _bound(factory, sdlc, module)
        if found is not None and hasattr(found, name):
            getattr(found, name).clear()
    saved = (list(sys.argv), os.getcwd(), dict(os.environ), sys.stdin, sys.stdout, sys.stderr)
    markers = dict(factory.LOOP_MARKERS)
    busy = dict(factory.BUSY_HELD)
    held_before = dict(depth)
    out, err = io.StringIO(), io.StringIO()
    _DEPTH[0] += 1
    try:
        if step:
            factory._GIT_MEMO = None
        sys.argv = list(argv)
        os.chdir(cwd)
        os.environ.clear()
        os.environ.update(env)
        sys.stdin, sys.stdout, sys.stderr = io.StringIO(""), out, err
        factory.LOOP_MARKERS.clear()
        factory.BUSY_HELD.clear()
        yield out, err
    finally:
        _DEPTH[0] -= 1
        sys.argv = saved[0]
        os.chdir(saved[1])
        os.environ.clear()
        os.environ.update(saved[2])
        sys.stdin, sys.stdout, sys.stderr = saved[3:]
        factory.LOOP_MARKERS.clear()
        factory.LOOP_MARKERS.update(markers)
        factory.BUSY_HELD.clear()
        factory.BUSY_HELD.update(busy)
        depth.clear()
        depth.update(held_before)
        if step:
            if memo is not None:
                memo.clear()
            factory._GIT_MEMO = memo


def _exit(main) -> int:
    """`main()`'s exit as a process's: its return, or a `SystemExit`'s code (argparse's `error`
    exits 2), a message as its code being exit 1 with the message on stderr."""
    try:
        code = main()
    except SystemExit as e:
        code = e.code
    if code is None:
        return 0
    if isinstance(code, int):
        return code
    print(code, file=sys.stderr)
    return 1


def run_main(factory, sdlc, main, argv: list[str], cwd: Path, env: dict[str, str]):
    """`main` (`sdlc.main` or `factory.main`) run as a child started with `argv`, in `cwd`, under
    `env` would run, for a caller with no `_sdlc()` call to stand in for: `(exit, stdout,
    stderr)`, as `subprocess.run` gives them (670 R6)."""
    with _as_a_child(factory, sdlc, list(argv), cwd, env, step=False) as (out, err):
        code = _exit(main)
    return code, out.getvalue(), err.getvalue()


def _json(text: str) -> dict | None:
    try:
        data = json.loads(text)
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def sdlc_stand_in(factory, sdlc):
    """`factory._sdlc()` run in-process: `sdlc.main()` of the loaded module, which must be the
    file `factory.sdlc_path()` names (R2), under the env the real call gives its child (R1)."""
    real = factory._sdlc

    def _sdlc(
        args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None,
        timeout: int | None = None,
    ):  # fmt: skip
        path, why = factory.sdlc_path()
        if path is None:
            return 1, None, why or ""
        loaded = Path(sdlc.__file__).resolve()
        if Path(path).resolve() != loaded:
            return (
                1,
                None,
                (
                    f"in-process sdlc.py refused: sdlc_path() names {path}, the loaded module is "
                    f"{loaded}"
                ),
            )
        factory._git_forget()
        env = {k: v for k, v in factory.host_env().items() if k not in factory.UNSET_FOR_SDLC}
        if pinned:
            env[factory.OWN_SCRIPT_ENV] = "factory"
        if cpus is not None:
            env[factory.SDLC_CPUS] = str(cpus)
        with _as_a_child(factory, sdlc, [str(path), *args], cwd, env, step=False) as (out, err):
            code = _exit(sdlc.main)
        return code, _json(out.getvalue()), out.getvalue() + err.getvalue()

    _sdlc.__wrapped__ = real
    return _sdlc


def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
    env = factory.train._run_env(main)
    script = str(factory.FACTORY_SCRIPT)
    with _as_a_child(factory, sdlc, [script, *argv], cwd, env, step=True) as (out, err):
        code = _exit(factory.main)
    return code, out.getvalue(), err.getvalue()


def step_stand_ins(factory, sdlc):
    """`train._run_one()` and `train._run_group()` run in-process, through `factory.main()`
    under `train._run_env(main)`, in the loop's own shapes (R3). A group's members run one
    after another: the working directory and the streams are the process's own."""

    def _run_one(main: Path, argv: list[str], cwd: Path):
        code, out, err = _step(factory, sdlc, main, argv, cwd)
        return code, _json(out), err or out

    def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        results = []
        for argv, cwd in group:
            code, out, err = _step(factory, sdlc, main, argv, cwd)
            results.append({"argv": argv, "code": code, "said": err, "out": _json(out)})
        return results

    return _run_one, _run_group


def in_process(monkeypatch, factory, sdlc) -> None:
    """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
    script process started from this process (R7)."""
    monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
    run_one, run_group = step_stand_ins(factory, sdlc)
    monkeypatch.setattr(factory.train, "_run_one", run_one)
    monkeypatch.setattr(factory.train, "_run_group", run_group)
    monkeypatch.setattr(subprocess, "Popen", _Guarded)
