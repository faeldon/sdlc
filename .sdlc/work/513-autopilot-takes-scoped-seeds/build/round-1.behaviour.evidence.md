# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8470bbb7-fc3e-4be4-be9e-9e2cfc433745
Task: review

### Call 1

Command:
    cd .sdlc/work/513-autopilot-takes-scoped-seeds && ls -R . | head -50 && cat intent.md && cat spec.md | head -150
Exit: 0
Output:
      - Every bash command is covered by an existing rule.
    - **The review doc's failure classes, designed for here:**
      - *A reader of what an agent writes, built for one shape*: R5's shapes and R6's one-try refusals.
      - *A new rule blind to a kind already there*: a state with no `ranking` key, a ranked `ready` seed and an unranked `ready` seed are each tested (R2, R3).
      - *Two versions of the plugin's code in one run*: a run's state is read by the loop that began it, and `code_changed()` already ends a run whose code moves. A state begun before this change has no `ranking` and runs as today.
      - *A doc's claim the change made false*: the README's *What it takes* says "the register's ready seeds", and R17 rewrites it.
    - **The scripts run on Windows.** The file is read with `encoding="utf-8"`, the path is printed `as_posix()`, and removing it is `Path.unlink(missing_ok=True)`. Nothing is written with `write_text` here but the state, which already passes `
    - **Nothing about a project.** Test data uses the neutral ids the file already has (`2026-11-21-n`).

    ## Alternatives rejected

    - **Mark each seed `Priority: high` with `/sdlc:idea`.** It works today, but it takes nine questions and nine yeses. It writes "urgent" into the register as the person's word, when they meant "in tonight's scope", and it outlives the run, s
    - **Let `--seeds` alone widen the pool, with no ranking.** The person said there is "still a requirement for it to have some ranking". With no ranking, the order falls back to `next_up`, whose order says nothing about the instruction.
    - **Let the planner rank on its own.** The planner runs after the yes, unseen, and never heard the instruction. The person wants the ranking from the session that heard it, approved before the run.
    - **The subtraction: drop the `ready`/`decide` split from `candidates()`, so autopilot takes every seed.** The split is what keeps an unattended run from building what nobody judged worth building. It stays right for a run with no named see
    - **Pass the ranking on the command line** (`--rank <id>:<priority>`). The whys are free text, and the intent's constraint keeps free text off command lines. A file hashed into the preview is the pattern the seed path already uses for its d
    - **Have `--preview` write the hash to a file, as the seed path's `shown` does.** `--preview` is pinned to write nothing (`test_autopilot_preview_writes_nothing`). The hash goes back through `--begin --ranking`, a hex digest, so the preview
    - **Grant `Write` in the autopilot skill's `allowed-tools`.** A grant writes any file with no prompt, in the one skill whose yes starts unattended work. 216 R7's test pins its absence. A permission prompt for one file, at the keyboard befor
    - **A ranking only for the unranked seeds, placed among the rest by `next_up`'s order.** The intent's Outcome asks for "an order across the run's candidates". One order for the whole run is what the person approves and what the planner foll
    - **`low` means "only if there is room", enforced by the script.** That would be a second rule beside the order, and the order already puts `low` seeds last. It is left to the person as open question 3.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && cat .sdlc/work/513-autopilot-takes-scoped-seeds/checks.md; head -30 .sdlc/work/513-autopilot-takes-scoped-seeds/build/round-1.gate.md; git status --short | head -20
Exit: 0
Output:
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/agents/autopilot-planner.md
     M plugins/factory/prompts/autopilot.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/prompts/autopilot-wave.txt
     M tests/test_autopilot.py
    ?? .sdlc/work/513-autopilot-takes-scoped-seeds/

### Call 3

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -n 2 -k "ranking or unranked or named or summary or preview or begin" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................................                  [100%]
    55 passed in 34.59s

### Call 4

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o '.\{60\}autopilot-ranking.md.\{80\}' | head -3; grep -n "approved order\|WAITS or LEAVE" plugins/factory/agents/autopilot-planner.md | head; grep -n "Nine, each\|outside the nine" AGENTS.md | cut -c1-120
Exit: 0
Output:
     — <named|judged> — <why>`, and writes it to `.sdlc/reports/autopilot-ranking.md` in the main checkout (ignored by the `.gitignore` any factory step leaves ther
    29:**The approved order.** When the brief's candidates are headed `in the order the person
    32:WAVE lines follow it, and you hold a seed back only with a WAITS or LEAVE line saying why (a file
    34:script refuses WAVE lines out of the approved order, naming the pair.
    123:**Writes before a WAIT.** Nine, each a named exception to confirm-before-writing: ship's `base` and
    300:`review_rounds_of()`), are the three writes made with no WAIT outside the nine above, since each is

### Call 5

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o 'and the named `decide` seeds\|--begin --ranking <hash>`\|out of the approved order' | sort -u; uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8 2>&1 | head -30
Exit: 0
Output:
        "level": 2
      },
      "config": {
        "enabled": true,
        "parallel": 3,
        "wait": 30,
        "debt": 40,
        "risk": 30,
        "guards": [
          "AGENTS.md",
          ".sdlc/REVIEW.md",
          "defaults/",
          "templates/",
          ".claude-plugin/",
          ".claude/settings.json",
          "scripts/trackers/",
          "check.sh",
          ".github/workflows/",
          "scripts/closing.py",
          "plugins/factory/scripts/landing.py",

## Run 2

Session: 4a61fbfe-3327-41cb-82a9-83e9cccea274
Task: mend
Replaced: 0d78eb60815f5166

### Call 1

Command:
    ls .sdlc/work/513-autopilot-takes-scoped-seeds .sdlc/work/513-autopilot-takes-scoped-seeds/build; sed -n 1,80p .sdlc/work/513-autopilot-takes-scoped-seeds/intent.md
Exit: 0
Output:
      one staying out, the ranking shown in `shown`, `--begin` refusing a changed ranking, and the
      register unchanged by a run.

    ## Adds or removes

    It adds a way into autopilot's pool (named seeds from the `decide` group) and a provisional ranking
    the person approves at the WAIT. The `ready`/`decide` split stays as it is: it is still right for a
    run with no named seeds, and for `status`. Marking each seed `Priority: high` in the register would
    do the job without any of this, but it records the wrong thing as the person's word ("urgent"
    rather than "in tonight's scope") and outlives the run. So the ranking belongs to the run.

    ## Affected

    - **Area:** the factory's autopilot: its candidates, its preview and WAIT, its begin, the planner's
      brief and the summary.
    - **Files & components:** `plugins/factory/scripts/autopilot.py` (`candidates()`, `preview()`,
      `preview_question()`, `begin_refusals()`, `wave_brief()`, `write_summary()`),
      `plugins/factory/skills/autopilot/SKILL.md` (Step 1 drafts the ranking, Step 2's answers),
      `plugins/factory/agents/autopilot-planner.md` (the ranking as its order), the factory README's
      *Autopilot* and its tests.

### Call 2

Command:
    cat .sdlc/work/513-autopilot-takes-scoped-seeds/checks.md; grep -n "^## \|R[0-9]" .sdlc/work/513-autopilot-takes-scoped-seeds/spec.md | head -40; head -30 .sdlc/work/513-autopilot-takes-scoped-seeds/build/round-1.gate.md; ls .sdlc/reports 2>/dev/null; echo $SDLC_CPUS
Exit: 0
Output:
    Seconds: 270.7
    Waited: 75.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    notes.md
    1

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8
Exit: 0
Output:
          "unread": 1,
          "pushed": 2.0,
          "stacked": 1.5
        }
      },
      "candidates": [],
      "ranking": {
        "path": ".sdlc/reports/autopilot-ranking.md",
        "needed": false,
        "hash": null,
        "lines": [],
        "problems": []
      },
      "question": null,
      "shown": "Goal:\n- none: no milestone or theme has a candidate within the bounds\n- another goal is a new --preview with --goal <it>, and this question asked again\nBounds:\n- seeds: 2026-12-21-8; themes: any\n- dollar cap: $None; hours:
      "warnings": [
        "no goal: state one with --goal"
      ],
      "land_auto": true
    }

