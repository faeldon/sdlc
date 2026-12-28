"""445: a factory build round's gate, `./check.sh --round`, leaves out the `tmp_path` tests of the
files `round_gate.TRIGGERS` names unless the round's changed paths (`SDLC_CHANGED`) hold one of
that file's triggers. `./check.sh` run plainly, and every gate but a build round's, runs them all.
"""

from __future__ import annotations

import ast
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import round_gate

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "tests"
# Where a loaded script's own modules live, by the name the tests give the script.
SCRIPT_DIRS = {"sdlc": ROOT / "scripts", "factory": ROOT / "plugins" / "factory" / "scripts"}


def _item(path: str, *fixtures: str) -> SimpleNamespace:
    """A stand-in collected test: its file and the fixtures it takes."""
    return SimpleNamespace(path=ROOT / path, fixturenames=list(fixtures), name=path)


def test_left_out_with_no_changed_paths_given_is_nothing() -> None:
    """Outcome 2: with no `SDLC_CHANGED` at all, nothing is left out."""
    assert round_gate.left_out(None) == []


def test_left_out_is_every_file_none_of_whose_triggers_changed() -> None:
    """Outcome 2: a round touching none of the triggers leaves out every file's tests, and a
    trigger brings back its own file's tests and no other's."""
    every = sorted(round_gate.TRIGGERS)
    assert every == ["tests/test_land.py", "tests/test_retro.py", "tests/test_train.py"]
    assert round_gate.left_out("README.md\ndocs/CONTRIBUTING.md") == every
    assert round_gate.left_out("") == every, "a round that changed nothing"
    assert round_gate.left_out("README.md\nscripts/retro.py") == [
        "tests/test_land.py",
        "tests/test_train.py",
    ]
    assert round_gate.left_out("tests/test_retro.py") == [
        "tests/test_land.py",
        "tests/test_train.py",
    ]
    for shared in (
        "plugins/factory/scripts/landing.py",
        "tests/in_process.py",
        "tests/train_driver.py",
    ):
        assert round_gate.left_out(shared) == ["tests/test_retro.py"], shared
    assert round_gate.left_out("tests/test_train.py") == [
        "tests/test_land.py",
        "tests/test_retro.py",
    ]
    assert round_gate.left_out("tests/test_land.py") == [
        "tests/test_retro.py",
        "tests/test_train.py",
    ]


def test_left_out_matches_whole_paths_only() -> None:
    """A path that only holds a trigger's name is no trigger: `SDLC_CHANGED` is one path a line."""
    every = sorted(round_gate.TRIGGERS)
    assert round_gate.left_out("other/scripts/retro.py\nscripts/retro.py.bak") == every


def test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file() -> None:
    """Outcome 2: only a left-out file's tests that take `tmp_path` go; its other tests, and
    every other file's, stay, in their order."""
    items = [
        _item("tests/test_train.py", "tmp_path", "capsys"),
        _item("tests/test_train.py", "capsys"),
        _item("tests/test_retro.py", "monkeypatch", "tmp_path"),
        _item("tests/test_sdlc.py", "tmp_path"),
        _item("tests/test_land.py", "tmp_path"),
    ]
    kept, dropped = round_gate.deselect(items, "plugins/factory/scripts/landing.py", ROOT)
    assert [i.name for i in kept] == [
        "tests/test_train.py",
        "tests/test_train.py",
        "tests/test_sdlc.py",
        "tests/test_land.py",
    ]
    assert dropped == [items[2]]
    kept, dropped = round_gate.deselect(items, "README.md", ROOT)
    assert dropped == [items[0], items[2], items[4]]
    assert kept == [items[1], items[3]]
    assert round_gate.deselect(items, None, ROOT) == (items, [])


