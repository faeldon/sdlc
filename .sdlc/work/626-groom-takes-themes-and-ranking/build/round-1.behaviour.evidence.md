# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b489dbf6-11c9-4c9f-a095-8c751eee2cbf
Task: review

### Call 1

Command:
    cd .sdlc/work/626-groom-takes-themes-and-ranking && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md; cat build/round-*.gate.md | head -40; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 1 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    The register has two passes over the same entries, each with its own nudge, question and commit.
    `/sdlc:idea --groom` (`skills/idea/groom.md`) checks the seeds whose code moved and proposes which
    to build together; `/sdlc:idea --themes` (`skills/idea/SKILL.md`, Step 2) proposes a `Theme:` line
    for every idea and bug that has none, and `status` nudges it on its own once five lack one
    (`THEMELESS_NUDGE` in `scripts/sdlc.py`, the line `N ideas and bugs have no theme: /sdlc:idea
    --themes proposes them`). Grouping work that can be taken on together is what a theme is for, and
    the groom already proposes groups, so the person meets one job as two passes.

    Nor does any pass ask the person to rank what nobody has ranked. `status` splits *Next up* into
    `Ready to build`, what a person or a review weighed, and `Needs a decision`, the seeds no one has
    ranked. Those wait until a retrospective re-ranks the register's ideas and bugs, or until someone
    edits a `Priority:` line by hand. The groom reads every one of them against the code and says
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 20,200p spec.md; echo ======; cat checks.md; echo =====; head -30 build/round-1.gate.md; git status --short | head; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
     M ../../../docs/REFERENCE.md
     M ../../../scripts/sdlc.py
     M ../../../skills/bug/SKILL.md
     M ../../../skills/idea/SKILL.md
     M ../../../skills/idea/groom.md
     M ../../../skills/status/SKILL.md
     M ../../../tests/test_groom.py
     README.md              |   3 +-
     docs/FEATURES.md       |   2 +-
     docs/PROCESS.md        |   4 +-
     docs/REFERENCE.md      |  16 +++---
     scripts/sdlc.py        |  73 ++++++++++++++++++-------
     skills/bug/SKILL.md    |   5 +-
     skills/idea/SKILL.md   |  85 +++++++++++------------------
     skills/idea/groom.md   |  44 +++++++++++----
     skills/status/SKILL.md |   5 +-
     tests/test_groom.py    | 142 +++++++++++++++++++++++++++++++++++++++++++++++--
     tests/test_next_up.py  |  27 ++++------
     tests/test_skills.py   |  33 ++++--------
     12 files changed, 294 insertions(+), 145 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/626-groom-takes-themes-and-ranking && SDLC_CPUS=2 uv run --group dev pytest tests/test_groom.py -q -n 2 2>&1 | tail -8; grep -rn -e '--themes' skills docs README.md scripts | head; grep -n THEMELESS scripts/sdlc.py | head; grep -n 'themeless\|unranked' skills/idea/groom.md | head -20; grep -n 'Set <id>' skills/idea/SKILL.md | head; grep -n 'any other starting' skills/idea/SKILL.md
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 7.12s
    29:something. Beside them, `shared`, each path two or more seeds cite, then `themeless`, `themes`
    30:with their counts, `unranked` (status's *Needs a decision*, less any with a priority) and
    66:**A theme for each `themeless` id** not retired, moved or not: the closest word `themes` holds;
    104:Then a table of the `unranked` ids not retired, with no agent: each one's milestone
    261:  `Set <id> Theme: <theme>` line for each approved theme, and a `Set <id> Priority: <word>` line
    40:retire (Step 2); `--groom`, alone, is the groom pass (Step 2); any other starting with `--` is

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/626-groom-takes-themes-and-ranking && for f in docs/REFERENCE.md skills/status/SKILL.md skills/bug/SKILL.md README.md docs/PROCESS.md; do echo $f; tr -s '[:space:]' ' ' < $f | grep -oF 'a theme for every idea and bug with none' | head -1; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'for the person to rank at `edit a row`; it never ranks one itself'; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'any line of a bug but its `Theme:` and `Priority:`'; for p in 'id kind action theme why' '**A theme for each `themeless` id** not retired, moved or not' 'id title milestone cost value age priority' 'The groom never proposes a priority: the cell stays empty.' 'a `Priority:` line is written only where the person gave it'; do tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -cF "$p"; done
Exit: 0
Output:
    docs/REFERENCE.md
    a theme for every idea and bug with none
    skills/status/SKILL.md
    a theme for every idea and bug with none
    skills/bug/SKILL.md
    a theme for every idea and bug with none
    README.md
    a theme for every idea and bug with none
    docs/PROCESS.md
    a theme for every idea and bug with none
    1
    1
    1
    1
    1
    1
    1

### Call 5

Command:
    tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -cE '\*\*`--groom`:\*\* .{0,200}`Set <id> Theme: <theme>`.{0,120}`Set <id> Priority: <word>`'; tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -cF 'any other starting with `--` is refused, naming `--retire` and `--groom`'; cat docs/REFERENCE.md README.md scripts/sdlc.py | tr -s '[:space:]' ' ' | grep -cF 'idea --themes'; grep -n 'edit a row' scripts/sdlc.py | head -5
Exit: 0
Stages: 1 0
Output:
    ugrep: error: error at position 149
    f][\x80-\xbf]*){0,120}`Set <id> Priority: <word>`
                        exceeds complexity limits___/


    1
    0

