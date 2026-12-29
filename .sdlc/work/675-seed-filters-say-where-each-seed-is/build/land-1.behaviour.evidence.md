# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ffd02d36-23c5-4a87-934a-b786ce4740e8
Task: land-review

### Call 1

Command:
    cat .sdlc/work/675-seed-filters-say-where-each-seed-is/intent.md; ls .sdlc/work/675-seed-filters-say-where-each-seed-is/ .sdlc/work/675-seed-filters-say-where-each-seed-is/build; cat .sdlc/work/675-seed-filters-say-where-each-seed-is/build/round-*.gate.md | head -30; git diff --stat e25975c3395ebc43df628b9ee69c15e38fbdfa03...HEAD
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../runs/spec-draft.md                             |  133 +
     .../runs/spec-questions.md                         |   24 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  133 +
     docs/REFERENCE.md                                  |   43 +-
     scripts/board.html                                 |   60 +-
     scripts/board.py                                   |   13 +-
     scripts/sdlc.py                                    |   66 +-
     skills/status/SKILL.md                             |    7 +-
     tests/test_board.py                                |  198 +-
     tests/test_board_browser.py                        |   41 +-
     tests/test_next_up.py                              |  183 +-
     48 files changed, 4140 insertions(+), 131 deletions(-)

### Call 2

Command:
    cat .sdlc/work/675-seed-filters-say-where-each-seed-is/checks.md; cat .sdlc/work/675-seed-filters-say-where-each-seed-is/reviews/round-1/behaviour.md; ls .sdlc/work/675-seed-filters-say-where-each-seed-is/build/ | grep gate; git log --oneline -3
Exit: 0
Output:
    - I ran the greps from each line by hand in the worktree, read-only, rather than running the section. They hit `docs/REFERENCE.md`, `skills/status/SKILL.md` and `scripts/board.py`.
    - The ones I ran printed their hit markers and the three zero-counts (`next_up.startable`, `Not taken`, `` `Waiting` ``) returned 0, as the section needs.
    - I did not run the `Not started: 3` line or the `grep -czE 'Not[[:space:]]+taken'` line with the exact `grep -qx 0` pipe. I expect both to pass, since the pattern I did run returned 0 and the REFERENCE.md passage I didn't read in full carr
    - I did not run the whole suite. Its record is `build/round-1.gate.md`: GATE: PASS, exit 0, `Scope: round`, 303.8s.

    ## Evidence
    - **Machine slots:** my first pytest call exited 75 because memory stayed short, so it never ran. I retried with narrower selections and those ran.
    - **`status` on this repo:** the register is all held, so there are no free seeds.
      - It prints `■ Next up: 0`, then `Not started: 0 · In progress: 4` as the first line under it, then `Ready to build: 0`, `Needs a decision: 0` and `4 being built`. That matches R14.
      - `status --all` names the four held seeds, each with its change folder.
      - `status --json`'s `next_up` has `not_started` (0) and `in_progress` (4) beside `items`, `warnings`, `seeds` and `startable`, as R5 asks.
      - No waiting seed exists in the live register, so the `waits on <ids>` line of R15 was not exercised end to end here. Its test covers it (see the next bullet).
    - **Named tests:**
      - `tests/test_next_up.py -k "not_started or every_open or waiting or startable"`: 8 passed. That covers the R1, R2 and R4 tests, and the existing `test_startable_leaves_out_taken_and_waiting_seeds`.
      - Chromium tests (`-m browser tests/test_board_browser.py`, seeds, filter-picked and register-count tests): 4 passed. That covers the Seeds count, the filter holding across polls and reopen, and the left-to-right filter order.
      - I did not run the `tests/test_board.py` node tests for R7–R10 and R13, because the call that included them hit the exit 75.
    round-1.gate.md
    8bc19c1b The board's seed filters say where each seed has got to
    e25975c3 Close 672-close-and-retro-read-committed-text-once
    32ec51cf Close and the retrospective read committed text once

### Call 3

