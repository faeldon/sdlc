# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c0a1516a-3f22-4911-8b4f-e959f3556a02
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran/.sdlc/work/849-card-shows-what-ran && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 4326ee86dd652a2be61fe9c6776022fabe364039 HEAD
Exit: 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A factory card on the board draws every step of every round, whether or not it happened, so its
    rows don't say what did. Seen on a landing card with two build rounds, four patch rounds and three
    landing rounds:

    - **A failed gate looks like one that hasn't run.** `gate FAIL` is the same grey as a step still to
      come, though orange already means "this step ran and sent work back" on the same card.
    - **Most of a landing row is steps that never run.** Each ends in a grey `reviews 0/0` and
      `arbitrate`. Of this repo's 20 newest landing rounds 9 were reviewed, and of its last 129 one
      reached the arbiter. The last build round keeps a grey `arbitrate` and `rework` the same way.
    - **Some green ticks are false.** While a change waits for approval, its newest round shows
      `✓ arbitrate` and `✓ rework` by position alone. In 144 of the last 148 closed factory changes that
      round had no arbiter record. A patch round nobody reviewed shows `✓ no review`.
    ...
    </persisted-output>

### Call 2

Command:
    cat spec.md; echo =====; cat checks.md; echo ====; head -20 build/round-1.gate.md; git diff --stat 4326ee86dd652a2be61fe9c6776022fabe364039 HEAD | tail -15
Exit: 0
Output:
    ====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: b6a60822356f911aa89bc52ad14023d8dc8a0e3f
    Untracked: 24
    Changed: e4a26a4faaff2ca0bb99769b33fe617ac253ba73339ddaee0714d82135e448ec
    Build: 5077d5eec2bd8521
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 406.6s, ended 2027-01-02T04:15:23Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran && grep -n 'takes each' scripts/board.html scripts/board.py docs/REFERENCE.md | head; grep -c '✗ gate' docs/REFERENCE.md; grep -c 'then P<k>' docs/REFERENCE.md; grep -c 'landing <dur>' docs/REFERENCE.md; export SDLC_CPUS=2; SDLC_BROWSER=required timeout 800 uv run --group dev pytest tests/test_board.py tests/test_board_browser.py -q -n 2 -k "rounds or patch or landing or foot or notes or unattended or drawer or fits or amber or ask_record" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1861:each nit's on its `Nits taken in:` line, and close takes each out of the register in the change's
    docs/REFERENCE.md:2224:started in the background by `/sdlc-factory:land`, takes each step itself and lands the batch. The
    docs/REFERENCE.md:3034:agent, response and away); `wip` takes each change's span as its `Close` commit's time less its
    3
    1
    1
    bringing up nodes...
    bringing up nodes...

    ..ss...................ss...s.s.....sss..s..s.....sssssssss..s.....ss... [ 26%]
    .......ss.....s.........ss..............ss................sss.........ss [ 52%]
    ........................................................................ [ 79%]
    .........................................................                [100%]
    238 passed, 35 skipped in 35.93s

### Call 4

Command:
    SDLC_BROWSER=required timeout 600 uv run --group dev pytest tests/test_board_browser.py -q -n 2 -rs 2>&1 | tail -8; grep -n 'land_clock\|landing <\|landing ' scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 80.64s (0:01:20)
    136:.col.landing .col-head h2 { color: var(--land); }
    151:.card.landing { border-left: 3px solid var(--slot-gate); }
    893:      ? `the landing gate failed; it ran on the stack, not this change alone${r.answered ? `; patch round P${r.answered} answered it` : ""}`
    922:// `verified` and its rework when a later round exists; a landing round's gate, reviews and
    939:// The landing round under way's row (849 R7): its recorded cells, and its live step or its stop
    1168:  const landing = factory ? c.land_clock : null;
    1174:    landing ? h("span", { class: "land-clock", title: `the landing's time, from its first step at ${landing.since}`
    1175:      + " to now, its stops and restarts included" }, `landing ${dur(landing.elapsed)}`) : null,
    1176:    cost ? h("span", { class: "cost", title: landing ? `${cost[1]}, the landing's agent sessions included` : cost[1] },
    1188:const YOURS_ICONS = { stop: "landing stopped", flag: "escalated", wrench: "answers not built",

