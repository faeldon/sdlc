# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8ad648f1-8942-49aa-9c67-47a6229ef313
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation; ls .sdlc/work/524-status-gives-the-orientation .sdlc/work/524-status-gives-the-orientation/build .sdlc/work/524-status-gives-the-orientation/reviews/*; git log --oneline -8; git status --short
Exit: 0
Output:
    919eb5df Close 525-deploy-drawer-opens
    8d92d140 Clicking a deploy card on the board opens its drawer again
    e273175e File 2026-12-22-17
    2d9ff9b5 File 2026-12-22-16
     M AGENTS.md
     M README.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md

### Call 2

Command:
    ls /tmp/b524.Zveybd/ && cat /tmp/b524.Zveybd/e2e.sh
Exit: 0
Output:
      d=.claude/worktrees/$n/.sdlc/work/$n
      mkdir -p $d/runs
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nstage: build\ncreated: 2026-12-01\nupdated: 2026-12-01\n---\n\n# %s\n\n## Problem\n\nx\n' ${n%%-*} ${n#*-} $n > $d/intent.md
      printf 'STEP: gate\nROUND: 1\n' > $d/runs/step.md
      find $d -exec touch -t 202612010000 {} +
    done
    run() { echo "===== $1"; shift; uv run --quiet --script $P/scripts/sdlc.py "$@"; }
    snap() { find $R -type f -not -path '*/__pycache__/*' -exec stat -f '%N %m %z' {} + | sort; }
    run "no settings" status
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": false}}\n' > .claude/settings.json
    run "disabled" status | grep -ic factory || true
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    printf '{"order": ["002-sort-drafts", "003-tag-drafts", "001-reopen-drafts"], "changes": {"002-sort-drafts": {"landed": true}, "003-tag-drafts": {"ejected": true}, "001-reopen-drafts": {}}}' > .git/sdlc-factory-train.json
    snap > $S/before
    run "enabled, train" status
    run "json" status --json
    snap > $S/after
    echo "===== tree diff"; diff $S/before $S/after && echo unchanged
    printf 'not json' > .git/sdlc-factory-train.json
    run "garbled train" status

### Call 3

Command:
    bash /tmp/b524.Zveybd/e2e.sh
Exit: 0
Output:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Stalled: 3
        001  T1 build     21d  reopen-drafts                intent  · quiet, touched 21d ago
                                  001-reopen-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 001
        002  T1 build     21d  sort-drafts                  intent  · quiet, touched 21d ago
                                  002-sort-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 002
        003  T1 build     21d  tag-drafts                   intent  · quiet, touched 21d ago
                                  003-tag-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 003

    ■ Needs you: 0
        nothing

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_skills.py::test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate tests/test_skills.py::test_skills_run_the_script_through_uv tests/test_skills.py::test_status_reads_next_up_s_two_groups
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 0.43s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation; git diff -- docs/REFERENCE.md AGENTS.md README.md docs/FEATURES.md
Exit: 0
Output:
     <step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
    @@ -1041,11 +1054,15 @@ each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `rewrite`, `
     `restart`, `park` and `verdicts --record` writes as it ends) named a step that is the supervisor's (never a decision,
     a written spec awaiting its yes, a park, or a stop already recorded for the person), no `agent`,
     `gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
    -have passed since that record. A READY decision never handed back is stalled at `handback`. A live
    -step is never stalled: what can't be told (no git common dir) is left under Building. A change
    +have passed since that record. A READY decision never handed back is stalled at `handback`. A run
    +that ended before it left its first record is stalled too, at the step `runs/step.md` names, else at
    +`build`, once nothing has touched the change for more than ten minutes, nothing holds its busy lock
    +and it recorded no stop or park. A live
    +step is never stalled: what can't be told (no git common dir, or no last touch) is left under
    +Building. A change
     autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
     every open change, under `changes`, its `change`, `stage` and `stalled`: an object (`step`,
    -`round`, `since`, `by`, `command`) or null. `status` reads the record and tries the locks
    +`round`, `since`, `by`, null for a run with no record, `command`) or null. `status` reads the record and tries the locks
     read-only, writing nothing and running no `factory.py`.

     `status` ends with `■ Needs you`, which on the board leads the attention band at the top of the

