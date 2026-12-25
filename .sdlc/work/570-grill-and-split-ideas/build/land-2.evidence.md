# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 42746bc5-3f71-4122-a67c-11c7b6ce0da5
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/CONTRIBUTING.md
Exit: 0
Output:
    441:<<<<<<< HEAD
    443:=======
    445:>>>>>>> 828b8716 (Grill an unclear idea before filing it, and split one into several seeds)

### Call 2

Command:
    git show 6decde6c -- docs/CONTRIBUTING.md | grep -n '^[-+]|' ; git log --oneline -3 -S'its `tune.md`' -- docs/CONTRIBUTING.md; ls skills/setup
Exit: 0
Output:
    25:-| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`; setup's `drafts.md`,
    26:+| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `preflight`'s `branches`; setu
    drafts.md
    pull-request.md
    SKILL.md

### Call 3

Command:
    grep -c -E '^(<<<<<<<|=======|>>>>>>>)' docs/CONTRIBUTING.md; ls skills/idea
Exit: 0
Output:
    0
    grill.md
    SKILL.md

