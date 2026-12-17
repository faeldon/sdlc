# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 496ffa39-fae5-4401-bfe0-fdfbb6207482
Task: land-review

### Call 1

Command:
    ls .sdlc/work/430-ask-what-a-change-could-remove .sdlc/work/430-ask-what-a-change-could-remove/build; cat .sdlc/work/430-ask-what-a-change-could-remove/intent.md; git diff --stat 57ff31a2ec6fb28a6025e5135267b3e70d9e8725...HEAD
Exit: 0
Output:
     .../runs/spec-draft.md                             |  117 ++
     .../runs/spec-questions.md                         |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../430-ask-what-a-change-could-remove/spec.md     |  117 ++
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   21 +
     guide/process.md                                   |   10 +
     plugins/factory/agents/intent-writer.md            |    2 +
     plugins/factory/agents/spec-writer.md              |    2 +
     plugins/factory/skills/build/SKILL.md              |    5 +-
     scripts/indicators.py                              |   89 ++
     scripts/retro.py                                   |  185 ++-
     skills/intent/SKILL.md                             |    3 +
     skills/retro/SKILL.md                              |   12 +
     templates/intent.md                                |    6 +
     templates/spec.md                                  |    3 +-
     tests/test_config_resolution.py                    |    3 +-
     tests/test_retro.py                                |  185 +++
     54 files changed, 3733 insertions(+), 14 deletions(-)

### Call 2

Command:
    cat .sdlc/work/430-ask-what-a-change-could-remove/checks.md; cat .sdlc/work/430-ask-what-a-change-could-remove/build/land-1.md; sed -n 1,200p .sdlc/work/430-ask-what-a-change-could-remove/spec.md
