# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1cacfec-7dad-4b27-951a-5bf0f8a7cba5
Task: review

### Call 1

Command:
    cd .sdlc/work/815-review-noise-and-escapes-read-true && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat be3896a149964c74d9a07a42b27c0bcdb47c153e HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
    - the next retrospective reads the new row back from the report;
    - each of the three bundles holds both rates.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 8a90bce4dbe03375295d67721484a97e33425b01
    Changed: c3aa150bfeaedbebb1fd8e27cba2542d8590fdcd03ca5605b94f7241b5194495
    Build: a7ec22f139856aff
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 430.2s, ended 2027-01-01T15:31:46Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/815-review-noise-and-escapes-read-true && git diff --stat be3896a HEAD | tail -15; git status --short | head; grep -n "previous_at_end\|by closing window" scripts/retro.py | head -30
Exit: 0
Stages: 0 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M tests/test_bugs.py
     M tests/test_retro.py
     M tests/test_trial.py
    ?? .sdlc/work/
    3471:    then = by_close.get("previous_at_end")
    5490:# changes closed earlier; the row by closing window, which the next retrospective reads back by
    5494:CLOSING_FIGURE = "Escape rate, by closing window"
    5540:    are `process.escapes`' own, and the rate by closing window's its `by_close` `previous_at_end`
    5574:    then, since = closing.get("previous_at_end"), closing.get("previous")
    7586:        "previous_at_end": close_rate(before_names, before_end)
    8890:# escape rates by way, counted by report date, are never read without the rate by closing window

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_retro.py tests/test_trial.py 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py retro --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 67%]
    ........................................................................ [ 78%]
    ........................................................................ [ 89%]
    ...................................................................      [100%]
    643 passed in 110.41s (0:01:50)
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py retro --report 2>&1 | grep -n -i "escape" | head -20
Exit: 0
Stages: 0 0 0
Output:
    36:| Quality | headline | Escape rate | per change | 0 | 4 | 0.78 | unknown | by report date |
    37:| Quality | headline | Escape rate, by closing window | per change | 0 | 4 | 0.02 | unknown |  |
    40:| Autonomy | guardrail | Escape rate, factory | per change | 0 | 4 | 0.67 | unknown | by report date |
    41:| Autonomy | guardrail | Escape rate, by hand | per change | — | 0 | — | unknown | by report date; no manual change in the window |
    48:Quality and Simplicity are guarded by Speed's lead time, and Cost by Quality's escape rate.
    51:- Coverage, escape rate: 4 of 4 changes.
    117:| Escape rate | 0 (4) | – (0) | – (0) |
    159:Escapes:
    165:By the window the introducing change closed in: 0.0 this window (0 escapes over 4 changes), against 0.02 the window before as it stood when it ended, by the bugs reported by then (1 over 51).
    167:Of this window's 0 escapes by report date, 0 came from changes closed before it and 0 from no closed change.
    171:| Version | Changes | Escapes | Rate |
    197:| Introduced by a change run | Escapes | Changes | Rate |
    203:| Introduced by a change approved by | Escapes | Changes | Rate |
    211:| Introduced by a change reviewed by | Escapes | Changes | Rate |