def _collected(*args: str, changed: str | None) -> set[str]:
    """The test ids a real `pytest --co` of `tests/test_retro.py` collects, given `args` and
    `SDLC_CHANGED` set to `changed` (unset for None), in a process of its own. pytest's exit 5,
    nothing collected, is an empty set: `--rest` collects nothing from this file when the round
    kept all of it."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    env.pop("SDLC_CHANGED", None)
    if changed is not None:
        env["SDLC_CHANGED"] = changed
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", *args,
         "tests/test_retro.py"],
        cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip
    assert run.returncode in (0, 5), run.stdout[-500:] + run.stderr[-500:]
    return {line for line in run.stdout.splitlines() if "::" in line}


def test_a_round_collects_a_files_tests_only_when_its_trigger_changed() -> None:
    """Outcome 5, end to end: `pytest --round` with no trigger in `SDLC_CHANGED` leaves out
    `test_retro.py`'s `tmp_path` tests and keeps the rest; with `scripts/retro.py` there it
    collects every one. Outcome 4: without `--round`, `SDLC_CHANGED` changes nothing."""
    every = _collected(changed="README.md")
    assert every == _collected("--round", changed="scripts/retro.py")
    assert every == _collected("--round", changed=None)
    narrowed = _collected("--round", changed="README.md")
    assert narrowed < every and narrowed, "some left out, some kept"
    tree = ast.parse((TESTS / "test_retro.py").read_text(encoding="utf-8"))
    takes = {
        n.name
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and "tmp_path" in [a.arg for a in n.args.args]
    }
    named = {t: t.split("::")[1].split("[")[0] for t in every}
    assert {t for t in every if named[t] in takes} <= every - narrowed, "each tmp_path test goes"
    assert not [t for t in narrowed if named[t] in takes], "and no kept test takes tmp_path"


@pytest.mark.parametrize(
    "changed", [None, "README.md", "scripts/retro.py", "README.md\ntests/test_retro.py"]
)
def test_rest_and_round_split_the_suite(changed) -> None:
    """484 R8: for any `SDLC_CHANGED`, `pytest --rest` collects exactly what `--round` leaves out:
    the two never overlap, and together they are the whole of what a plain run collects."""
    every = _collected(changed=changed)
    kept = _collected("--round", changed=changed)
    rest = _collected("--rest", changed=changed)
    assert not kept & rest, kept & rest
    assert kept | rest == every


def test_rest_with_nothing_left_out_exits_0() -> None:
    """484 R8: under `--rest`, when the round left nothing out, nothing runs and pytest exits 0,
    never 5; with something left out, an empty run is still pytest's own exit."""
    triggers = "\n".join(sorted({p for ts in round_gate.TRIGGERS.values() for p in ts}))
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rest",
         "tests/test_retro.py"],
        cwd=ROOT, env={**env, "SDLC_CHANGED": triggers}, capture_output=True, text=True,
        encoding="utf-8",
    )  # fmt: skip
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rest", "-k",
         "no_test_has_this_name", "tests/test_retro.py"],
        cwd=ROOT, env={**env, "SDLC_CHANGED": "README.md"}, capture_output=True, text=True,
        encoding="utf-8",
    )  # fmt: skip
    assert run.returncode == 5, "pytest's own exit, with something left out"


def test_check_rest_runs_pytest_alone(tmp_path: Path) -> None:
    """484 R8: `./check.sh --rest` runs one step, pytest told `--rest`: ruff, the format check and
    the validates already passed on the same tree in the round."""
    run, steps = _scratch_run(tmp_path, "--rest")
    assert run.returncode == 0, run.stderr
    assert len(steps) == 1 and " pytest " in steps[0] and "--rest" in steps[0], steps


@pytest.mark.parametrize(
    "args",
    [
        ["--rounds"],
        ["--remote", "--round"],
        ["--remote", "--failed"],
        ["--failed", "--remote", "--remote"],
        ["--remote", "--remote"],
        ["--remote", ""],
        ["--rest", "--remote"],
        ["--round", "--rest"],
        ["--round", "--remote", "--remote"],
        ["--round", ""],
        ["--round--remote"],
        ["--fail"],
        ["--failed", "--round"],
        ["--failed", "tests"],
    ],
    ids=lambda args: " ".join(args) or "empty",
)
def test_check_refuses_an_unknown_argument(tmp_path: Path, args: list[str]) -> None:
    """`./check.sh` knows `--round`, `--rest`, `--failed` (564 R13), `--round --remote` (565 R1),
    and `--remote` and `--failed --remote` (572 R10) alone: anything else is refused with the
    usage line before a step runs, so a mistyped flag never passes for a gate."""
    run, steps = _scratch_run(tmp_path, *args)
    assert run.returncode == 2 and "usage" in run.stderr, run
    assert "--failed" in run.stderr and "--remote" in run.stderr, "the usage line names them"
    assert "| --remote |" in run.stderr and "--failed [--remote]" in run.stderr, run.stderr
    assert steps == [], "no step ran"


