# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c383c1d-8484-4355-a1e8-1964591518c7
Task: land-review

### Call 1

Command:
    ls .sdlc/work/552-cut-supervisor-prose .sdlc/work/552-cut-supervisor-prose/build; git diff --stat b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD | tail -20; cat .sdlc/work/552-cut-supervisor-prose/intent.md
Exit: 0
Output:
    ## Affected

    - **Area:** the factory's supervisor: its build skill and its orienting prompt.
    - **Files & components:** `plugins/factory/skills/build/SKILL.md` and its side files, `plugins/factory/prompts/orienting.md`, the tests that pin their text (`tests/test_skills.py`, `tests/test_supervisor.py`, and the factory's tests reading
    - **Downstream:** every supervisor session, in this repo and in any host with the factory: the skill is the contract for when it asks and what it runs. The skills' cases in `evals/` that drive the build skill read it too.
    - **Contracts:** each WAIT step (what it approves, and when), which the process doc makes always Tier 2; the skills' invariants in AGENTS.md (one WAIT heading, `AskUserQuestion` with 2–4 answers, previews, narrow `allowed-tools`, side files

    ## Constraints

    - No WAIT is loosened, moved or reworded beyond what the script prints for it: the question stays `start`'s, asked literally.
    - No guard the skill names is dropped: refusals stop, `HEAD` moving stops, a mend is once a round, nothing is committed.
    - The person's update layout stays `/sdlc:status`'s Step 3 and its `factory.md`: this change points at them, never restates or changes them.
    - Built after 550 lands, so the two M36 removals are watched one at a time.

    ## Open questions

    - ~~Which of `orienting.md`'s sections the supervisor still needs that no script prints?~~ Resolved: six one-line facts stay; the picks, *Noise to filter* and *Claude Code's own features* go (spec R8, R9).
    - ~~Does a side file whose condition rarely holds (`park.md`, `rerun.md`) fold into one?~~ Resolved: no, each keeps its own file (spec R6).
    - ~~Should `start` or `verdicts` print a field that replaces a paragraph?~~ Resolved: no, they already word the question and name the step (spec R11).
    - ~~Is a skills' case in `evals/` run on the build skill?~~ Resolved: none drives it; the new guard and command tests are the evidence (spec R4, R5).

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/.sdlc/work/552-cut-supervisor-prose && cat checks.md; cat build/round-2.gate.md | head -30; cat build/round-2.behaviour.evidence.md | head -40; grep -n "^R[0-9]*\|^- \*\*R\|^## " spec.md | head -50
Exit: 0
Output:
    Exit: 75
    Output:
        552-cut-supervisor-prose: memory held outside the factory stayed short for 304.5s, so the command didn't run
    16:## Requirements
    20:R1. `plugins/factory/prompts/orienting.md` is at most 6,000 bytes, under half of the base's 12,509. A new test in `tests/test_skills.py`, `test_the_supervisor_s_prose_stays_under_its_budgets`, fails above that.
    22:R2. The build skill's eight files together are at most 62,500 bytes, under two thirds of the base's roughly 95,000. The same test fails above that. Its docstring records the base's and the new sizes, as 508's budget test does.
    24:R3. The build entry of `FACTORY_BUDGETS` in `tests/test_skills.py` drops from 51,000 to the new `SKILL.md` size rounded up to the next 500. The existing `test_the_factory_build_and_land_skills_stay_under_their_budgets` then fails if `SKI
    26:R4. Every guard in the *Guards kept* table below is still in the file it is in today, in the same words. A new test, `test_the_build_skill_keeps_its_guards`, holds the table, reads each file with its lines joined, and fails naming the fi
    28:R5. The build skill's bash blocks run the same `factory.py` commands as the base's, none dropped and none added. A new test, `test_the_build_skill_runs_the_same_commands`, compares the set of commands in the blocks with a list written fr
    30:R6. Each side file is still read on the condition that reads it today. `test_the_build_skill_keeps_its_guards` holds the opening words of each condition in `SKILL.md`, listed under *Conditions kept* below.
    32:R7. The existing tests pass with nothing they assert removed or loosened. The gate runs them. A `checks.md` section, *Tests only tightened*, fails if the diff touches a file under `tests/` other than `tests/test_skills.py`, or removes an
    34:R8. `orienting.md` still names the four reads that start an update (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`). It still points to the layout's two files, `skills/status/SKILL.md` and `skills/
    36:R9. `orienting.md` no longer holds the sections *The order of picks*, *One change or several*, *Landing now or waiting*, *Noise to filter*, *Status is one input* and *Claude Code's own features*. A `checks.md` section, *Orienting's weigh
    38:R10. The factory README's *The supervisor keeps you oriented* paragraph and the `orienting` entry in `docs/FEATURES.md` describe the file as it now stands, and neither says it weighs one change or several. A `checks.md` section, *The doc
    40:R11. No script changes: nothing under `scripts/` or `plugins/factory/scripts/`, and neither `skills/status/` nor `plugins/factory/skills/land/`. A `checks.md` section, *Prose alone*, fails if the diff touches one of those paths.
    73:## Design
    130:## Contracts touched
    139:## Alternatives rejected
    141:- **Rewriting the build skill from scratch.** Too much risk to the WAIT and the pinned text in one change. Cutting in place keeps the diff readable, one removal at a time.
    150:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose && B=b0ff63e07c6e21037f1ae56f07b0317c9b245b69; wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md | tail -12; git diff --name-only $B...HEAD -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; grep -n '^#' plugins/factory/prompts/orienting.md; grep -c 'one change or several' plugins/factory/README.md docs/FEATURES.md; uv run --group dev pytest -q -n 2 tests/test_skills.py -k "supervisor or guards or same_commands or budgets" 2>&1 | tail -5
