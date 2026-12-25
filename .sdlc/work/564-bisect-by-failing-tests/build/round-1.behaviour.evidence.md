# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1ace614-18e8-40f8-a0a2-391ca60ce1dd
Task: review

### Call 1

Command:
    cd .sdlc/work/564-bisect-by-failing-tests && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
    123c6b65 Close 562-comment-hides-no-command
    98535657 A comment with an apostrophe hides no command from the read-only list
    7863d7ef File 2026-12-25-7
    0eda92cd File 2026-12-25-6
    b0ff63e0 File 2026-12-25-5

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/564-bisect-by-failing-tests && git status --short | head -30; cat check.sh | head -80; ls tests | grep -i -E 'red|fail'
Exit: 0
Output:
    if [ "$failed" = true ] && uv run --quiet --group dev python tests/failed_gate.py; then
      # Exit 5 (none of the ids here) is a pass under `--failed`: `conftest.py` says so.
      exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed
    fi

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
    # expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
    # without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    failed_gate.py
    test_failed_gate.py

### Call 3

Command:
    d=$(mktemp -d) && cat > $d/rec.md <<'E'
    GATE: FAIL

    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh
    Scope: full
    Exit: 1

    Last 80 lines of its output:

        FAILED tests/test_failed_gate.py::test_nonexistent_zzz - assert 0
        ==== 1 failed, 5 passed in 1.2s ====
    E
    SDLC_RED_GATE=$d/rec.md SDLC_RED_ATTEMPT=1 SDLC_CPUS=2 timeout 600 ./check.sh --failed; echo exit=$?
    SDLC_CPUS=2 ./check.sh --bogus; echo exit=$?
    SDLC_RED_GATE=/nonexistent uv run --quiet --group dev python tests/failed_gate.py; echo exit=$?
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_train.py -k "bisect or failed or covers" 2>&1 | tail -5
Exit: 0
Output:
    check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names
    bringing up nodes...
    bringing up nodes...


    no tests ran in 105.24s (0:01:45)
    exit=0
    usage: ./check.sh [--round | --rest | --failed]
    exit=2
    check.sh --failed: running the whole check: no SDLC_RED_ATTEMPT names an attempt
    exit=1
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 15.97s

### Call 4

Command:
    grep -n 'bisect_check' .sdlc/config.toml; grep -c 'SDLC_RED_GATE' docs/REFERENCE.md; grep -c 'Scope: bisect' docs/REFERENCE.md; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -cF '(step `bisect`, `Scope: bisect`), whose pass lands nothing'; grep -c 'more gates, until' plugins/factory/skills/land/SKILL.md; for f in plugins/factory/README.md .sdlc/SDLC.md docs/CONTRIBUTING.md plugins/factory/scripts/train.py plugins/factory/skills/land/SKILL.md; do grep -cE 'bisect_check|--failed' $f; done; grep -B3 '^bisect_check' .sdlc/config.toml
Exit: 0
Output:
    18:bisect_check = "./check.sh --failed"
    1
    1
    1
    0
    2
    2
    3
    6
    1
    # A bisected prefix of a landing train whose tip's `check` was red: the tests that failed there,
    # when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    # settles the bisect: the tip, and whatever lands, is still gated by `check`.
    bisect_check = "./check.sh --failed"

