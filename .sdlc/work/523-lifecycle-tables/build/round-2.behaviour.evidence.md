# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6cf89368-d9a4-4ad4-b2aa-5e574991008f
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; ls .sdlc/work/523-lifecycle-tables .sdlc/work/523-lifecycle-tables/*; git log --oneline -8; git status --short; echo $SDLC_CPUS
Exit: 75
Output:
    523-lifecycle-tables: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; ls .sdlc/work/523-lifecycle-tables .sdlc/work/523-lifecycle-tables/*; git log --oneline -8; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables/.sdlc/work/523-lifecycle-tables; cat intent.md spec.md checks.md
Exit: 0
Output:
    - Look at the five diagrams in `docs/PROCESS.md` as GitHub renders them, the stages' most of all.
    - No paid run is needed: no skill or case changes.

    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## the docs name each table

    The docs name each table by hand, in prose no test reads, so only an edit that takes the name out
    fails it.

    ```sh
    grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q "patch round's states" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -q TRAIN_LIFECYCLE do
    ```

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables/.sdlc/work/523-lifecycle-tables; cat build/round-2.gate.md build/round-2.md runs/owed.md; ls reviews/round-1; cat reviews/round-1/behaviour.md; ls decisions.md 2>/dev/null && cat decisions.md
Exit: 1
Output:
    - I read the build skill's and autopilot's `stage` calls against the new table and found none that it now refuses. The patch round's instructions leave the stage alone.
    - The suite's result for this round is the gate record, `build/round-1.gate.md`: PASS, with `Scope: round`.

    **`checks.md`**
    - *the docs name each table*: I expect it to pass. I read this in the diff and did not run it.
      - `docs/CONTRIBUTING.md` now has the heading *The lifecycle tables*, naming all five tables, `test_stage_lifecycle` and `test_lifecycles`. The old *A patch round's states* heading is gone.
      - `AGENTS.md` names all five tables.
      - The factory README names the stage, patch, train and member tables.

    **Not run**
    - How GitHub renders the five diagrams in `docs/PROCESS.md` is still the person's check.
    - The whole suite's time before and after was not measured here.

    ## Evidence

    ```
    $ cd <path-to-clone> && uv run --group dev pytest -q -n 1 --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_modules.p
    $ cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/pl
    $ cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>; printf '\n## Dropped\n\nNot needed any more.\n' >> .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/
    ```

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && cat .sdlc/work/523-lifecycle-tables/build/round-2.gate.md | head -20; cat .sdlc/work/523-lifecycle-tables/build/round-2.md
Exit: 0
Output:
    ## Test runs

    - The five lifecycle test files: 129 passed.
    - The docs, skills, modules, gate and decisions test files: 1124 passed.
    - The acceptance check, `ruff format --check` and `ruff check` pass.
    - A search of the docs finds none of the old claims.

    There are no decisions to raise, and nothing is left in `notes.md`.

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_deploy_lifecycle.py tests/test_patch_lifecycle.py
    $ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_factory_gate.py tests/test_factory_decisions.py
    $ uv run --quiet --script scripts/sdlc.py accept 523
    $ uv run --group dev ruff format --check .
    $ uv run --group dev ruff check .
    $ ! git grep -n -e "Nothing but the stage is stored" -e "but a change's stage is stored" -e "never holds a list of its own" -e "no guarded function holds" -- docs AGENTS.md README.md plugins/factory/README.md
    ```

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && grep -n -e "def cmd_stage" -e "_LIFECYCLE\[" -e "def cmd_fresh" -e "def train_refusal\|def live_in_train\|live in a train\|def .*train.*refus" plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    395:    s for s in run_records.STAGE_LIFECYCLE["states"]
    396:    if any((to, by) == (s, "stage") for _, to, by in run_records.STAGE_LIFECYCLE["transitions"])
    401:STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}
    2465:HOLDS = run_records.STAGE_LIFECYCLE["holds"]
    2561:def train_refusal(root: Path, folder: Path) -> str | None:
    2569:    if at in run_records.MEMBER_LIFECYCLE["builds"]:
    6991:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    10920:def cmd_fresh(root: Path, ident: str) -> int:

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && grep -n -B3 -A3 -e "but a change's stage\|A change's stage is stored" docs/PROCESS.md; grep -n -A4 "stage is stored" docs/CONTRIBUTING.md; grep -n -A3 "are where their states" AGENTS.md
Exit: 0
Output:
    98:`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    99-moves and guards are declared. A guard a table names is read from it, never listed again inline; a
    100-command with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    101-CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an

### Call 8

Command:
    grep -n -i "stored" docs/PROCESS.md docs/CONTRIBUTING.md; sed -n 2558,2585p plugins/factory/scripts/factory.py; sed -n 6991,7045p plugins/factory/scripts/factory.py; sed -n 10920,10975p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if stage == "build":
            out.update(state="held", reason=(
                f"{folder.name} stopped part way at stage: build: its rounds were gated and reviewed "
                "on the base they had, so it resumes there, and landing rebases and gates it again"
            ))  # fmt: skip
            return emit(out)
        stages = run_records.STAGE_LIFECYCLE
        if stage in stages["patches"] and patch_round.patch_offer(root, folder, stage)[0] is not None:
            # 456 R9: a patch round builds on the branch as its rounds left it, as a stopped run does.
            out.update(state="held", reason=(
                f"{folder.name} takes a patch round at stage: {stage}: its rounds were gated and "
                "reviewed on the base they had, so it is patched there, and landing rebases and gates "
                "it again"
            ))  # fmt: skip
            return emit(out)
        if stage in run_records.starts_from(stages, "restart") and tier in (1, 2):
            restart, why = restart_state(folder)
            if restart is None:
                return refuse(why)
        elif (tier, stage) not in STARTS["build"]:

### Call 9

Command:
    sed -n 105,115p docs/PROCESS.md; sed -n 236,247p docs/CONTRIBUTING.md; sed -n 10975,11000p plugins/factory/scripts/factory.py
Exit: 0
Output:
        state, undo, why = fresh_branch(root, folder.name, out["base"])
        if why:
            return refuse(why)
        out.update(state=state, undo=undo)
        out["head"] = _git(root, "rev-parse", "--short", "HEAD")
        return emit(out)


    @command(
        "fresh",
        "bring the change's branch up to the base before a run",
        arg("id"),
    )
    def cli_fresh(root: Path, args) -> int:
        return cmd_fresh(root, args.id)


    @memo_call
    def cmd_sdlc_path() -> int:
        path, why = sdlc_path()

### Call 10

Command:
    uv run --group dev pytest -q -n 2 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 44%]
    ........................................................................ [ 66%]
    ........................................................................ [ 88%]
    ....................................                                     [100%]
    324 passed in 59.82s

### Call 11

Command:
    git diff -U1 -- docs/CONTRIBUTING.md AGENTS.md plugins/factory/README.md; S=$(mktemp -d); echo $S; uv run --quiet --script scripts/sdlc.py new --help
Exit: 0
Output:
    -rules: change a rule
    +`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    +`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    +`docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
     there, not here.
    <tmp>/tmp.LyUV80lvpk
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

### Call 12

Command:
    cd <tmp>/tmp.LyUV80lvpk && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; git init -q -b main . && mkdir .sdlc && : > .sdlc/config.toml && git add -A && git commit -qm init && uv run --quiet --script "$P"/scripts/sdlc.py new reopen-drafts --tier 1; git add -A; git commit -qm new; git status --short; grep -n stage: .sdlc/work/001-reopen-drafts/intent.md
Exit: 0
Output:
      created  <tmp>/tmp.LyUV80lvpk/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/tmp.LyUV80lvpk/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    6:stage: plan
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 13

Command:
    cd <tmp>/tmp.LyUV80lvpk && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "plan-to-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; printf '\n## Dropped\n\nNot needed any more.\n' >> .sdlc/work/001-reopen-drafts/intent.md; git commit -qam build; uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md
Exit: 0
Output:
    plan-to-build=1
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    rerun=1
    {
      "change": "001-reopen-drafts",
      "reached": "plan",
      "paths": [],
      "refusals": [
        "<tmp>/tmp.LyUV80lvpk isn't on 001-reopen-drafts's branch: drop it from its worktree"
      ],
      "done": [],
      "worktree": "<tmp>/tmp.LyUV80lvpk"
    }
    drop=1
    stage: plan
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 14

Command:
    cd <tmp>/tmp.LyUV80lvpk && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; git checkout -q -b 001-reopen-drafts; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "plan-to-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; git commit -qam build; uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/scripts/sdlc.py ship 001; echo "ship=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "stage-dropped=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; git status --short
Exit: 0
Output:
      "refusals": [],
      "done": [
        "stamp",
        "add",
        "commit"
      ],
      "worktree": "<tmp>/tmp.LyUV80lvpk"
    }
    drop=0
    stage: dropped
    ⚠  001-reopen-drafts is dropped: /sdlc:close 001 records it. Not stamping.
    ship=1
    {
      "refusals": [
        "001-reopen-drafts is at stage: dropped, which this moves to nowhere, never to build"
      ]
    }
    stage-dropped=1
    stage: dropped
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 15

Command:
    uv run --group dev pytest -q -n 2 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 44%]
    ........................................................................ [ 66%]
    ........................................................................ [ 88%]
    ....................................                                     [100%]
    324 passed in 57.49s

### Call 16

Command:
    git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

