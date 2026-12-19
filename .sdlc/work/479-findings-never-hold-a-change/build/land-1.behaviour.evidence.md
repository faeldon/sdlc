# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5034f994-2859-4f72-b68f-548ce9f925c9
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change; cat .sdlc/work/479-*/intent.md | head -80; ls .sdlc/work/479-*; git diff 97c158615f2e80c6277b568114fcfcff1e7a320b...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    9 +
     .../runs/spec-draft.md                             |  119 ++
     .../runs/spec-questions.md                         |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .../479-findings-never-hold-a-change/runs/step.md  |    6 +
     .../work/479-findings-never-hold-a-change/spec.md  |  119 ++
     docs/REFERENCE.md                                  |   23 +-
     plugins/factory/README.md                          |   11 +-
     plugins/factory/scripts/landing.py                 |   75 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     plugins/factory/skills/land/SKILL.md               |   10 +-
     scripts/factory_records.py                         |    2 +-
     scripts/sdlc.py                                    |   17 +-
     tests/test_board.py                                |   51 +-
     tests/test_land.py                                 |  159 +++
     tests/test_sdlc.py                                 |   43 +-
     tests/test_train.py                                |   22 +
     46 files changed, 2703 insertions(+), 66 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change; cat .sdlc/work/479-*/checks.md; cat .sdlc/work/479-*/build/round-1.gate.md | head -20; git diff 97c158615f2e80c6277b568114fcfcff1e7a320b...HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
                 needs.append("build answers " + ", ".join(u["id"] for u in unbuilt))
    -    if stage in ("build", "test"):
    -        needs += findings
         return needs


    @@ -7799,10 +7794,10 @@ def held_step(rec: dict) -> str | None:
     def decide_step(rec: dict) -> str | None:
         """Where the person answers what an escalation at `test` still needs, from its `needs`: the
         factory's `/sdlc-factory:decide NNN`, while they hold a decision to make (a look's among them,
    -    465 R11), defaults to confirm or a finding to read; None otherwise. Status and the board both
    -    name it."""
    +    465 R11) or defaults to confirm; None otherwise, a finding alone included (479 R4). Status and
    +    the board both name it."""
         needs = rec.get("needs") or []
    -    asks = ("decide ", "confirm ", "read finding ")
    +    asks = ("decide ", "confirm ")
         if rec.get("stage") != "test" or not any(n.startswith(asks) for n in needs):
             return None
         return f"/sdlc-factory:decide {rec['id']}"

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change; grep -n "read finding" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py; grep -c "findings read as shown\|Findings to read\|Findings seen:" plugins/factory/skills/land/SKILL.md; grep -c "seen at landing" docs/REFERENCE.md; grep -c "who wants to answer it" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    3
    0
    0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change; uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_board.py -k "finding" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 5.24s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -c "seen at landing"; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -c "who wants to answer it first, and otherwise listed at the landing"; grep -c "its agents' findings read as shown" plugins/factory/skills/land/SKILL.md; grep -c "Findings to read" plugins/factory/skills/land/SKILL.md; grep -c "Findings seen:" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    1
    1
    1
    1
    1

## Run 2

Session: bc1e0541-31ed-4f6b-a13c-65e4f4cc210c
Task: land-mend
Replaced: 66d4ec016bba17dd

### Call 1

Command:
    grep -n "read finding" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py; grep -c "findings read as shown\|Findings to read\|Findings seen:" plugins/factory/skills/land/SKILL.md; grep -c "seen at landing" docs/REFERENCE.md; grep -c "who wants to answer it" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    3
    0
    0

### Call 2

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -c "seen at landing"; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -c "who wants to answer it first, and otherwise listed at the landing"; grep -c "its agents' findings read as shown" plugins/factory/skills/land/SKILL.md; grep -c "Findings to read" plugins/factory/skills/land/SKILL.md; grep -c "Findings seen:" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    1
    1
    1
    1
    1

