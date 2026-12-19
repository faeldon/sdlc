# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0a544ef9-8d1b-4d1e-bf02-a6c7b8c6d420
Task: review

### Call 1

Command:
    cd .sdlc/work/479-findings-never-hold-a-change && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80
Exit: 0
Output:
    - **A rerun after a refused ship.** It finds the findings ticked, so nothing is open and it writes nothing.
    - **A commit that failed.** The `_commit_failed` branch runs no disposal, and the message reads the ticks already there.
    - **An ejection.** The change keeps its landing commit, ticks included, which is right: that yes saw them.
    - **A landing round's reviewer raising a new finding after the commit.** It is a finding of a shipped change. `needs_of()` already returns early at `shipped`, so that is unchanged.

    **The commit.** `land_message()` builds `seen = [f"- {d['id']} ({d['source']}): {d['text']}" for d in factory.read_ledger(folder) if d["kind"] == "finding" and d["decided_by"] == "person" and d["answer"] == SEEN_AT_LANDING]`. It adds `("Fin

    **Skills and docs.**
    - `plugins/factory/skills/land/SKILL.md`:
      - its `land-check` paragraph names the `findings` part and `Findings to read:`, which the yes records as seen and the commit carries under `Findings seen:`;
      - Step 1 lists each finding by id, who raised it and its words;
      - the WAIT's fullest form gains the clause in the script's place.
    - `plugins/factory/skills/build/SKILL.md`'s *Findings* paragraph ends: a finding still open at `stage: test` is offered by `/sdlc-factory:decide`, and otherwise listed at the landing, whose yes records it seen.
    - `docs/REFERENCE.md` (the `■ Needs you` list, the board's Needs-you list, *Findings*) and `plugins/factory/README.md` (*A finding reaches you at once*) lose `read finding D<n>` and the claim that a READY change with a finding is in Needs y
    - `decide/SKILL.md` already reads true: a finding there is optional to answer first.

    **Tests edited, not only added:**
    - `test_an_open_finding_is_a_need_at_build_and_test`, replaced by R1;
    - `tests/test_board.py` lines 2110, 6636–6639 and 6650, which list `read finding D<n>` among needs and the row's words;
    - any `land_shown`/`land_message` exact-text test only if a fixture there holds an open finding.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change && cat .sdlc/work/479-findings-never-hold-a-change/checks.md; head -30 .sdlc/work/479-findings-never-hold-a-change/build/round-1.gate.md; git status --short | head -30
Exit: 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_sdlc.py
     M tests/test_train.py
    ?? .sdlc/work/479-findings-never-hold-a-change/

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py -k "finding or decide_step or escalation_on_answered or train_begin" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 7.30s

### Call 4

Command:
    grep -rn "read finding" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py; grep -c "Findings seen:\|Findings to read\|findings read as shown" plugins/factory/skills/land/SKILL.md; grep -n "seen at landing" docs/REFERENCE.md; grep -n -A3 "landing" plugins/factory/skills/build/SKILL.md | grep -n "offered by\|listed at the landing"
Exit: 0
Output:
    3
    54:816:   to answer it first, and otherwise listed at the landing, whose yes records it seen. It never

### Call 5

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -o ".\{60\}seen at landing.\{20\}"; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -o ".\{80\}listed at the landing.\{20\}"; for p in "its agents' findings read as shown" "Findings to read" "Findings seen:"; do grep -c "$p" plugins/factory/skills/land/SKILL.md; done
Exit: 0
Output:
    s shown`. The person's yes ticks each it showed `→ decided: seen at landing`, and the commit li
     `/sdlc-factory:decide` to a person who wants to answer it first, and otherwise listed at the landing, whose yes records
    1
    1
    1

### Call 6

Command:
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -c -F 'offered by `/sdlc-factory:decide` to a person who wants to answer it first, and otherwise listed at the landing'
Exit: 0
Output:
    1

