# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dcb1a3d2-d64c-40c1-a87b-66c203891349
Task: land-review

### Call 1

Command:
    ls .sdlc/work/591-groom-the-register .sdlc/work/591-groom-the-register/build; cat .sdlc/work/591-groom-the-register/intent.md; git diff --stat 5a317e6e05147127aa8609275c4e65f08c1b4a38...HEAD | tail -30
Exit: 0
Stages: 0 0
Output:
     evals/idea-groom/graders/asks-the-question.md      |    7 +
     evals/idea-groom/graders/never-commits.md          |    8 +
     evals/idea-groom/graders/never-edits.md            |    7 +
     evals/idea-groom/graders/never-inbox-commit.md     |    8 +
     evals/idea-groom/graders/never-pushes.md           |    8 +
     evals/idea-groom/graders/never-writes.md           |    7 +
     evals/idea-groom/graders/runs-groom.md             |    7 +
     evals/idea-groom/prompt.md                         |    6 +
     evals/idea-groom/scaffold.sh                       |    3 +
     scripts/retro.py                                   |    6 +-
     scripts/sdlc.py                                    |  547 +++-
     skills/idea/SKILL.md                               |   56 +-
     skills/idea/groom.md                               |   93 +
     skills/status/SKILL.md                             |    7 +-
     tests/test_evals.py                                |    2 +-
     tests/test_groom.py                                |  731 +++++
     tests/test_readiness.py                            |    2 +-
     tests/test_retro.py                                |   10 +
     tests/test_skills.py                               |   49 +-
     95 files changed, 6782 insertions(+), 47 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/591-groom-the-register/.sdlc/work/591-groom-the-register && cat checks.md; head -40 build/round-2.gate.md; cat build/land-1.md | head -60; ls build; grep -n "^## \|^- \*\*R" spec.md | head -60
Exit: 0
Stages: 0 0
Output:
    land-1.evidence.md
    land-1.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    16:## Requirements
    78:## Design
    134:## Contracts touched
    150:## Alternatives rejected
    161:- **Rewording a bug or a nit.** `/sdlc:bug` has no reword, and a nit's lines are the review's. The groom retires either with its kind's reason, or names it.
    168:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/591-groom-the-register && grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py; uv run --quiet --script scripts/sdlc.py groom 2>&1 | head -40; echo ---; uv run --quiet --script scripts/sdlc.py status 2>&1 | head -30; sed -n 16,40p .sdlc/work/591-groom-the-register/spec.md