### Call 4

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -n 1 -k "ranking or unranked or named or summary or preview or begin"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................................                  [100%]
    55 passed in 27.72s

### Call 5

Command:
    sed -n 16,75p .sdlc/work/513-autopilot-takes-scoped-seeds/spec.md
Exit: 0
Output:
        - `--ranking` with no file
        - a file whose hash differs (`the ranking changed since the preview showed it: run --preview again and ask again`)
        - a ranking with problems against the candidates now

        Each case is a new row in `test_autopilot_begin_refusals`.
    11. **On success, `--begin` takes the file into the run's state.** `--begin` writes the ranking's lines into the state as `ranking` and prints them, then removes `RANKING_FILE`, so no later preview reads a stale one. With no ranking it writ
    12. **The planner is given the approved order.** Under a ranking, `wave_brief()` titles the candidates `## Candidates, in the order the person approved`. Each line carries its priority, its source and its why, and one line says: open them i
    13. **The planner can't reorder silently.** Under a ranking, `read_plan()` refuses WAVE lines whose seeds don't follow the candidates' order. The refusal says `WAVE <b> comes before <a>, out of the approved order: keep the order, or hold <a
    14. **The register is never written.** A run under a ranking (`--begin`, one `plan_wave()` and `open_wave()` with stand-in replies, then `end_run()`) leaves `.sdlc/work/inbox.md` byte for byte as it was. No `Priority:` line is added, change
    15. **The summary lists the ranking it ran under.** `summary()` returns `ranking`, the state's lines or an empty list. `summary.md` gets a `## Ranking` section after `## Goal`: each line as the preview showed it, or `- none: the candidates
    16. **The skill drafts the ranking the script reads.** `plugins/factory/skills/autopilot/SKILL.md` says:
        - Step 1: when `--preview`'s `ranking.needed` is true, or the person named seeds, the session drafts the ranking from its reading of the person's instruction. It covers every candidate, gives each a priority and whether the person named
        - Step 2: `change the ranking` is a dialog answer that approves nothing. The session asks what to change, rewrites the file, runs `--preview` again and asks again.
        - Step 3: the session passes `--ranking <ranking.hash>`.

        `test_the_skill_drafts_the_ranking_the_script_reads` fails if the skill's path isn't `RANKING_FILE.as_posix()`, or if any of the three is missing. `test_autopilot_grants_no_other_skills_writes` still passes unchanged: no `Write` in `all
    17. **The docs say it.** These are acceptance checks, each a `## ` section of the change's `checks.md`:
        - `planner-reads-the-ranking`: `plugins/factory/agents/autopilot-planner.md` names the approved order and the WAITS/LEAVE rule.
        - `readme-autopilot-takes-named-seeds`: the factory README's *Autopilot* (*What it takes*, *How it plans*) names the named `decide` seeds, `autopilot-ranking.md`, `--ranking` and the order check.
        - `agents-md-ninth-write`: AGENTS.md's *Writes before a WAIT* lists the ranking file and counts nine.