# 466: a stand-in `uv` that logs each step's arguments and the temp folder Python gives under the
# environment the step got, the root pytest's `tmp_path_factory` numbers its folders under; and a
# stand-in `claude` that logs its arguments (502 R13). Each exits 3, once logged, when its
# arguments match the shell pattern in `STUB_FAIL`: a red step. The `uv` running the remote round
# gate's helper exits `STUB_EXIT`, 0 unless set (565 R2).
STUB_UV = """#!/bin/sh
case "$*" in *"python tests/failed_gate.py") exec "$STUB_PYTHON" tests/failed_gate.py ;; esac
temp=$("$STUB_PYTHON" -c 'import tempfile; print(tempfile.gettempdir())')
printf 'uv %s|%s\\n' "$*" "$temp" >> "$STUB_LOG"
case "$*" in $STUB_FAIL) exit 3 ;; esac
case "$*" in *remote_gate.py*) exit "${STUB_EXIT:-0}" ;; esac
"""
STUB_CLAUDE = """#!/bin/sh
printf 'claude %s|\\n' "$*" >> "$STUB_LOG"
case "$*" in $STUB_FAIL) exit 3 ;; esac
"""


def _scratch_run(
    tmp_path: Path, *args: str, **env: str
) -> tuple[subprocess.CompletedProcess, list[str]]:
    """`check.sh`, copied into `tmp_path`, run with `args`, with stand-in `uv` and `claude` on
    `PATH` and `env` over the caller's TMPDIR, `tmp_path / "sys"`, and over no `SDLC_CPUS` of the
    caller's; with the steps the stand-ins logged, in order."""
    gate, stubs, system = tmp_path / "gate", tmp_path / "bin", tmp_path / "sys"
    for folder in (gate / "tests", stubs, system):
        folder.mkdir(parents=True)
    for name in ("check.sh", "tests/failed_gate.py"):
        (gate / name).write_text((ROOT / name).read_text(encoding="utf-8"), newline="\n")
    for name, body in (("uv", STUB_UV), ("claude", STUB_CLAUDE)):
        (stubs / name).write_text(body, newline="\n")
        (stubs / name).chmod(0o755)
    log = tmp_path / "steps.log"
    left = ("SDLC_SCRATCH", "TMPDIR", "SDLC_CPUS", "STUB_FAIL", "STUB_EXIT")
    left += ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT")
    base = {k: v for k, v in os.environ.items() if k not in left}
    base |= {"PATH": f"{stubs}{os.pathsep}{os.environ['PATH']}", "TMPDIR": str(system)}
    base |= {"STUB_PYTHON": sys.executable, "STUB_LOG": str(log)}
    run = subprocess.run(
        ["bash", str(gate / "check.sh"), *args], env=base | env,
        capture_output=True, text=True, encoding="utf-8", timeout=60,
    )  # fmt: skip
    return run, log.read_text(encoding="utf-8").splitlines() if log.exists() else []


def _pytest_temp(steps: list[str]) -> Path:
    """The temp folder the logged suite step ran under."""
    [line] = [s for s in steps if " pytest " in s and "--static" not in s]
    return Path(line.rsplit("|", 1)[1]).resolve()


UV = "uv run --quiet --group dev "
# 502 R13: every step a plain `./check.sh` runs, in order, as the stand-ins log them.
STEPS = [
    f"{UV}ruff check .",
    f"{UV}ruff format --check .",
    f"{UV}pytest -q -p no:cacheprovider --static",
    f"{UV}pytest -q -n auto --dist worksteal",
    "claude plugin validate --strict .",
    "claude plugin validate --strict plugins/factory",
]


STATIC, SUITE = STEPS[2], STEPS[3]


