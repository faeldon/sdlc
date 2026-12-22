# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 70d98634-aa84-4487-9089-ef0765b66c32
Task: review

### Call 1

Command:
    d=.sdlc/work/529-check-timeout-says-so; ls -R $d; cat $d/intent.md $d/spec.md $d/checks.md $d/decisions.md; cat $d/reviews/round-1/behaviour.md; cat $d/build/round-2.gate.md; git log --oneline main..HEAD; git diff main...HEAD --stat; git status --short
Exit: 0
Output:
    closes: [528]
    fixes: [2026-12-22-18]
    ---

    # 529 — An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out

    ## Problem

    Every acceptance check runs under one fixed limit, `CHECK_TIMEOUT = 300` in `scripts/sdlc.py`
    (`cmd_accept()`, through `_communicate_whole()`), the same in every host repo, with no setting a
    host can raise. A check that runs longer is stopped and recorded exactly as a check that found a
    fault: its result has `exit: null` and `passed: false`, and the only trace of the limit is a last
    output line, `timed out after 300s`. Everything downstream reads only the verdict:

    - `factory.py accept` and `precheck` write `Verdict: FAIL` into the change's
      `build/land-accept.md`, the same line a failing check gets.
    - A stacked train, reading that verdict through `_accept_state()` in
      `plugins/factory/scripts/landing.py`, ejects the change with "its acceptance checks failed on the
    ...
    </persisted-output>

### Call 2

Command:
    git diff HEAD -- tests/test_land.py; cat .sdlc/work/529-check-timeout-says-so/build/round-2.md; ls /tmp/beh529.8ibf60; cat /tmp/beh529.8ibf60/e2e.sh
Exit: 0
Output:
    set -u
    W=<path-to-clone>/.claude/worktrees/529-check-timeout-says-so
    R=/tmp/beh529.8ibf60/repo
    rm -rf "$R"; mkdir -p "$R/.sdlc/work/001-slow"; cd "$R"
    git init -q -b main; git config user.email t@example.com; git config user.name t
    printf '[checks]\ntimeout = 2\n' > .sdlc/config.toml
    printf -- '---\nid: 001\nslug: slow\ntier: 1\nstage: build\n---\n\n# 001 — Slow\n' > .sdlc/work/001-slow/intent.md
    git add -A; git commit -qm init
    printf '# Checks\n\n## Over the default\n\n```sh\nsleep 4\n```\n\n## Own limit raised\n\nTimeout: 10\n\n```sh\nsleep 3\n```\n\n## Plain failure\n\n```sh\necho timed out after 2s; exit 1\n```\n' > .sdlc/work/001-slow/checks.md
    S="uv run --quiet --script $W/scripts/sdlc.py"
    echo "--- checks"; $S checks 001; echo "exit $?"
    echo "--- accept mixed"; $S accept 001; echo "exit $?"
    printf '# Checks\n\n## Over the default\n\n```sh\nsleep 4\n```\n' > .sdlc/work/001-slow/checks.md
    echo "--- accept only timeout"; $S accept 001; echo "exit $?"
    echo "--- uncommitted config is ignored"; printf '[checks]\ntimeout = 30\n' > .sdlc/config.toml; $S checks 001; echo "exit $?"
    echo "--- bad value"; printf '[checks]\ntimeout = 0\n' > .sdlc/config.toml; $S config | grep -i -B1 -A1 'timeout'
    git checkout -q .sdlc/config.toml
    echo "--- bad line"; printf '# Checks\n\n## Bad\n\nTimeout: 1801\n\n```sh\ntrue\n```\n\n## Twice\n\nTimeout: 5\nTimeout: 6\n\n```sh\ntrue\n```\n' > .sdlc/work/001-slow/checks.md
    $S checks 001; echo "exit $?"
    $S accept 001; echo "exit $?"

### Call 3

Command:
    git diff HEAD -- plugins/factory/skills/build/SKILL.md plugins/factory/README.md templates/checks.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/skills/land/resume.md; cat .sdlc/work/529-check-timeout-says-so/build/round-2.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 01c0d94184dee643fa43033fc7562f565b9ede84
    Changed: 4e5fa604ac0d1eb9771effca9c2c1228478bb0432d96c4a045e380df8ab783d1
    Build: 93183e220ef62a9c
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 405.8
    Waited: 135.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea

### Call 4

Command:
    git diff HEAD -- docs/REFERENCE.md
Exit: 0
Output:
    +problem in the file, and the limit is never off. `checks`, `accept` and `preflight` give each
    +check's `timeout` and whether its own line set it (`timeout_set`). A check past its limit is
    +stopped with everything it started and is never a pass, but it isn't a failure either: `accept`
    +marks it `timed_out`, and the whole run too when nothing but timeouts kept it from passing. The
    +factory's record, `build/land-accept.md`, then says `Verdict: FAIL` with a `Timed out: <name>
    +(<n>s)` line under it, and a train that meets one as stacked stops, asking you to run it again or
    +raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
     commit the change's own work sits on: its merge base with the base branch, or, while a landing
     train has it stacked, the commit below its own, which the factory passes as
     `accept --base <commit>` (refused unless it is an ancestor of `HEAD`). With no base found the
    @@ -2225,7 +2239,8 @@ the distinct red gates over a prefix of more than one change, which a train must
     once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
     `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
     `per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
    -person ran (at the landing's Step 3, or behind a train's `accept` stop), each a stop for the
    +person ran (at the landing's Step 3, behind a train's `accept` stop, or after a check that ran out
    +of time as stacked), each a stop for the
     person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
     build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
     `By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its

### Call 5

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take tests/test_land.py::test_sdlc_is_run_under_the_time_it_is_given tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 44.41s

### Call 6

Command:
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 0
Output:
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1
    {
      "change": "001-slow",
      "checks": [],
      "passed": false,
      "timed_out": false,
      "base": "548a474a0dd901437054abf7ac873b97da66c2e7",
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1