### Call 6

Command:
    grep -c "2026-12-21-8" .sdlc/work/inbox.md; grep -c "in the order the person approved" plugins/factory/agents/autopilot-planner.md; grep -c "Nine, each a named exception" AGENTS.md; grep -c "autopilot-ranking.md" plugins/factory/README.md
Exit: 0
Output:
    1
    0
    1
    1

### Call 7

Command:
    grep -n -B1 -A8 "2026-12-21-8" .sdlc/work/inbox.md | head -30; tr -s '[:space:]' ' ' < plugins/factory/agents/autopilot-planner.md | grep -o "in the order the person approved\|only with a WAITS or LEAVE line saying why\|out of the approved order"
Exit: 0
Output:
    115-
    116:## [2026-12-21-8] [idea] Autopilot takes unranked seeds the person scoped in, under a provisional ranking they approve
    117-
    118-Autopilot only builds seeds someone has ranked (high priority, a bug, a milestone, a series,
    119-nits), so an unranked idea is never a candidate, even when the person names it in the run's seeds.
    120-On 2026-12-21 that made a run scoped to nine named seeds find no candidates. Let the run's scope
    121-bring a seed in whatever its rank: the seeds the person names, or those the supervisor judged in
    122-scope from the person's instruction in their conversation. The ranking stays a requirement: for
    123-each seed taken in that no one has ranked, the supervisor proposes a provisional ranking, its
    124-order and a priority with a line on why, from its understanding of the instruction. Autopilot's
    in the order the person approved
    only with a WAITS or LEAVE line saying why
    out of the approved order