def _steps(steps: list[str]) -> list[str]:
    """The logged steps without the temp folder each `uv` step logs after `|`."""
    return [s.rsplit("|", 1)[0] for s in steps]


def test_check_runs_every_step_in_order(tmp_path: Path) -> None:
    """502 R13: a plain `./check.sh` runs all six steps, in order, the static tests (646) after the
    format check and before the suite, pytest across every core with `worksteal` and never
    `--round`, and exits 0 when each passes."""
    run, steps = _scratch_run(tmp_path)
    assert run.returncode == 0, run
    assert _steps(steps) == STEPS


def test_check_gives_pytest_the_share(tmp_path: Path) -> None:
    """237 R13, 387: told a gate's share in `SDLC_CPUS`, the pytest step runs that many workers,
    still with `worksteal`; every other step is as a plain run's."""
    run, steps = _scratch_run(tmp_path, SDLC_CPUS="3")
    assert run.returncode == 0, run
    shared = f"{UV}pytest -q -n 3 --dist worksteal"
    assert _steps(steps) == [shared if s == SUITE else s for s in STEPS]


def test_check_round_reaches_pytest_alone(tmp_path: Path) -> None:
    """445: `./check.sh --round` runs the same six steps, `--round` added to the suite's alone."""
    run, steps = _scratch_run(tmp_path, "--round")
    assert run.returncode == 0, run
    assert _steps(steps) == [f"{s} --round" if s == SUITE else s for s in STEPS]


HELPER = f"{UV}python tests/remote_gate.py run"
VALIDATES = STEPS[4:]


def test_check_remote_passes_with_the_validates_alone(tmp_path: Path) -> None:
    """565 R2: when the remote gate passed, `./check.sh --round --remote` runs the helper and then
    the two validates, in order, and no ruff or pytest step but the static tests first (646)."""
    run, steps = _scratch_run(tmp_path, "--round", "--remote", STUB_EXIT="0")
    assert run.returncode == 0, run
    assert _steps(steps) == [STATIC, HELPER, *VALIDATES]


@pytest.mark.parametrize("code", ["1", "3", "143"])
def test_check_remote_red_runs_nothing_else(tmp_path: Path, code: str) -> None:
    """565 R2: a red remote gate, or a helper ended any other way but 75, fails the gate and
    runs nothing after it."""
    run, steps = _scratch_run(tmp_path, "--round", "--remote", STUB_EXIT=code)
    assert run.returncode != 0, run
    assert _steps(steps) == [STATIC, HELPER]


def test_check_remote_hands_75_back(tmp_path: Path) -> None:
    """567 R12: when the remote couldn't run (75), `./check.sh --round --remote` exits 75 with no
    step after the helper: the factory runs `round_check` here on a gate's share, and a person
    `./check.sh --round`, never the suite inside the remote's one slot."""
    run, steps = _scratch_run(tmp_path, "--round", "--remote", STUB_EXIT="75", SDLC_CPUS="3")
    assert run.returncode == 75, run
    assert _steps(steps) == [STATIC, HELPER]


FULL_HELPER = f"{HELPER} --full"
FAILED_HELPER = f"{HELPER} --failed"


def test_check_full_remote_passes_with_the_validates_alone(tmp_path: Path) -> None:
    """572 R10: `./check.sh --remote`, a landing's whole gate run remotely, runs `run --full` and,
    when it passed, the two validates alone."""
    run, steps = _scratch_run(tmp_path, "--remote", STUB_EXIT="0")
    assert run.returncode == 0, run
    assert _steps(steps) == [STATIC, FULL_HELPER, *VALIDATES]


@pytest.mark.parametrize("code", ["1", "3", "143"])
def test_check_full_remote_red_runs_nothing_else(tmp_path: Path, code: str) -> None:
    """572 R10: a red `run --full`, or one ended any other way but 75, fails the gate with nothing
    after it."""
    run, steps = _scratch_run(tmp_path, "--remote", STUB_EXIT=code)
    assert run.returncode == int(code), run
    assert _steps(steps) == [STATIC, FULL_HELPER]


