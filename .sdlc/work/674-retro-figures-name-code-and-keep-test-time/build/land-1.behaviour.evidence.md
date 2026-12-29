# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6ae381ca-7c24-44f4-9a89-88590d6488ea
Task: land-review

### Call 1

Command:
    D=.sdlc/work/674-retro-figures-name-code-and-keep-test-time && ls $D $D/build; cat $D/intent.md; cat $D/checks.md; git diff 8bc19c1b3bd30117693a34c12414442241773226...HEAD --stat; cat $D/build/round-*.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
     55 files changed, 6338 insertions(+), 91 deletions(-)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 62101bf695aa800b1d9d24810a7f9319a9996ce9
    Untracked: 3
    Changed: 62e86fce8ae0bc50f8ab8530c89701e4c7f5b3f3539cd707d467fe4b2d67b1cd
    Build: 9ef911584f31c597
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 344.7s, ended 2026-12-29T14:47:17Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    D=.sdlc/work/674-retro-figures-name-code-and-keep-test-time && cat $D/spec.md | sed -n 1,125p; cat $D/reviews/round-1/behaviour.md; cat $D/build/land-1.gate.md | head -15; git status --short | head
Exit: 0
Stages: 0 0
Output:
    updated: 2026-12-29
    ---

    # 674 — The retrospective's figures name code and keep test time · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    The change has two parts that share no file. Part B (R1–R13) is the plugin's, for any host. Part A (R14–R23) is this repo's own measuring. The plan can split them into two changes, part A first, without rewording any requirement.

    **Part B: the plugin, for any host**

    1. R1. `indicators.hotspots()` takes the path's `kind` (a function, as `totals()` takes it) and returns `{"code": [...], "tests": [...], "docs": [...]}`. Each list is its own ranking: by changes, then lines changed, then path, as today. Eac
    2. R2. `indicators.co_change()` takes `kind` and returns `{"code", "tests", "docs", "mixed"}`. A pair goes under the kind both its files share, or under `mixed` when they differ. Each list is ranked as today and holds at most `top` rows. `l
    ...
    </persisted-output>

### Call 3

Command:
    D=.sdlc/work/674-retro-figures-name-code-and-keep-test-time && cat $D/reviews/round-1/behaviour.md; cat $D/build/land-1.gate.md | head -15; git status --short | head; sed -n 14,60p $D/spec.md | cut -c1-600
Exit: 0
Stages: 0 0
Output:
    16. R16. The plugin leaves the suite's own process wrapping working and never changes a run's outcome. It installs its wrapper in `pytest_configure`, after `tests/conftest.py` has loaded, around whatever `Popen.__init__` is then, and sets `
    17. R17. Under xdist each worker writes its own tally. `uv run --group dev python tests/suite_tally.py build`, run by hand, works as `tests/impact_map.py build` does: it clones the main checkout into a temp folder at the tip of the base bra
    18. R18. No gate loads the plugin in this change: `check.sh`, `.github/workflows/`, `tests/remote_gate.py` and `tests/conftest.py` name neither `suite_tally` nor `SUITE_TALLY_DIR`. Check: `checks.md` § *No gate loads the tally*.
    19. R19. `uv run --quiet --script .sdlc/suite-cost.py times` prints the kept `suite-junit.xml` alone and exits 0 while `suite-record.json` is at most `MAX_AGE` (two days) old. A missing, unreadable or older record prints nothing on stdout,
    20. R20. `uv run --quiet --script .sdlc/suite-cost.py processes` prints the record's rows as JSON Lines: `{"name", "value", "unit": "test processes"}` for the top units by count, the `tests/` row and each stand-in's row. It never runs the s
    21. R21. `.sdlc/suite-cost.py` and `tests/suite_tally.py` agree on file names and `MAX_AGE`. Each keeps its own copy, pinned by a test in `tests/test_suite_cost.py`. Both join `SCRIPTS` in `tests/test_windows.py` and pass its rules: no top-
    22. R22. `.sdlc/config.toml`'s `retro.test_times` is `["uv run --quiet --script .sdlc/suite-cost.py times"]`, and `retro.indicators` gains `"uv run --quiet --script .sdlc/suite-cost.py processes"` as its third command. The comments say the
    23. R23. `docs/CONTRIBUTING.md`, beside the impact map's rebuild under *The gate*, says how and when to build the suite record, that it runs the whole suite once outside any gate, and that it counts only processes the test's own process sta

    ## Design

    **Per-kind lists (R1–R3).** `hotspots()` and `co_change()` keep their counting loops. Ranking runs once per kind over the same counters, so the cost is the same as today. `kind` is the function `_architecture()` already builds with `_kind(c

    **Test figures per file (R4–R5).** `junit_files()` is pure and reads only the case dicts `junit_times()` returns. Grouping falls back to `classname` verbatim and never derives a path, so a host whose runner writes no `file` gets rows named

    **How the figures reach the committed report (R6–R9).** `retro-commit` builds the report under the main lock and must run no host command but `retro.indicators`. So the report can't run `retro.test_times`, and it gets the figures `retro` al

    **Reading the table back (R7).** `_last_rows()` gains `tests`, read by `indicators.report_rows(text, TESTS_HEAD, (0,), 1)`, the same reader the indicator and scorecard tables use. Row names are fixed words plus a file cell escaped by `indic

    **The template (R7, R10, R11).** `## Tests` sits after `## Indicators`, since both are figures the host's commands produce and the next retrospective reads back. `TEMPLATE_READS` is unchanged. An override without `{{tests}}` shows no sectio

