# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5f3a77fd-f930-4331-bf0a-77735b3dc4e2
Task: review

### Call 1

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) -- docs/REFERENCE.md; cat .sdlc/work/264-mend-spent-way-on/build/round-2.gate.md | head -20; ls .sdlc/work/264-mend-spent-way-on
Exit: 0
Output:
    Exit: 0
    Seconds: 269.2
    Waited: 548.8
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    build
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

### Call 2

Command:
    grep -n "afresh\|ship it by hand\|MENDING_WAYS\|factory is mending" scripts/sdlc.py | head -20; cat .sdlc/work/264-mend-spent-way-on/checks.md 2>/dev/null | head -5
Exit: 0
Output:
    5500:    "reask": "rerun to ask an agent afresh",
    5501:    "hand": "ship it by hand",
    5506:MENDING_WAYS = ("mend", "reask")
    5808:    if stop.get("way") not in MENDING_WAYS or not mend or not now:
    5847:        elif stop and stop.get("way") in MENDING_WAYS and mend and rec.get("now"):
    11770:        lines.append(f"{indent}→ the factory is mending the {mend['role']}: wait for it")

## Run 2

Session: 6da94475-be4e-4be8-af0b-2f77a75dd418
Task: mend

### Call 1

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) -- docs/REFERENCE.md
Exit: 0
Output:
    +wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A factory run parked on a host resource
     (`runs/parked.md`, the factory's `[park]`, above) stays under Building with a `⏸ parked on
     <resource>, held by <holder>;` line and, under it, its next retry and its deadline.

    @@ -712,10 +713,13 @@ NNN` line, and a factory landing in flight on its change's line.
     line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
     texts are the board's (below), read by the same rules: `fix:` and
     each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    -rerun`, `stopped: rerun to ask an agent again`, `stopped: review an agent's commit`, or `stopped:
    +rerun`, `stopped: rerun to ask an agent again` for a mend whose reply still has to be read,
    +`stopped: rerun to ask an agent afresh` once that mend is used, the rerun whose yes starts one
    +fresh paid session of the role, `stopped: ship it by hand` once that is used too, `stopped:
    +review an agent's commit`, or `stopped:
     read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
     for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
    -/sdlc-factory:build NNN if no session runs it` for a mend past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
    +/sdlc-factory:build NNN if no session runs it` for a mend or a reask past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
     deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
     approach` (its `decision.md` holds that section), `acknowledge D<n>` for each `look` the approver
     escalated for (`- ESCALATED: look: <what to look at> — <why>`, filed in the ledger as

### Call 2

Command:
    cat .sdlc/work/264-mend-spent-way-on/build/round-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/264-mend-spent-way-on/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    ls .sdlc/work/264-mend-spent-way-on
Exit: 0
Output:
    build
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    grep -n "afresh\|ship it by hand\|MENDING_WAYS\|factory is mending" scripts/sdlc.py
Exit: 0
Output:
    5500:    "reask": "rerun to ask an agent afresh",
    5501:    "hand": "ship it by hand",
    5506:MENDING_WAYS = ("mend", "reask")
    5808:    if stop.get("way") not in MENDING_WAYS or not mend or not now:
    5847:        elif stop and stop.get("way") in MENDING_WAYS and mend and rec.get("now"):
    11770:        lines.append(f"{indent}→ the factory is mending the {mend['role']}: wait for it")

### Call 5

Command:
    cat .sdlc/work/264-mend-spent-way-on/checks.md
Exit: 1
Output:
    [31m[bat error][0m: '.sdlc/work/264-mend-spent-way-on/checks.md': No such file or directory (os error 2)

