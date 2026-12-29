"""646: `pytest --static` keeps exactly `static_gate.STATIC`, the static tests `./check.sh` runs
first; the set stays static (no test in it takes a fixture) and small (its run within
`static_gate.BUDGET_S`). `tests/test_round_gate.py` checks where `check.sh` runs it."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import static_gate

ROOT = Path(__file__).resolve().parents[1]


def _pytest(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """A real pytest run here with `args`, in a process of its own, with no xdist, `env` over
    the caller's."""
    left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
    base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip


# A plugin that adds one id to the set before collection, as a renamed or fixture-taking test
# would come to be named there.
PLANT = """import sys

sys.path.insert(0, {tests!r})
import static_gate

static_gate.STATIC = (*static_gate.STATIC, {planted!r})
"""


@pytest.mark.parametrize(
    "planted",
    [
        "tests/test_skills.py::test_no_such_test_here",
        "tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing",
    ],
    ids=["missing", "takes-tmp_path"],
)
def test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test(
    tmp_path: Path, planted: str
) -> None:
    """`--static` itself refuses, as a usage error naming the id, a set holding an id nothing
    collects or a test that takes `tmp_path`."""
    (tmp_path / "plant_static.py").write_text(
        PLANT.format(tests=str(ROOT / "tests"), planted=planted), encoding="utf-8", newline="\n"
    )
    pythonpath = os.pathsep.join(p for p in (str(tmp_path), os.environ.get("PYTHONPATH")) if p)
    run = _pytest(
        "-p", "plant_static", "--static", "--collect-only", env={"PYTHONPATH": pythonpath}
    )
    assert run.returncode == 4, run.stdout + run.stderr
    assert planted in run.stderr, run.stderr


def test_static_collects_exactly_the_set() -> None:
    """`--static` keeps every id `STATIC` names, and nothing else."""
    run = _pytest("--static", "--collect-only")
    assert run.returncode == 0, run.stdout + run.stderr
    collected = [line for line in run.stdout.splitlines() if "::" in line]
    assert sorted(collected) == sorted(static_gate.STATIC), run.stdout


def test_the_set_passes_within_its_budget() -> None:
    """The set's run passes, and the CPU seconds its process spends, user and system, stay under
    `BUDGET_S`: a busy machine stretches its wall-clock time, never its CPU (670 R16)."""
    before = os.times()
    run = _pytest("--static")
    after = os.times()
    assert run.returncode == 0, run.stdout + run.stderr
    [took] = re.findall(r"(\d+) passed(?:, \d+ deselected)? in ([\d.]+)s", run.stdout)
    assert int(took[0]) == len(static_gate.STATIC), run.stdout
    cpu = (
        after.children_user - before.children_user + after.children_system - before.children_system
    )
    assert cpu < static_gate.BUDGET_S, (cpu, run.stdout)


@pytest.mark.parametrize("other", ["--round", "--rest", "--failed"])
def test_static_with_another_selection_is_a_usage_error(other: str) -> None:
    """`--static` picks its own tests: never beside `--round`, `--rest` or `--failed`."""
    run = _pytest("--static", other, "--collect-only")
    assert run.returncode == 4, run.stdout + run.stderr
    assert "--static" in run.stderr, run.stderr


def _item(nodeid: str, function) -> SimpleNamespace:
    """A stand-in collected test."""
    return SimpleNamespace(nodeid=nodeid, function=function)


def test_offenders_names_a_test_that_takes_a_fixture() -> None:
    """A test in the set taking `tmp_path`, or any fixture, is named; one taking none isn't."""

    def planted(tmp_path):
        pass

    def scratch(git_repo, monkeypatch):
        pass

    def plain():
        pass

    items = [_item("a::planted", planted), _item("a::scratch", scratch), _item("a::plain", plain)]
    assert static_gate.offenders(items) == ["a::planted", "a::scratch"]


def test_missing_names_an_id_nothing_collected() -> None:
    """An id in `STATIC` no collected test has is named, so a renamed test can't leave the set."""
    items = [_item(i, None) for i in static_gate.STATIC[1:]]
    assert static_gate.missing(items) == [static_gate.STATIC[0]]
    assert static_gate.missing([*items, _item(static_gate.STATIC[0], None)]) == []