Exit: 0
Output:
        1291 plugins/factory/skills/build/park.md
        2446 plugins/factory/skills/build/patch-round.md
        3321 plugins/factory/skills/build/rerun.md
        7113 plugins/factory/skills/build/seed.md
       31466 plugins/factory/skills/build/SKILL.md
        4355 plugins/factory/skills/build/words.md
       60688 total
    tests/test_skills.py
    1:# Keeping the person oriented
    7:## The goal
    12:## The reads
    25:## The update
    37:## What only this session knows
    plugins/factory/README.md:0
    docs/FEATURES.md:0
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 36.88s

### Call 4

Command:
    B=b0ff63e07c6e21037f1ae56f07b0317c9b245b69; git diff -U0 $B...HEAD -- tests/test_skills.py | grep '^-' | grep -v '^--- '; tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -oF -e 'sdlc.py status' -e 'factory.py sweep' -e 'factory.py train' -e 'factory.py instruct --list' -e 'factory.py sdlc-path' -e 'skills/status/SKILL.md' -e 'skills/status/factory.md'; git status --short | head
Exit: 0
Output:
    -FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    sdlc.py status
    factory.py sweep
    factory.py train
    factory.py instruct --list
    factory.py sdlc-path
    skills/status/SKILL.md
    skills/status/factory.md
     M .sdlc/work/552-cut-supervisor-prose/build/land-accept.md
     M .sdlc/work/552-cut-supervisor-prose/runs/land-step.md
     M .sdlc/work/552-cut-supervisor-prose/runs/land-times.jsonl
     M .sdlc/work/552-cut-supervisor-prose/runs/machine-use.jsonl
     M .sdlc/work/552-cut-supervisor-prose/runs/reviewer-behaviour.sessions
     M .sdlc/work/552-cut-supervisor-prose/runs/session-start.jsonl

## Run 2

Session: a67a8793-df26-4362-a2fa-0a2c3578a67d
Task: land-mend
Replaced: c38d8d9ff2e61a05

### Call 1

Command:
    git diff --name-only b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land
Exit: 0
Output:
    tests/test_skills.py

### Call 2

Command:
    git diff -U0 b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD -- tests/test_skills.py
Exit: 0
Output:
    +    "agent <id> --task spec",
    +    "start <id> --for build",
    +    "seed <id> --discard",
    +    "open-seed <id>",
    +    "tell <NNN> --to direction",
    +    "tell <NNN> --to direction --clarified",
    +    "tell <NNN> --to <D>",
    +    "instruct --list",
    +}
    +
    +
    +def test_the_build_skill_runs_the_same_commands() -> None:
    +    """552 R5: a cut to the build skill's prose drops no command it runs and adds none."""
    +    commands = _block_commands(_skill_text(BY_ID["sdlc-factory:build"]))
    +    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
    +    assert [c for c in commands if not c.startswith(script)] == []
    +    ran = {c.removeprefix(script) for c in commands}
    +    assert ran == BUILD_COMMANDS, ran ^ BUILD_COMMANDS
    +
    +

