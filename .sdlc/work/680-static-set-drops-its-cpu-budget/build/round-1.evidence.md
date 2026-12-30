# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3f7cd210-ed4b-4e95-92a8-51aa4239820f
Task: build

### Call 1

Command:
    ls .sdlc/work/680-*/ && cat .sdlc/work/680-*/*.md && git status --short && cat check.sh
Exit: 0
Output:
        # remote held (567). The factory then runs the local command: `round_check`, `check` or
        # `bisect_check`.
        *) exit "$status" ;;
      esac
    fi

    if [ "$local_tests" = true ]; then
      # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
      # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
      # workers as the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with
      # `worksteal`, so a worker that runs out takes queued tests from a busy one. The summary's
      # `skipped` count is expected: the pairs of board states that can't overlap, and the `browser`
      # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
      # each reason.
      uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    fi
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 2

Command:
    cat tests/test_static_gate.py && cat tests/static_gate.py && git grep -n -i "BUDGET_S\|passes_within_its_budget" ; git grep -n -i "budget" -- tests docs AGENTS.md README.md check.sh .sdlc plugins scripts | grep -i static
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:2552:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tests/test_remote_gate.py:1897:        key: product, "budget_scope": scope, "budget_amount": amount,
    tests/test_static_gate.py:3:`static_gate.BUDGET_S`). `tests/test_round_gate.py` checks where `check.sh` runs it."""
    tests/test_static_gate.py:74:def test_the_set_passes_within_its_budget() -> None:
    tests/test_static_gate.py:76:    `BUDGET_S`: a busy machine stretches its wall-clock time, never its CPU (670 R16)."""
    tests/test_static_gate.py:86:    assert cpu < static_gate.BUDGET_S, (cpu, run.stdout)
    .sdlc/work/inbox.md:64:## [2026-12-30-10] [bug] The static set's CPU-budget test fails under load
    .sdlc/work/inbox.md:66:`test_the_set_passes_within_its_budget` asserts the static set's run spends under 5.0 CPU seconds
    AGENTS.md:30:                                             # pytest --static (the budgets and shape tests),
    tests/static_gate.py:3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    tests/static_gate.py:9:and `tests/test_static_gate.py` holds the CPU time of the set's run under `BUDGET_S`.
    tests/static_gate.py:17:    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    tests/static_gate.py:19:    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    tests/static_gate.py:20:    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    tests/static_gate.py:21:    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
    tests/static_gate.py:28:BUDGET_S = 5.0
    tests/test_static_gate.py:3:`static_gate.BUDGET_S`). `tests/test_round_gate.py` checks where `check.sh` runs it."""
    tests/test_static_gate.py:74:def test_the_set_passes_within_its_budget() -> None:
    tests/test_static_gate.py:76:    `BUDGET_S`: a busy machine stretches its wall-clock time, never its CPU (670 R16)."""
    tests/test_static_gate.py:86:    assert cpu < static_gate.BUDGET_S, (cpu, run.stdout)

### Call 3

Command:
    git grep -n -i "670 R16\|CPU seconds\|CPU time\|os.times" -- . ':!.sdlc/work/inbox.md' | head -30
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:221:- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `fa
    docs/REFERENCE.md:3062:each step's `cpu_per_run` its CPU seconds over its runs. Each change's machine is its `Close`
    plugins/factory/README.md:626:  can be. Every measured block appends the cores it used (its CPU seconds over its wall seconds) to
    plugins/factory/README.md:802:  `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: what it used, its children's CPU seconds and
    plugins/factory/scripts/machine_pool.py:309:    """The CPU seconds (user + system) of this process's children that have ended and been
    scripts/retro.py:2160:    `cpu_per_run`, its CPU seconds over its runs, which no machine's size changes (372 R11)."""
    scripts/retro.py:3968:    """A use figure's CPU seconds per run (372 R11), or nothing for one from before it."""
    tests/static_gate.py:9:and `tests/test_static_gate.py` holds the CPU time of the set's run under `BUDGET_S`.
    tests/static_gate.py:26:# The CPU seconds the set's run spends, user and system, its interpreter's start and collection
    tests/test_factory_seed.py:1358:    # Long enough for the shell to write its grandchild's pid first (670 R16).
    tests/test_machine.py:1728:    its step and kind, level, since and until, the wall and CPU seconds of the block, the peak,
    tests/test_retro.py:6241:    stretch (670 R16). It runs in a child process with a timeout, so a regression fails rather
    tests/test_retro.py:8479:    CPU seconds over its runs."""
    tests/test_static_gate.py:75:    """The set's run passes, and the CPU seconds its process spends, user and system, stay under
    tests/test_static_gate.py:76:    `BUDGET_S`: a busy machine stretches its wall-clock time, never its CPU (670 R16)."""
    tests/test_static_gate.py:77:    before = os.times()
    tests/test_static_gate.py:79:    after = os.times()
    tests/test_windows.py:113:        # Set at the first try that found the byte held (670 R16).

### Call 4

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 680 2>&1 | tail -15
Exit: 0
Output:
          "passed": false,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "d96809dfaa5597736b6c9768b57eaaa03650ea2d",
      "problems": [],
      "warnings": []
    }

### Call 5

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py::test_the_set_s_run_passes_and_holds_exactly_the_set 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    E        +    where ('tests/test_skills.py::test_setup_s_skill_stays_under_its_budget', 'tests/test_skills.py::test_tune_s_side_file_stays...est_the_supervisor_s_prose_stays_under_its_budgets', 'tests/test_feature_map.py::test_agents_md_fit

    tests/test_static_gate.py:80: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_static_gate.py::test_the_set_s_run_passes_and_holds_exactly_the_set
    1 failed in 1.83s

### Call 6

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py tests/test_round_gate.py 2>&1 | tail -3; uv run --quiet --group dev ruff check tests/static_gate.py tests/test_static_gate.py && uv run --quiet --group dev ruff format --check tests/static_gate.py tests/test_static_gate.py; uv run --quiet --script scripts/sdlc.py accept 680 2>&1 | grep -E '"passed"' ; git status --short; git diff --stat
Exit: 0
Output:
    ........................................................................ [ 91%]
    .......                                                                  [100%]
    79 passed in 12.33s
    All checks passed!
    2 files already formatted
          "passed": true,
      "passed": true,
     M tests/static_gate.py
     M tests/test_static_gate.py
    ?? .sdlc/work/680-static-set-drops-its-cpu-budget/
     tests/static_gate.py      |  9 +++------
     tests/test_static_gate.py | 20 +++++++-------------
     2 files changed, 10 insertions(+), 19 deletions(-)

### Call 7

Command:
    git grep -n "BUDGET_S\|passes_within_its_budget" -- . ':!.sdlc/work/inbox.md' ':!.sdlc/work/680-*'; echo exit=$?
Exit: 0
Output:
    exit=1