### Call 4

Command:
    uv run --quiet --script .sdlc/suite-cost.py times; echo "exit $?"; uv run --quiet --script .sdlc/suite-cost.py processes; echo "exit $?"; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_suite_cost.py tests/test_indicators.py 2>&1 | tail -5; grep -rlE 'suite_tally|SUITE_TALLY_DIR' check.sh tests/remote_gate.py tests/conftest.py .github/workflows | wc -l; grep -c "suite-cost" .sdlc/config.toml; git diff 8bc19c1b3bd30117693a34c12414442241773226...HEAD --stat -- scripts templates | tail -3
Exit: 0
Stages: 0 0
Output:
    no suite record at <path-to-clone>/.git/suite-record.json: run `tests/suite_tally.py build`
    exit 1
    no suite record at <path-to-clone>/.git/suite-record.json: run `tests/suite_tally.py build`
    exit 1
    bringing up nodes...

    ........................................................................ [ 62%]
    ...........................................                              [100%]
    115 passed in 22.98s
           0
    3
     scripts/retro.py      | 173 ++++++++++++++++++++++++++++++++++++++++++++++----
     templates/retro.md    |  13 ++--
     3 files changed, 234 insertions(+), 44 deletions(-)

### Call 5

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_retro.py -k "tests or times or hotspot or architecture" 2>&1 | tail -5; sed -n 180,195p docs/CONTRIBUTING.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 6

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_retro.py -k "tests or times or hotspot or architecture" 2>&1 | tail -5; sed -n 180,195p docs/CONTRIBUTING.md
Exit: 0
Output:
    ........................................................................ [ 76%]
    ........................................................................ [ 91%]
    .........................................                                [100%]
    473 passed in 191.32s (0:03:11)
    then yours.
    The retrospective reads the suite's times and what each code unit costs it from the suite record
    (674), not from a run of its own, which ran past its 600 seconds. Build the record by hand within
    two days before a retrospective, with the base branch current and no gate running, from any
    checkout: `uv run --group dev python tests/suite_tally.py build`. Like the map's build, it clones
    the base branch's tip into a temp folder and runs the whole suite there once, outside any gate,
    with `tests/suite_tally.py` as a plugin and a JUnit report, then writes `suite-junit.xml` and
    `suite-record.json` into the git common dir; a red suite writes nothing. The record counts each
    process a test's own process starts, by the code unit that started it, and each start of the fake
    `gh` and `claude`; it counts nothing a script run as a real child starts. `.sdlc/suite-cost.py`
    reads both for `retro.test_times` and `retro.indicators`, and fails while the record is missing or
    more than two days old (`MAX_AGE`). No gate loads the plugin.
    A bisected prefix of a landing train whose tip's gate was red runs `./check.sh --failed`, this
    repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    error and exactly `N` distinct `FAILED` ids, or, from a remote gate, the remote's own