def test_check_full_remote_hands_75_back(tmp_path: Path) -> None:
    """572 R10: when the remote couldn't run, `./check.sh --remote` exits 75 with nothing after
    the helper: the factory runs `check` here on a gate's share."""
    run, steps = _scratch_run(tmp_path, "--remote", STUB_EXIT="75")
    assert run.returncode == 75, run
    assert _steps(steps) == [STATIC, FULL_HELPER]


@pytest.mark.parametrize("code", ["0", "1", "75"])
def test_check_failed_remote_with_ids_runs_the_helper_alone(tmp_path: Path, code: str) -> None:
    """572 R10: `./check.sh --failed --remote` asks `failed_gate.py` first; when it names ids,
    `run --failed` runs and its exit is the gate's, 75 included, with no other step, as
    `--failed` with ids runs pytest alone."""
    env = _red_gate(tmp_path, _failed_tail(NAMED))
    run, steps = _scratch_run(tmp_path, "--failed", "--remote", STUB_EXIT=code, **env)
    assert run.returncode == int(code), run
    assert _steps(steps) == [FAILED_HELPER], steps
    assert "pytest alone" in run.stderr, run.stderr


@pytest.mark.parametrize("code", ["0", "75"])
def test_check_failed_remote_without_ids_runs_the_full_remote(tmp_path: Path, code: str) -> None:
    """572 R10: when `failed_gate.py` names no ids, `./check.sh --failed --remote` runs every step
    a plain `./check.sh --remote` does: `run --full`, then the validates on its pass; its 75
    handed back."""
    run, steps = _scratch_run(tmp_path, "--failed", "--remote", STUB_EXIT=code)
    assert run.returncode == int(code), run
    full = [STATIC, FULL_HELPER]
    assert _steps(steps) == ([*full, *VALIDATES] if code == "0" else full)
    assert "running the whole check" in run.stderr, run.stderr


@pytest.mark.parametrize(
    ("fail", "at"),
    [
        ("*ruff check*", 0),
        ("*format --check*", 1),
        ("*--static", 2),
        ("*worksteal", 3),
        ("*validate --strict .", 4),
        ("*validate --strict plugins/factory", 5),
    ],
    ids=["ruff", "format", "static", "pytest", "validate", "validate-factory"],
)
def test_check_stops_at_a_red_step(tmp_path: Path, fail: str, at: int) -> None:
    """502 R13: a step that fails fails the gate and runs nothing after it, whichever step it is,
    so a green finish means every step ran and passed."""
    run, steps = _scratch_run(tmp_path, STUB_FAIL=fail)
    assert run.returncode != 0, run
    assert _steps(steps) == STEPS[: at + 1], steps


def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    """466: with `SDLC_SCRATCH` naming a folder, the pytest step's temp files go under it, as
    pytest's own numbered folders, so gates side by side never share one."""
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    run, steps = _scratch_run(tmp_path, SDLC_SCRATCH=str(scratch))
    assert run.returncode == 0, run
    assert _pytest_temp(steps) == scratch.resolve()


def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    """466: unset or empty, `SDLC_SCRATCH` changes nothing: the pytest step runs under the
    caller's own temp folder."""
    for name, env in (("unset", {}), ("empty", {"SDLC_SCRATCH": ""})):
        run, steps = _scratch_run(tmp_path / name, **env)
        assert run.returncode == 0, run
        assert _pytest_temp(steps) == (tmp_path / name / "sys").resolve()


def test_check_refuses_an_sdlc_scratch_that_is_no_folder(tmp_path: Path) -> None:
    """466: an `SDLC_SCRATCH` that isn't a writable folder is refused before any step runs,
    naming the variable and the path, never run somewhere else unseen."""
    a_file = tmp_path / "a-file"
    a_file.write_text("", newline="\n")
    for bad in (tmp_path / "missing", a_file):
        run, steps = _scratch_run(tmp_path / f"run-{bad.name}", SDLC_SCRATCH=str(bad))
        assert run.returncode == 2, run
        assert "SDLC_SCRATCH" in run.stderr and str(bad) in run.stderr, run.stderr
        assert steps == [], "no step ran"