Command:
    set -x; grep -qzE '`Not[[:space:]]+started`' docs/REFERENCE.md; echo $?; grep -qzE '`In[[:space:]]+progress`' docs/REFERENCE.md; echo $?; grep -qF 'next_up.not_started' docs/REFERENCE.md; echo $?; grep -qF '`unranked`' docs/REFERENCE.md; echo $?; grep -qzE '`waits[[:space:]]+on`' docs/REFERENCE.md; echo $?; grep -qzE 'Not[[:space:]]+started:[[:space:]]+3' docs/REFERENCE.md; echo $?; grep -qzE '<title>[[:space:]]+—[[:space:]]+waits[[:space:]]+on[[:space:]]+<ids>' docs/REFERENCE.md; echo $?; grep -czE 'Not[[:space:]]+taken' docs/REFERENCE.md; grep -cF '`Waiting`' docs/REFERENCE.md; grep -cF 'next_up.startable' docs/REFERENCE.md; grep -qzE 'Not[[:space:]]+started:[[:space:]]+<n>[[:space:]]+·[[:space:]]+In[[:space:]]+progress:[[:space:]]+<m>' skills/status/SKILL.md; echo $?; grep -qzE '<title>[[:space:]]+—[[:space:]]+waits[[:space:]]+on[[:space:]]+<ids>' skills/status/SKILL.md; echo $?; grep -qF '`not_started`' scripts/board.py; echo $?; grep -czE 'is[[:space:]]+its[[:space:]]+`startable`' scripts/board.py
Exit: 0
Output:
    +grep:2> _cc_a=-qF
    +grep:3> case -qF (-*-filter* | -*-pager* | -*-view* | -*-format-open* | -*-config* | ---* | -@* | -*-save-config* | -[Zz]* | -[!-]*[Zz]* | --null | --null-data)
    +grep:2> _cc_a=next_up.not_started
    +grep:3> case next_up.not_started (-*-filter* | -*-pager* | -*-view* | -*-format-open* | -*-config* | ---* | -@* | -*-save-config* | -[Zz]* | -[!-]*[Zz]* | --null | --null-data)
    +grep:2> _cc_a=docs/REFERENCE.md
    +grep:3> case docs/REFERENCE.md (-*-filter* | -*-pager* | -*-view* | -*-format-open* | -*-config* | ---* | -@* | -*-save-config* | -[Zz]* | -[!-]*[Zz]* | --null | --null-data)
    +grep:5> local _cc_w _cc_m _cc_o
    +grep:6> unset _cc_w _cc_m _cc_o
    +grep:7> local +i _cc_w _cc_m _cc_o
    +grep:8> _cc_m='' _cc_o=''
    +grep:9> _cc_w=-qF
    +grep:10> [[ -n '' ]]
    +grep:11> case -qF (--)
    +grep:11> case -qF (-[ef] | -[!-]*[ef] | --file | --regexp)
    +grep:12> case -qF (--*ignore-files* | --*hidden | --perl* | -P* | -[!-]*P*)
    +grep:13> case -qF (--*recursive | --dir* | -[dDrR]* | -[!-]*[rR]*)
    +grep:14> case -qF (--*recursive | -[rR]* | -[!-]*[rR]* | --dir*=rec*)
    +grep:15> case -qF (--ext* | --fix* | -[EF]* | -[!-]*[EF]*)
    ...
    </persisted-output>

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_board.py -k "seed or register or not_started" 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -A6 "Next up"
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 13.58s
    ■ Next up: 0
        Not started: 0 · In progress: 4
        Ready to build: 0
        Needs a decision: 0
        4 being built
        M36 has nothing left in its groups: /sdlc:retro decides whether it's done
        M34 has nothing left in its groups: /sdlc:retro decides whether it's done

### Call 5

Command:
    set +x; sh -c "$(awk '/^\`\`\`sh/{f=1;next}/^\`\`\`/{f=0}f' .sdlc/work/675-seed-filters-say-where-each-seed-is/checks.md)" ; echo exit $?
Exit: 0
Output:
    exit 0