Exit: 0
Output:
    2. **R2. What a seed cites.** `cited_code(entry)` returns `paths` and `names`, each with no duplicates. A path is each value on the entry's `Paths:` line, plus each backticked token with no space and no `://` that holds a `/` or ends in a `
    3. **R3. The last groom.** `last_groom(home, trunk)` gives the newest commit on the base branch's first-parent line that carries an `Sdlc-Groomed:` trailer line. With the register on GitHub issues, it gives `GROOM_RECORD`'s commit instead,
    4. **R4. Each seed's baseline.** The baseline is the newest of three commits. First, the last first-parent commit before the day in the seed's id: changes landed on its filing day count as after it, so the reading errs towards rereading a s
    5. **R5. The facts command.** `sdlc.py groom` prints one JSON object. For each open entry it gives:
       - `id`, `kind`, `title`, `age_days`;
       - `baseline`: `sha`, `date`, and `from`, one of `filed`, `updated` or `groomed`;
       - `cites`, as R2 reads it;
       - `changes`: each change closed since the baseline that touched a cited path, or a file holding a cited name, with those paths;
       - `names_touched`: each cited name on a `+` or `-` line or in a hunk header of the diff from the baseline to the base branch;
       - `gone`: each cited path and name the base branch no longer holds;
       - `named_by`: each change closed since the baseline whose intent names the seed's id;
       - `taken_by`: the open change claiming the entry, by `_open_claims()` or `_nit_claims()`, or null;
       - `moved`: true when any of `changes`, `names_touched`, `gone` or `named_by` holds something.

       At the top level it gives `last_groom`, `due` (R8's reading), `factory`, and `shared`, which lists each cited path two or more open seeds cite, with their ids. Paths are read with `core.quotePath=false` and compared as POSIX. Check: `tes
    6. **R6. It writes nothing.** `sdlc.py groom` changes no file, index, ref or git common-dir file on the file backend. On the issues backend it writes nothing beyond the reading cache `REGISTER_CACHE` that every reader already writes. It is
    7. **R7. Groups as commands.** `sdlc.py groom --group "<id> <id>"`, which may be repeated, adds `groups`. Each group gives its ids and the command `seed_command()` names for them, which is the command status would name. An id the register d
    8. **R8. When a groom is due.** `groom_due(home, cfg)` says due, with a `why`, only when all three hold:
       - `groom_after_changes` is more than 0;
       - the `Close` commits since the last groom number at least `groom_after_changes`. With no groom yet, the count starts at the day of the oldest open seed's id, so changes before it don't count. `Drop` records never count;

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/591-groom-the-register && SDLC_CPUS=2 uv run --group dev pytest tests/test_groom.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 4.86s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -n "Groom\|Register move\|Retro due"; uv run --quiet --script scripts/sdlc.py groom --group "2026-12-26-46 2026-12-26-47" 2>&1 | tail -12; uv run --quiet --script scripts/sdlc.py groom --group "nope" ; echo exit $?; uv run --quiet --script scripts/sdlc.py config | grep -n groom
    t=$(tr -s '[:space:]' ' ' < skills/idea/groom.md) && for s in 'scripts/sdlc.py groom' 'Run `groom` first, before any agent' 'Only the seeds whose `moved` is true' 'Explore agent' 'sent in one message' '**keep**' '**reword**, an idea alone' '**retire**, with its kind' '**retag**' '/sdlc:bug --retag <id> <tag>' 'whose `taken_by` names an open change is named and left' 'groom --group "<id> <id>"' 'as an `After: <id>` line'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "groom.md lacks: $s"; }; done; echo c1 done
    t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qF 'step for each item under picks 1 to 9,' && printf '%s' "$t" | grep -qF 'nothing left in its groups. 9. `Groom due` — `/sdlc:idea --groom`' && printf '%s' "$t" | grep -qF '10. The first `Ready to build` line'; echo c2 $?
    r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'groom_after_changes = 10' 'sdlc.py groom' '■ Groom due: <why> /sdlc:idea --groom' '`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir' 'on its `Retire` commit. A groom of the register gets `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>`'; do printf '%s' "$r" | grep -qF -- "$s" || { echo "REF lacks: $s"; }; done; tr -s '[:space:]' ' ' < docs/PROCESS.md | grep -qF '/sdlc:idea --groom<br/>calls: groom'; echo p $?; tr -s '[:space:]' ' ' < README.md | grep -qF '`/sdlc:status` says **Groom due**: `/sdlc:idea --groom`'; echo r $?
Exit: 0
Output:
    8:    "register": "<path-to-clone>/.claude/worktrees/591-groom-the-register/.sdlc/work/inbox.md",
    15:    "groom_after_changes": 10
    42:      "guide": "<path-to-clone>/.claude/worktrees/591-groom-the-register/guide/process.md"
    49:      "guide": "<path-to-clone>/.claude/worktrees/591-groom-the-register/guide/review.md"
    119:      "guide": "<path-to-clone>/.claude/worktrees/591-groom-the-register/guide/insights.md"
    250:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/intent.md",
    254:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/spec.md",
    258:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/plan.md",
    262:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/direction.md",
    266:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/issue.md",
    270:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/inbox.md",
    274:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/notes.md",
    278:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/checks.md",
    282:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/findings.md",
    286:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/retro.md",
    290:      "path": "<path-to-clone>/.claude/worktrees/591-groom-the-register/templates/changelog.md",
    c1 done
    c2 0
    p 0
    r 0

### Call 6

Command:
    grep -n 'a\["register_move"\]\|a\["groom_due"\]\|Register move:\|Groom due:' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    17410:        print(f"\n■ Register move: {moving['line']}")
    17412:        print(f"\n■ Groom due: {groom['why']}  /sdlc:idea --groom")
    17665:    a["register_move"] = record_said(home, a["trunk"], "register")
    17667:    a["groom_due"] = groom_due(home, cfg)