@pytest.mark.parametrize(
    ("args", "here", "helper"),
    [
        (["--round", "--remote"], "./check.sh --round.", HELPER),
        (["--remote"], "./check.sh.", FULL_HELPER),
        (["--failed", "--remote"], "./check.sh --failed.", FULL_HELPER),
    ],
    ids=["round", "full", "failed"],
)
def test_check_remote_hands_a_red_static_step_back(
    tmp_path: Path, args: list[str], here: str, helper: str
) -> None:
    """646: under `--remote`, the static tests run before the remote; a red there never starts
    it and exits 75 with the line a remote that couldn't run prints, naming the local gate, so no
    gate record names a remote that never ran. Its pass starts the remote."""
    run, steps = _scratch_run(tmp_path / "red", *args, STUB_FAIL="*--static")
    assert run.returncode == 75, run
    assert _steps(steps) == [STATIC], steps
    said = "The remote gate couldn't run: the static tests are red here"
    assert said in run.stdout and f"The gate to run here: {here}" in run.stdout, run.stdout
    run, steps = _scratch_run(tmp_path / "green", *args)
    assert run.returncode == 0, run
    assert _steps(steps)[:2] == [STATIC, helper], steps


# 564: a red landing gate's record, as `factory.py gate` writes one, for `--failed` to read.
NAMED = ["tests/test_failed_gate.py::test_the_attempt_named_is_the_one_read",
         "tests/test_failed_gate.py::test_a_decorated_summary_with_a_duration_reads"]  # fmt: skip


def _red_gate(tmp_path: Path, tail: list[str]) -> dict[str, str]:
    """`SDLC_RED_GATE` and `SDLC_RED_ATTEMPT` naming attempt 2 of a record in `tmp_path` whose
    attempt 2's output ends with `tail`, attempt 1's with an unrelated failure."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    sections = []
    for k, lines in ((1, ["FAILED tests/t.py::other", "1 failed in 1.0s"]), (2, tail)):
        body = "".join(f"    {line}\n" for line in lines)
        sections.append(
            f"## Attempt {k}\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n\n"
            f"Last 80 lines of its output:\n\n{body}"
        )
    path = tmp_path / "land-1.gate.md"
    path.write_text("GATE: FAIL\n\n" + "\n".join(sections), encoding="utf-8", newline="\n")
    return {"SDLC_RED_GATE": str(path), "SDLC_RED_ATTEMPT": "2"}


def _failed_tail(ids: list[str], failed: int | None = None) -> list[str]:
    """pytest's tail for a run in which `ids` failed, its count `failed` (their number unless
    given)."""
    lines = [f"FAILED {i} - assert False" for i in ids]
    return [*lines, f"{len(ids) if failed is None else failed} failed, 9 passed in 2.00s"]


def test_check_failed_runs_pytest_alone_on_a_nameable_record(tmp_path: Path) -> None:
    """564 R11: told a record whose failed ids it can name, `./check.sh --failed` runs one step,
    pytest told `--failed`, and says so on one line."""
    run, steps = _scratch_run(tmp_path, "--failed", **_red_gate(tmp_path, _failed_tail(NAMED)))
    assert run.returncode == 0, run
    assert _steps(steps) == [f"{UV}pytest -q -n auto --dist worksteal --failed"], steps
    assert "pytest alone" in run.stderr and "2 test ids" in run.stderr, run.stderr


@pytest.mark.parametrize("case", ["unset", "no-file", "no-attempt", "ruff", "fewer", "an-error"])
def test_check_failed_runs_every_step_otherwise(tmp_path: Path, case: str) -> None:
    """564 R11: a record it can't name runs every step a plain `./check.sh` runs, pytest never
    told `--failed`: no record told, a file or attempt that can't be read, a failure outside
    pytest, fewer ids than pytest's count, or an error in its summary."""
    tails = {"ruff": ["src/x.py:1:1: F401 unused", "Found 1 error."],
             "fewer": _failed_tail(NAMED[:1], failed=2),
             "an-error": [*_failed_tail(NAMED[:1])[:-1], "1 failed, 1 error in 2.00s"]}  # fmt: skip
    env = _red_gate(tmp_path / "record", tails.get(case, _failed_tail(NAMED)))
    if case == "unset":
        env = {}
    elif case == "no-file":
        env["SDLC_RED_GATE"] = str(tmp_path / "gone.md")
    elif case == "no-attempt":
        env["SDLC_RED_ATTEMPT"] = "3"
    run, steps = _scratch_run(tmp_path / "run", "--failed", **env)
    assert run.returncode == 0, run
    assert _steps(steps) == STEPS, steps
    assert run.stderr.count("check.sh --failed: running the whole check: ") == 1, run.stderr


