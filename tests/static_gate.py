"""646: the static tests `./check.sh` runs first, `pytest --static` (`conftest.py`).

Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
shape and the term scan. They take about 1.5 s, and each has failed a landing's tip gate after a
rebase past it, learnt only after the whole suite or the remote's shards. So `check.sh`, in every
form but `--rest` and `--failed` with named ids, runs them after ruff and before any pytest run or
remote gate, and a red there ends the check. They stay static and small: `offenders()` refuses a
test in the set that takes a fixture (`tmp_path`, a scratch repo's, anything that runs a process),
and `tests/test_static_gate.py` holds the CPU time of the set's run under `BUDGET_S`.
"""

from __future__ import annotations

import inspect

STATIC: tuple[str, ...] = (
    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    "tests/test_skills.py::test_tune_s_side_file_stays_short",
    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
    "tests/test_feature_map.py::test_agents_md_fits_100_columns",
    "tests/test_feature_map.py::test_agents_md_architecture_stays_a_map",
    "tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden",
)
# The CPU seconds the set's run spends, user and system, its interpreter's start and collection
# included.
BUDGET_S = 5.0


def files() -> set[str]:
    """The test files the set's ids are in."""
    return {i.split("::", 1)[0] for i in STATIC}


def keep(items: list) -> tuple[list, list]:
    """`items` split into those in `STATIC` and the rest, each in its order."""
    named = set(STATIC)
    kept = [i for i in items if i.nodeid in named]
    return kept, [i for i in items if i.nodeid not in named]


def missing(items: list) -> list[str]:
    """The ids in `STATIC` no collected item has."""
    have = {i.nodeid for i in items}
    return [i for i in STATIC if i not in have]


def offenders(items: list) -> list[str]:
    """The ids of `items` whose test function takes an argument: a fixture, or a parameter."""
    return [i.nodeid for i in items if inspect.signature(i.function).parameters]
