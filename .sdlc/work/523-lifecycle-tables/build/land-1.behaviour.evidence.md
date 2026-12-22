# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 40062e25-b667-4f9f-98b8-5a4dfeec31ff
Task: land-review

### Call 1

Command:
    ls .sdlc/work/523-lifecycle-tables .sdlc/work/523-lifecycle-tables/build .sdlc/work/523-lifecycle-tables/reviews/* && git diff --stat 0475d744557bcb934f9a3cb90536189a48ff58a2...HEAD && git log --oneline 0475d744557bcb934f9a3cb90536189a48ff58a2..HEAD && echo $SDLC_CPUS
Exit: 0
Output:
     plugins/factory/README.md                          |   16 +-
     plugins/factory/scripts/factory.py                 |   84 +-
     plugins/factory/scripts/landing.py                 |    9 +-
     plugins/factory/scripts/parking.py                 |    3 +-
     plugins/factory/scripts/patch_round.py             |    8 +-
     plugins/factory/scripts/train.py                   |   10 +-
     scripts/closing.py                                 |   21 +-
     scripts/run_records.py                             |  143 +
     scripts/sdlc.py                                    |   68 +-
     tests/lifecycles.py                                |  243 +
     tests/test_deploy_lifecycle.py                     |  392 +
     tests/test_factory_agent.py                        |    4 +-
     tests/test_factory_seed.py                         |    3 +-
     tests/test_lifecycles.py                           |  160 +
     tests/test_patch_lifecycle.py                      |  114 +-
     tests/test_stage_lifecycle.py                      |  970 +++
     tests/test_train_lifecycle.py                      |  743 ++
     81 files changed, 14992 insertions(+), 169 deletions(-)
    076e68d9 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    1

### Call 2

Command:
    W=.sdlc/work/523-lifecycle-tables && cat $W/intent.md $W/checks.md $W/decision.md $W/build/land-1.gate.md $W/build/land-accept.md $W/findings.md
Exit: 0
Output:
    By: docs

    ## F10. [nit] [contract] it says `fresh` refuses a change a train still has to land, but one offered a patch round is reported `held` with exit 0; say `fresh` never moves its branch

    plugins/factory/README.md:796: it says `fresh` refuses a change a train still has to land, but one offered a patch round is reported `held` with exit 0; say `fresh` never moves its branch

    Evidence: plugins/factory/README.md:796
    Class: security review, round 2
    Disposition: fixed
    Reason: not raised again by a later round of its review
    By: security

    ## F11. [important] [context] it says that while a landing train still has the change to land, "`start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train".

    plugins/factory/README.md:796-798: it says that while a landing train still has the change to land, "`start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train". `fresh` usually doesn't. `cmd_fresh()` returns `state: h

    Evidence: plugins/factory/README.md:796-798
    Class: docs review, round 2
    Disposition: fixed
    By: docs

### Call 3

Command:
    cat .sdlc/work/523-lifecycle-tables/spec.md
Exit: 0
Output:
      change may go back to `build`, which nothing intends.

    ## Verification

    Run unattended:

    - `./check.sh`: green.
    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_patch_lifecycle.py
      tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
      tests/test_feature_map.py tests/test_modules.py`: all pass.
    - The same four lifecycle files with `--durations=15`, and the whole suite's time before and after.
      The build report gives both. The suite should grow by seconds; a file that adds more than about
      half a minute of test time gets its fixtures shared further.
    - For each guard in the tables, take one state out, run its test and see it fail on its assertion,
      then put it back. The build report lists them.

    The person's:

    - Look at the five diagrams in `docs/PROCESS.md` as GitHub renders them, the stages' most of all.
    - No paid run is needed: no skill or case changes.

### Call 4

Command:
    git diff 0475d744557bcb934f9a3cb90536189a48ff58a2...HEAD -- scripts plugins
Exit: 0
Output:
    <persisted-output>
    Output too large (36.5KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-523-lifecycle-tables/40062e25-b667-4f9f-98b8-5a4dfeec31ff/tool-results/b57kygndm.txt

    Preview (first 2KB):
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index d0e6122d..600250fd 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -766,7 +766,7 @@ in `/sdlc:status`.
     | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
     | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
     | `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an att
    -| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    +| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `shipped` or `dropped` | the n
     | `done` | `test` | nothing: the run has handed the change back | terminal |
     | `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, w

    ...
    </persisted-output>

### Call 5

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py --durations=15
Exit: 0
Output:
    ........................................................................ [ 66%]
    ........................................................................ [ 88%]
    ....................................                                     [100%]
    ============================= slowest 15 durations =============================
    8.11s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    5.87s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    4.01s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    3.73s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.93s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.65s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.hold_wait]
    1.59s call     tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does
    1.55s call     tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    1.51s call     tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.40s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    1.39s call     tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    1.38s call     tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    1.34s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    1.34s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    1.32s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    324 passed in 104.75s (0:01:44)

### Call 6

Command:
    S=$(mktemp -d) && echo $S && cd $S && git init -q -b main repo && cd repo && git config user.email a@b.c && git config user.name t && git commit -q --allow-empty -m init && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables && uv run --quiet --script $P/scripts/sdlc.py new --help; uv run --quiet --script $P/scripts/sdlc.py new reopen-drafts --tier 1 ; git worktree list
Exit: 0
Output:
    usage: sdlc.py new [-h] [--tier {1,2}] [--title TITLE] [--worktree]
                       [--base BASE]
                       slug

    positional arguments:
      slug           kebab-case name, e.g. reopen-drafts

    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)
      created  <tmp>/tmp.O5FnCTPxq4/repo/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/tmp.O5FnCTPxq4/repo/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    <tmp>/tmp.O5FnCTPxq4/repo  397df72 [main]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 7

Command:
    cd <tmp>/tmp.O5FnCTPxq4/repo && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; F="uv run --quiet --script $P/plugins/factory/scripts/factory.py"; S="uv run --quiet --script $P/scripts/sdlc.py"; I=.sdlc/work/001-reopen-drafts/intent.md; for st in test build test build design; do echo "== stage $st"; eval "$F stage 001 $st"; echo " exit $?"; grep '^stage' $I; done; echo == drop; eval "$S drop --help"; 
Exit: 0
Output:
     exit 1
    stage: plan
    == stage design
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
     exit 1
    stage: plan
    == drop
    usage: sdlc.py drop [-h] [--check] [id]

    positional arguments:
      id          the change, e.g. 023 (default: this checkout's)

    options:
      -h, --help  show this help message and exit
      --check     preconditions only, write nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 8

Command:
    cd <tmp>/tmp.O5FnCTPxq4/repo && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; uv run --quiet --script $P/scripts/sdlc.py new save-drafts --tier 1 --worktree && W=$PWD/.claude/worktrees/002-save-drafts && cd $W && I=.sdlc/work/002-save-drafts/intent.md && for st in test build design test design; do echo "== stage $st"; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 $st; echo " exit $?"; grep '^stage' $I; done; echo == drop; uv run --quiet --script $P/scripts/sdlc.py drop 002; echo "exit $?"; grep '^stage' $I; echo == ship; uv run --quiet --script $P/scripts/sdlc.py ship 002; echo "exit $?"; grep '^stage' $I; echo == stage build on dropped; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 build; echo "exit $?"; git status --short
Exit: 0
Output:
    ⚠  002-save-drafts/intent.md: template text left: `<Non-negotiables: what must not break, what must stay true. …`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `<Things you don't know yet. It's fine to commit an intent wi…`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `Stage 1. Resolve them in the spec or the plan, then close th…`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: ``- ~~The question?~~ Resolved: what you decided`. The strike…`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `a question closed in prose alone still reads as open.>`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `<**Tier 1 only** — delete this section for Tier 2, where spe…`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `sentences on the shape of the fix and which files change. If…`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
    ⚠  002-save-drafts/intent.md: template text left: `subsections, it's a Tier 2.>`. /sdlc:intent Step 5 — Create it (replace the template body) supplies it.
       Fix each and re-run; if you wrote it yourself rather than through the skill, ask the person to start the skill named. Not stamping.
    exit 1
    stage: test
    == stage build on dropped
    {
      "refusals": [
        "002-save-drafts is at stage: test, which this moves to nowhere, never to build"
      ]
    }
    exit 1
    ?? .sdlc/
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 9

Command:
    cd <tmp>/tmp.O5FnCTPxq4/repo/.claude/worktrees/002-save-drafts && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; I=.sdlc/work/002-save-drafts/intent.md; printf '\n## Dropped\n\nNot needed any more.\n' >> $I; uv run --quiet --script $P/scripts/sdlc.py drop 002; echo "exit $?"; grep '^stage' $I; git status --short; echo == ship; uv run --quiet --script $P/scripts/sdlc.py ship 002; echo "exit $?"; grep '^stage' $I; git status --short; echo == stage build; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 build; echo "exit $?"; grep '^stage' $I
Exit: 0
Output:
        "add",
        "commit"
      ],
      "worktree": "<tmp>/tmp.O5FnCTPxq4/repo/.claude/worktrees/002-save-drafts"
    }
    exit 0
    stage: dropped
    == ship
    ⚠  002-save-drafts is dropped: /sdlc:close 002 records it. Not stamping.
    exit 1
    stage: dropped
    == stage build
    {
      "refusals": [
        "002-save-drafts is at stage: dropped, which this moves to nowhere, never to build"
      ]
    }
    exit 1
    stage: dropped
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 10

Command:
    grep -n -E "_LIFECYCLE|test_stage_lifecycle|test_lifecycles|[Ll]ifecycle tables|patch round's states" AGENTS.md docs/CONTRIBUTING.md plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:94:and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    AGENTS.md:97:and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    AGENTS.md:98:`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    AGENTS.md:101:CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    AGENTS.md:182:by `DEPLOY_LIFECYCLE`'s `closes`).
    AGENTS.md:387:which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.
    docs/CONTRIBUTING.md:221:### The lifecycle tables
    docs/CONTRIBUTING.md:228:| `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
    docs/CONTRIBUTING.md:229:| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    docs/CONTRIBUTING.md:230:| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:231:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:232:| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
    docs/CONTRIBUTING.md:248:- **`tests/test_lifecycles.py`**, over every table: each name is a declared state or a real command
    docs/CONTRIBUTING.md:259:A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
    docs/CONTRIBUTING.md:260:calls, and `tests/test_lifecycles.py` shows each of them failing on a sample.
    plugins/factory/README.md:769:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `
    plugins/factory/README.md:1705:`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    plugins/factory/README.md:1706:`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    plugins/factory/README.md:1707:`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and