def _pytest(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """A real pytest run of `tests/test_failed_gate.py` with `args`, in a process of its own, the
    red gate's variables only as `env` gives them."""
    left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
    base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args,
         "tests/test_failed_gate.py"],
        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip


def test_failed_collects_only_the_ids_the_record_names(tmp_path: Path) -> None:
    """564 R12: under `--failed`, the collected tests are exactly those the red record names, the
    rest deselected; with a record it can't name, every test is collected."""
    run = _pytest("--co", "--failed", env=_red_gate(tmp_path, _failed_tail(NAMED)))
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
    assert [x for x in run.stdout.splitlines() if "::" in x] == NAMED, run.stdout
    every = _pytest("--co", env=_red_gate(tmp_path, _failed_tail(NAMED)))
    unnamed = _pytest("--co", "--failed", env=_red_gate(tmp_path / "x", ["2 passed in 1.0s"]))
    assert unnamed.stdout.count("::") == every.stdout.count("::") > len(NAMED), unnamed.stdout


def test_failed_with_none_of_its_ids_here_passes(tmp_path: Path) -> None:
    """564 R12: ids that don't exist at this prefix collect nothing, and pytest's exit 5 is a pass
    under `--failed` alone; with the record it can't name, an empty run is still exit 5."""
    gone = ["tests/test_failed_gate.py::test_not_written_yet"]
    run = _pytest("--failed", env=_red_gate(tmp_path, _failed_tail(gone)))
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
    run = _pytest("--failed", "-k", "no_test_has_this_name",
                  env=_red_gate(tmp_path / "x", ["2 passed in 1.0s"]))  # fmt: skip
    assert run.returncode == 5, "nothing filtered by the record: pytest's own exit"
    run = _pytest("-k", "no_test_has_this_name", env=_red_gate(tmp_path, _failed_tail(gone)))
    assert run.returncode == 5, "without --failed, no tolerance"


def test_failed_ids_come_from_sdlc_failed_ids_when_set(tmp_path: Path) -> None:
    """572 R12: with `SDLC_FAILED_IDS` set, as a remote bisect's runner sets it, `--failed` keeps
    those ids alone, over any red record; ids none of which is here collect nothing and pass;
    set but empty, it names none, so every test runs."""
    ids = {"SDLC_FAILED_IDS": "\n".join(NAMED)}
    other = _red_gate(tmp_path, _failed_tail(["tests/test_failed_gate.py::test_gone"]))
    run = _pytest("--co", "--failed", env=ids | other)
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-500:]
    assert [x for x in run.stdout.splitlines() if "::" in x] == NAMED, run.stdout
    gone = _pytest("--failed", env={"SDLC_FAILED_IDS": "tests/test_failed_gate.py::test_gone"})
    assert gone.returncode == 0, "none of its ids here: a pass under --failed"
    every = _pytest("--co")
    empty = _pytest("--co", "--failed", env={"SDLC_FAILED_IDS": ""})
    assert empty.stdout.count("::") == every.stdout.count("::") > len(NAMED), empty.stdout


@pytest.mark.parametrize("other", ["--round", "--rest"])
def test_failed_with_round_or_rest_is_a_usage_error(tmp_path: Path, other: str) -> None:
    """564 R12: `--failed` narrows a landing's bisect; with `--round` or `--rest` it is refused."""
    run = _pytest("--co", "--failed", other, env=_red_gate(tmp_path, _failed_tail(NAMED)))
    assert run.returncode == 4 and "--failed" in run.stderr, run.stdout[-300:] + run.stderr[-300:]


