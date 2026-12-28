# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 06b01072-e609-4412-afc8-d1f505d083ec
Task: review

### Call 1

Command:
    cd .sdlc/work/646-check-runs-static-tests-first && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
    script, as the round gate's tests check `check.sh`). Update `check.sh`'s header comment.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 9819f1a926c07569eaa45d167e386b1931e8c9ba
    Untracked: 2
    Changed: 471511382f5c66d1e6ae54423ad22be20adeb890805918b6e8c209435edd817d
    Build: afd77b6cc546e771
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 368.0s, ended 2026-12-28T02:01:28Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first && git status --short && git diff --stat HEAD~1 2>/dev/null | tail -15; cat check.sh; cat .sdlc/work/646-*/build/round-1.md | head -60
Exit: 0
Stages: 0 0
Output:
    ## Decisions

    - DECISION: [default: spec] A red static step under `--remote` exits 75 with the remote's own "couldn't run" wording, naming the local gate to run. Going ahead with that unless told otherwise.
      - OPTION: exit 75 with the remote's line — no factory change; no `Remote:` line for a run that never started; costs about 2 s more and one `Fallback:` line that wasn't an outage
      - OPTION: a new exit code the factory reads — no fallback is recorded; touches the factory's gate code for one repo's need
      - WHY: I checked whether retro or the board would miscount these fallbacks. No code in `scripts/` reads `Fallback:` lines; only `factory.py` writes them. The factory's overhead measurement (`remote_overhead()`) ignores a 75, so this skews
    - DECISION: [default: scope] Leave `test_a_full_run_s_shards_hold_the_whole_suite` out of the set, as the intent recommends, since it has only failed on the runner (576). Going ahead unless told otherwise.
      - OPTION: leave it out — the set stays limited to what can fail here
      - OPTION: add it — one more test in the set, which passes here anyway
      - WHY: a local static step can't catch a failure that only happens on the runner

    - UNTESTABLE: none

    ## Evidence

    - Before conftest learned `--static`, `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py` gave 2 failed, 5 passed: the collect and budget tests. The usage-error tests only became meaningful after the change,
    - `pytest -q -p no:cacheprovider --static` gave 8 passed in 1.57 s, after limiting collection to the three files (2.32–3.59 s before that).
    - `pytest -q -n 4 tests/test_round_gate.py tests/test_static_gate.py tests/test_feature_map.py`: 92 passed.
    - `ruff check .` was clean, and `ruff format --check tests` reported 215 files already formatted.
    - `factory.py check 646` reached `claude plugin validate`, which said "Validation passed". It's the last step, and `check.sh` stops at the first red step.

### Call 3

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1 | tail -5; uv run --quiet --group dev pytest -q -p no:cacheprovider --static --round 2>&1 | tail -3; echo "exit $?"; ./check.sh bogus; echo "exit $?"; uv run --quiet --group dev pytest -q -p no:cacheprovider -n 2 tests/test_static_gate.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 724 deselected in 1.43s


    no tests ran in 0.10s
    exit 0
    usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]
    exit 2

    .......                                                                  [100%]
    7 passed in 1.91s

### Call 4

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider --static --round >/dev/null 2>&1; echo "exit $?"; uv run --quiet --group dev pytest -q -p no:cacheprovider --static --round 2>&1 | head
Exit: 0
Stages: 4 0
Output:
    exit 4
    ERROR: --static picks its own tests: never with --round, --rest or --failed


    no tests ran in 0.09s