Exit: 0
Output:
    - **Skills.** The `retro` and `intent` skills gain prose only: no new bash command, so no new `Bash(...)` rule, and no new config key read. The WAITs are unchanged.

    ## Alternatives rejected

    - **A refusal or required field when the section is empty.** The intent rules it out ("no new required field and no new refusal"), and it would be exactly the kind of addition this change asks the loop to question.
    - **Putting the prompt inside `## Problem` or `## Affected`.** Problem must stay free of solutions ("a problem, not a solution in disguise"). Affected is not written by the factory's drafts, so a bullet there would leave them a half-section
    - **Stating the principle under *Push-backs at Stage 1*.** This repo's own answer to that block replaces the guide's, so the principle would never be read here.
    - **A new prompt in `defaults/SDLC.md`** asking each host for its hotspots. Every host would face a new setup question and a `drift` entry for an optional answer. A host can already add a block under the guide's heading.
    - **Grouping repeat patches by the seeds' `Theme:`.** Themes name an area (`retro`, `factory`), so every change in an area would make a "run". Grouping by function from diff hunk headers was rejected too: git's default funcname guess often
    - **Counting `start`'s refusals from `factory.py`'s text** (the `refusals"].append(` call sites). That is a count of code shape, not of rules, and no record says which refusal fired. Making them countable would mean naming each refusal in a
    - **Tests in the suite pinning the template's and the brief's wording**, as the intent's Outcome asks. A sentence like that breaks only through a deliberate revert, so the process doc's *Acceptance* sends it to `checks.md`. See the question

    ## Verification

    - `./check.sh`: ruff and the formatter are clean, pytest reports the new `tests/test_retro.py` tests passing with no failures and nothing collected as zero, and `claude plugin validate --strict` passes.
    - `uv run --quiet --script scripts/sdlc.py drift`, from the change's checkout, reports nothing.
    - `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem on any open change.
    - Each `checks.md` section exits 0 (ship's `accept`, or the factory's `precheck` and `accept`).
    - `uv run --quiet --script scripts/sdlc.py retro | python -c 'import json,sys; print(json.load(sys.stdin)["simplicity"]["subtraction"])'` prints `repeats`, `chains` and `rules`, each count beside its `n`. In this repo, `rules` includes the
    - The person's own: `sdlc.py run-cases` for the `intent` and `retro` skills' cases, which is a paid run. Then, at the next `/sdlc:retro`, read whether the Process pass's `Rethink` seeds name runs the person recognises, such as the user-only

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py retro > /tmp/r430.json 2>/tmp/r430.err; echo $?; python3 -I -c 'import json;d=json.load(open("/tmp/r430.json"));s=d["simplicity"]["subtraction"];print(json.dumps(s,indent=1)[:2500]);print([u for u in d["unmeasured"]][:20] if "unmeasured" in d else "")'
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py drift; echo $?
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/430-ask-what-a-change-could-remove/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }
    0

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py -k "subtraction or repeat or chain or rules or unmeasured or simplicity" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 18.20s

### Call 6

Command:
    for f in 'grep -q "^## Adds or removes$" templates/intent.md' ; do :; done; grep -q 'simplicity.subtraction' skills/retro/SKILL.md && grep -q Rethink skills/retro/SKILL.md; echo $?; grep -c 'What a change could remove instead' guide/process.md .sdlc/SDLC.md defaults/SDLC.md; grep -q 'simplicity.subtraction' docs/REFERENCE.md; echo $?
Exit: 0
Output:
    0
    guide/process.md:1
    .sdlc/SDLC.md:0
    defaults/SDLC.md:0
    0

### Call 7

Command:
    grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath' && tr -s '[:space:]' ' ' < templates/spec.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && grep -q 'Adds or removes' skills/intent/SKILL.md plugins/factory/agents/intent-writer.md plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < scripts/sdlc.py | grep -qF '"headings": ("Problem", "Outcome", "Open questions"),' && ! grep -q 'Adds or removes' scripts/sdlc.py; echo $?
Exit: 0
Output:
    0

## Run 2

Session: a0299646-ba70-48c3-b20a-742016e5b7c6
Task: land-mend
Replaced: aa8caac11435d8e6

### Call 1

Command:
    grep -q 'simplicity.subtraction' skills/retro/SKILL.md && grep -q Rethink skills/retro/SKILL.md; echo $?; grep -c 'What a change could remove instead' guide/process.md .sdlc/SDLC.md defaults/SDLC.md; grep -q 'simplicity.subtraction' docs/REFERENCE.md; echo $?
Exit: 0
Output:
    0
    guide/process.md:1
    .sdlc/SDLC.md:0
    defaults/SDLC.md:0
    0

### Call 2

Command:
    grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath' && tr -s '[:space:]' ' ' < templates/spec.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && grep -q 'Adds or removes' skills/intent/SKILL.md plugins/factory/agents/intent-writer.md plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < scripts/sdlc.py | grep -qF '"headings": ("Problem", "Outcome", "Open questions"),' && ! grep -q 'Adds or removes' scripts/sdlc.py; echo $?
Exit: 0
Output:
    0

### Call 3

Command:
    grep -rn -i 'what a change could remove' .sdlc/work/430-ask-what-a-change-could-remove/spec.md .sdlc/work/430-ask-what-a-change-could-remove/intent.md | head -20
Exit: 0
Output:
    .sdlc/work/430-ask-what-a-change-could-remove/intent.md:18:# 430 — The loop asks what a change could remove, not only what it adds
    .sdlc/work/430-ask-what-a-change-could-remove/spec.md:9:# 430 — The loop asks what a change could remove, not only what it adds · spec
    .sdlc/work/430-ask-what-a-change-could-remove/spec.md:24:5. R5. `guide/process.md` states the principle once, in a block of its own under *Stage 1 — Plan*: `#### What a change could remove instead`. The block says that a rule, field, check,
    .sdlc/work/430-ask-what-a-change-could-remove/spec.md:70:**The principle, stated once.** A new `#### What a change could remove instead` block goes in `guide/process.md` under *Stage 1 — Plan*, after *Push-backs at Stage 1*. A separate head