### Call 3

Command:
    ls .sdlc/work/552-cut-supervisor-prose .sdlc/work/552-cut-supervisor-prose/build 2>&1 | head -30; git diff --stat b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD | tail -15
Exit: 0
Output:
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
     .sdlc/work/552-cut-supervisor-prose/runs/unrun     |    0
     .sdlc/work/552-cut-supervisor-prose/spec.md        |  170 ++
     docs/FEATURES.md                                   |    2 +-
     plugins/factory/README.md                          |   20 +-
     plugins/factory/prompts/orienting.md               |  242 +-
     plugins/factory/skills/build/SKILL.md              |  485 +---
     plugins/factory/skills/build/answers.md            |  117 +-
     plugins/factory/skills/build/hold.md               |   87 +-
     plugins/factory/skills/build/park.md               |   41 +-
     plugins/factory/skills/build/patch-round.md        |   64 +-
     plugins/factory/skills/build/rerun.md              |   68 +-
     plugins/factory/skills/build/seed.md               |  195 +-
     plugins/factory/skills/build/words.md              |   55 +-
     tests/test_skills.py                               |  188 +-
     66 files changed, 5993 insertions(+), 997 deletions(-)

### Call 4

Command:
    wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md; cat .sdlc/work/552-cut-supervisor-prose/checks.md; tail -5 .sdlc/work/552-cut-supervisor-prose/build/round-2.gate.md
