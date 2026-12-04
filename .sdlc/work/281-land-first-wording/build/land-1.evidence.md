# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c63a754-33c4-4477-a328-808f1793b2c8
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    3:<<<<<<< HEAD
    5:=======
    7:>>>>>>> a8d0efb9 (Every place that hands off a factory change says land first)

### Call 2

Command:
    git show e7d638a94c88cac5a1e9eac77ed09dc3066d753c -- plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
        - The factory's agent prompts (`agents/builder.md`, `approver.md`, `arbiter.md`, the → 2026-12-05-11

        Dropped:
        - The root README's "have the factory build a change and ship it yourself" paragraph, under: it describes mixing manual and factory ways, not the factory's hand-off, so it is accurate as written.

        Refs #281
        Sdlc-Landed: by=person

    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 75c93057..e987af26 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -1,6 +1,6 @@
     ---
     name: land
    -description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
    +description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
     argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
     allowed-tools:
       - Read

### Call 3

Command:
    python3 - <<'E'
    p="plugins/factory/skills/land/SKILL.md"
    L=open(p,encoding="utf-8").read().split("\n")
    i=[n for n,l in enumerate(L) if l=="======="][0]
    j=[n for n,l in enumerate(L) if l.startswith(">>>>>>>")][0]
    del L[i:j+1]
    open(p,"w",encoding="utf-8",newline="\n").write("\n".join(L))
    E
    grep -c -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/skills/land/SKILL.md; sed -n 1,6p plugins/factory/skills/land/SKILL.md | cut -c1-200
Exit: 0
Output:
    0
    ---
    name: land
    description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
    allowed-tools:
      - Read

### Call 4

Command:
    uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    509 passed in 1.34s