### Call 6

Command:
    tr -s '[:space:]' ' ' < skills/idea/SKILL.md | python3 -c "
    import re,sys;t=sys.stdin.read();print(bool(re.search(r'\*\*\`--groom\`:\*\* .{0,200}\`Set <id> Theme: <theme>\`.{0,120}\`Set <id> Priority: <word>\`',t)))"; grep -n 'edit a row' skills/idea/SKILL.md | head -4; grep -n 'changes nothing' scripts/sdlc.py tests/test_*.py | head
Exit: 0
Stages: 0 0
Output:
    True
    197:seeds' priorities at `edit a row`.
    216:`Make these <n> edits to .sdlc/work/inbox.md and commit them as "<subject>" with an Sdlc-Groomed: trailer? (yes / edit a row / no)`,
    217:or, with every row `keep` and no theme or priority added: `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / edit a row / no)`.
    218:A retag and a build group are shown, never written. A priority given at `edit a row` marks the
    scripts/sdlc.py:6101:    "reads the remote and GitHub and changes nothing; exit 1 when one is unmet",
    scripts/sdlc.py:14112:        # An edit to a fenced line alone changes nothing `parse_entries()` reads, so the plan says.
    scripts/sdlc.py:16356:            fix = f"remove the line: {default} is the default, so removing it changes nothing"
    tests/test_autopilot.py:1158:    """R28: the change's own `factory.toml` raising a limit changes nothing: every value is the
    tests/test_autopilot.py:2489:    `child_env()` never does; with neither set it changes nothing."""
    tests/test_board.py:6130:    and changes nothing else: the same rows in `next_up()`'s order, its own rows untouched."""
    tests/test_board.py:8413:    """536 R17: a poll that changes nothing in the section keeps its nodes, so a link in it keeps
    tests/test_bugs.py:1584:    change's, and the filed files go; notes already there stay first, a rerun changes nothing, and
    tests/test_factory_agent.py:138:    checkout changes nothing, and says so."""
    tests/test_factory_decisions.py:108:    superseded; the new line keeps its own words; a rerun changes nothing."""

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py groom 2>&1 | python3 -c "import sys,json;d=json.load(sys.stdin);print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in d.items()})" 2>&1 | tail -5; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 -k "idea_groom_asks_one_question or status_counts_the_themeless or next_up" tests 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    {'last_groom': 2, 'due': 4, 'factory': True, 'seeds': 7, 'shared': 0, 'themeless': 1, 'themes': 2, 'unranked': 2, 'open_milestones': 2}
    bringing up nodes...

    ...........................................................              [100%]
    59 passed in 12.00s