Exit: 0
Output:
    for f in plugins/factory/README.md docs/FEATURES.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -cF 'one change or several' | grep -qx 0 || { echo "$f"; exit 1; }
      grep -qF 'prompts/orienting.md' "$f" || exit 1
    done
    ```

    ## Prose alone

    R11: no script, and neither the status skill nor the land skill, is touched.

    ```sh
    test -n "$SDLC_BASE" || exit 1
    git diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1
    git ls-files --others --exclude-standard -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | grep -c . | grep -qx 0
    ```
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_skills.py -k "supervisor_s_prose or build_skill or factory_build_and_land" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 0.40s

### Call 6

Command:
    cd plugins/factory; for w in 'sdlc.py status' 'factory.py sweep' 'factory.py train' 'factory.py instruct --list' 'factory.py sdlc-path' 'skills/status/SKILL.md' 'skills/status/factory.md'; do tr -s '[:space:]' ' ' < prompts/orienting.md | grep -cF "$w"; done; grep -cE '^#+ (The order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Claude Code.s own features)' prompts/orienting.md; cd ../..; grep -c 'one change or several' plugins/factory/README.md docs/FEATURES.md; grep -c 'prompts/orienting.md' plugins/factory/README.md docs/FEATURES.md
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    0
    plugins/factory/README.md:0
    docs/FEATURES.md:0
    plugins/factory/README.md:1
    docs/FEATURES.md:1

## Run 3

Session: eecb7f25-6206-43be-b5a0-db5065422ffa
Task: land-reask
Replaced: c74a7df6a0e5578d

### Call 1

Command:
    ls .sdlc/work/552-cut-supervisor-prose .sdlc/work/552-cut-supervisor-prose/reviews/* 2>&1 | head -40; cat .sdlc/work/552-cut-supervisor-prose/checks.md; git diff --stat b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD | tail -15
Exit: 0
Output:
    ```sh
    test -n "$SDLC_BASE" || exit 1
    git diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1
    git ls-files --others --exclude-standard -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | grep -c . | grep -qx 0
    ```
     .sdlc/work/552-cut-supervisor-prose/runs/unrun     |    0
     .sdlc/work/552-cut-supervisor-prose/spec.md        |  170 ++
     docs/FEATURES.md                                   |    2 +-
     plugins/factory/README.md                          |   20 +-
     plugins/factory/prompts/orienting.md               |  242 +-
     plugins/factory/skills/build/SKILL.md              |  485 +---
     plugins/factory/skills/build/answers.md            |  117 +-
     plugins/factory/skills/build/hold.md               |   87 +-
     plugins/factory/skills/build/park.md               |   41 +-
     plugins/factory/skills/build/patch-round.md        |   64 +-
     plugins/factory/skills/build/rerun.md              |   68 +-
     plugins/factory/skills/build/seed.md               |  195 +-
     plugins/factory/skills/build/words.md              |   55 +-
     tests/test_skills.py                               |  188 +-
     66 files changed, 5993 insertions(+), 997 deletions(-)

### Call 2

Command:
    cat .sdlc/work/552-cut-supervisor-prose/spec.md 2>/dev/null | head -120 || cat .sdlc/work/552-cut-supervisor-prose/intent.md
Exit: 0
Output:
       - Anything read outside the scripts says where and when it was read.
       - A command only the person can run carries `!`.
       - A version note or the `■ Setup` line is said once a session.

    **The build skill, file by file:**

    | Part | Goes | Stays |
    |---|---|---|
    | Overview | How decisions are settled and carried, which the approver and `decisions` do | The supervisor's role, where it ends, land before ship, the side-file rule, the `instruct --list` and `orienting.md` reads |
    | Step 0 | The account of each `start` and `config` field, how depth is chosen, how the gate queues, the measure behind each wait | The commands, both refusals, the short list of keys the tests read, `docs` joining on its own, `hold.first`
    | Step 1 | The file-by-file list of what the run writes, and the terms `details` and `preview` already print | The change's own words first, the design notes, the four checks on a draft and its one recheck, `fresh`'s result, and one sentenc
    | Step 2 | Nothing | All of it |
    | Step 3 | When each step applies and what each agent is told | A bullet per step with its command and guards, where a mend is allowed, findings told once |
    | Step 4 | The field-by-field report | What the person needs to land it, and the `ready` command |
    | `answers.md` | Each step's account of the edit the script makes | The exact opening words of each answer, who may give it, the commands |
    | `hold.md`, `park.md`, `rerun.md`, `patch-round.md` | Field lists, and what the README says of the record files | Commands, answers, reports and refusals |
    | `seed.md` | The list of `seed`'s, `start`'s and `open-seed`'s fields | The order S1 to S4, the intent's shape, the notes, the seed's answers, the discard |
    | `words.md` | Repeats of what `tell` refuses | The clarified-text dialog and its exact lines |

    **Order of work.** First write the R4, R5 and R6 tests and see them pass on the base's text. Then cut `orienting.md`, then `SKILL.md`, then the side files, running `tests/test_skills.py`, `tests/test_factory_docs.py`, `tests/test_factory_se

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose
    f=plugins/factory/prompts/orienting.md
    for words in 'sdlc.py status' 'factory.py sweep' 'factory.py train' 'factory.py instruct --list' 'factory.py sdlc-path' 'skills/status/SKILL.md' 'skills/status/factory.md'; do
      tr -s '[:space:]' ' ' < "$f" | grep -qF "$words" && echo "ok: $words" || echo "gone: $words"
    done
    grep -cE '^#+ (The order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Claude Code.s own features)' "$f"
    for g in plugins/factory/README.md docs/FEATURES.md; do
      tr -s '[:space:]' ' ' < "$g" | grep -cF 'one change or several'
      grep -cF 'prompts/orienting.md' "$g"
    done
    wc -c "$f"
    B=b0ff63e07c6e21037f1ae56f07b0317c9b245b69
    git diff --stat $B...HEAD -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | tail -2; echo "---"; git diff --name-only $B...HEAD -- tests
Exit: 0
Output:
    ok: sdlc.py status
    ok: factory.py sweep
    ok: factory.py train
    ok: factory.py instruct --list
    ok: factory.py sdlc-path
    ok: skills/status/SKILL.md
    ok: skills/status/factory.md
    0
    0
    1
    0
    1
        2521 plugins/factory/prompts/orienting.md
    ---
    tests/test_skills.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose
    B=b0ff63e07c6e21037f1ae56f07b0317c9b245b69
    git diff -U0 $B...HEAD -- tests/test_skills.py | grep '^-' | grep -v '^--- ' | grep -v '^-FACTORY_BUDGETS = ' | grep -c .
    cat .sdlc/work/552-cut-supervisor-prose/build/round-*.gate.md 2>/dev/null | tail -8
Exit: 0
Output:
    0
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

