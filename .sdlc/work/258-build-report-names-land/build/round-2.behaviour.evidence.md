# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ec7d24a1-6ed5-474c-97c5-008559f5cbd3
Task: review

### Call 1

Command:
    grep -n -i "ready to\|ship them\|ready\b" plugins/factory/README.md | head -30; cat .sdlc/work/258-build-report-names-land/build/round-2.gate.md 2>/dev/null | head -5; ls .sdlc/work/258-build-report-names-land/build | head -20
Exit: 0
Output:
    635:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    636:waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.
    669:**What it takes.** The register's ready seeds within the bounds and the goal, in `next_up`'s
    703:the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    724:  ux reviewers were already in its rounds, so only the model could see more.
    752:`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    sed -n 70,74p plugins/factory/README.md; sed -n 750,753p plugins/factory/README.md; ls .sdlc/work/258-build-report-names-land; grep -n "ready to ship\|ready to land" plugins/factory/scripts/factory.py plugins/factory/skills/*/SKILL.md | head
Exit: 0
Output:
      decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
      the supervisor says it's ready to land. Ask it what's ready, and it lists every such change in
      the order to land them, a change after what it `depends_on`, with the others that touch the same
      paths. The supervisor never ships: you land them.
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    build
    intent.md
    notes.md
    reviews
    runs
    plugins/factory/skills/build/SKILL.md:50:ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    plugins/factory/skills/build/SKILL.md:532:## Step 4 — Report it ready to land
    plugins/factory/skills/build/SKILL.md:534:Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    plugins/factory/skills/decide/SKILL.md:45:  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    plugins/factory/scripts/factory.py:6713:    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
    plugins/factory/scripts/factory.py:6723:    "the changes ready to ship, in the order to ship them",

### Call 3

Command:
    cat .sdlc/work/258-build-report-names-land/checks.md 2>/dev/null
Exit: 1
Output:

## Run 2

Session: defa1d9c-d8b3-4c47-b673-96161ec9887b
Task: mend

### Call 1

Command:
    grep -n "ready to ship\|ready to land" plugins/factory/scripts/factory.py plugins/factory/skills/build/SKILL.md plugins/factory/skills/decide/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    plugins/factory/skills/decide/SKILL.md:45:  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    plugins/factory/scripts/factory.py:6713:    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
    plugins/factory/scripts/factory.py:6723:    "the changes ready to ship, in the order to ship them",
    plugins/factory/skills/build/SKILL.md:50:ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    plugins/factory/skills/build/SKILL.md:532:## Step 4 — Report it ready to land
    plugins/factory/skills/build/SKILL.md:534:Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,

### Call 2

Command:
    cat .sdlc/work/258-build-report-names-land/build/round-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/258-build-report-names-land/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cat .sdlc/work/258-build-report-names-land/checks.md
Exit: 1
Output:
    [31m[bat error][0m: '.sdlc/work/258-build-report-names-land/checks.md': No such file or directory (os error 2)

### Call 4

Command:
    git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    grep -n "sdlc:ship\|sdlc-factory:land" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check
    50:ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    51:order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
    161:with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    234:without running it, which `/sdlc:ship` does under a prompt.
    481:   - **`approve`**: first carry what's unresolved into the notes, so `/sdlc:ship` must give each a
    547:nothing is committed, and end by naming the next step: `/sdlc-factory:land <NNN>`, from the main
    548:checkout, an ESCALATE included, whose signals its one question shows; `/sdlc:ship <NNN>`, from the
    561:`/sdlc-factory:land`, from the main checkout, takes them as one batch in
    563:`- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
    568:- Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
    569:  `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/skills/build/SKILL.md
     M tests/test_skills.py
    ?? .sdlc/work/258-build-report-names-land/

### Call 7

Command:
    grep -n "def test_.*step_4\|def test_.*land.*ship\|def test_build.*report" tests/test_skills.py
Exit: 0
Output:
    2564:def test_the_build_report_names_land_before_ship() -> None:

### Call 8

Command:
    uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.05s

### Call 9

Command:
    git diff plugins/factory/README.md
Exit: 0
Output:
    @@ -57,7 +57,7 @@ reviewing, and deciding whether to escalate.
                     builder plans and builds, in its own session                    in order      (WAIT)
                     reviewers, in rounds, at the diff's depth                       (WAIT)
                     arbiter weighs what they ask for; builder reworks what it keeps
    -                approver: READY or ESCALATE → "ready to ship"
    +                approver: READY or ESCALATE → "ready to land"
     ```

     - **`/sdlc-factory:build NNN`**, the **supervisor** (Tier 2 at `stage: plan` or `design`, Tier 1
    @@ -69,8 +69,8 @@ reviewing, and deciding whether to escalate.
       the agents, each one's model, the round limit, the permission mode the agents run in and the most
       agent runs it can take. Then the change runs unattended, except to ask you about a blocking
       decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
    -  the supervisor says it's ready to ship. Ask it what's ready, and it lists every such change in
    -  the order to ship them, a change after what it `depends_on`, with the others that touch the same
    +  the supervisor says it's ready to land. Ask it what's ready, and it lists every such change in
    +  the order to land them, a change after what it `depends_on`, with the others that touch the same
       paths. The supervisor never ships: you land them.
     - **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
       defaults, one at a time, each with its background, the default, the alternatives the agent