def test_every_trigger_path_exists() -> None:
    """Outcome 3: the map names no path that no longer exists, so a moved file can't leave its
    tests out for good."""
    named = {*round_gate.TRIGGERS, *round_gate.UNTRIGGERED}
    named |= {p for paths in round_gate.TRIGGERS.values() for p in paths}
    assert sorted(p for p in named if not (ROOT / p).is_file()) == []
    for path, paths in round_gate.TRIGGERS.items():
        assert path in paths, f"{path} brings its own tests back"
    # 500 R11: a round that touches the train brings back the train's and the landing's tests.
    for path in ("tests/test_train.py", "tests/test_land.py"):
        assert "plugins/factory/scripts/train.py" in round_gate.TRIGGERS[path], path


def _local(name: str, tests: Path) -> Path | None:
    """The test helper module `name` imports, when it is one of `tests`."""
    found = tests / f"{name}.py"
    return found if found.is_file() else None


def _paths_named(node: ast.AST) -> list[str]:
    """The string parts of a `/` chain (`ROOT / "scripts" / "sdlc.py"`), joined."""
    parts: list[str] = []
    while isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        if isinstance(node.right, ast.Constant) and isinstance(node.right.value, str):
            parts.insert(0, node.right.value)
        node = node.left
    return ["/".join(parts)] if parts else []


def loads(path: Path, follow: tuple[str, ...] = (), tests: Path = TESTS) -> set[str]:
    """The repo's Python files `path` imports or loads, by its repo path: each test helper it
    imports from `tests/`, each `.py` it names by a `/` chain from the repo root, and each module
    of a loaded script it reaches as `sdlc.<module>` or `factory.<module>`; and the same of each
    helper in `follow`, the file's triggers. A helper it never follows is shared code, and what
    that helper loads is shared with it."""
    found: set[str] = set()
    todo, done = [path], set()
    while todo:
        here = todo.pop()
        if here in done:
            continue
        done.add(here)
        tree = ast.parse(here.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                names = [node.module]
            for name in names:
                helper = _local(name, tests)
                if helper:
                    rel = f"tests/{helper.name}"
                    found.add(rel)
                    if rel in follow:
                        todo.append(helper)
            if isinstance(node, ast.BinOp):
                for joined in _paths_named(node):
                    if joined.endswith(".py") and (ROOT / joined).is_file():
                        found.add(joined)
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id in SCRIPT_DIRS
                and (SCRIPT_DIRS[node.value.id] / f"{node.attr}.py").is_file()
            ):
                found.add(
                    (SCRIPT_DIRS[node.value.id] / f"{node.attr}.py").relative_to(ROOT).as_posix()
                )
    return found


def test_every_load_of_a_left_out_file_is_named() -> None:
    """Outcome 3: whatever repo code a left-out file's tests import or load is either one of its
    triggers or named in `UNTRIGGERED` with its reason, so a new dependency is a choice made here,
    never a change that slips past a round."""
    unnamed = {
        path: sorted(
            p
            for p in loads(ROOT / path, triggers)
            if p not in triggers and p not in round_gate.UNTRIGGERED
        )
        for path, triggers in round_gate.TRIGGERS.items()
    }
    assert unnamed == {path: [] for path in round_gate.TRIGGERS}
    assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")


def test_the_load_scan_can_fail(tmp_path) -> None:
    """The scan above finds each kind of load: a helper imported from `tests/` (and what a
    followed one imports, never an unfollowed one's), a script named by its path, and a script's
    module reached by attribute."""
    (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")
    (tmp_path / "helper_b.py").write_text("sdlc.metrics\n", encoding="utf-8")
    sample = tmp_path / "test_sample.py"
    sample.write_text(
        "import helper_a\n"
        'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\n'
        "def test_x():\n"
        "    sdlc.closing.cmd_close\n",
        encoding="utf-8",
    )
    assert loads(sample, ("tests/helper_a.py",), tmp_path) == {
        "tests/helper_a.py",
        "tests/helper_b.py",
        "plugins/factory/scripts/factory.py",
        "scripts/closing.py",
        "plugins/factory/scripts/parking.py",
    }
    assert "scripts/metrics.py" in loads(
        sample, ("tests/helper_a.py", "tests/helper_b.py"), tmp_path
    )
