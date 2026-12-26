# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e6fb2729-0932-4a06-b912-c4ccb7ac57c9
Task: land-review

### Call 1

Command:
    git diff 9d765f8f3764b40ba4a7daee85e97dc4951325d0...HEAD --stat && cat .sdlc/work/597-plan-is-the-builders-choice/intent.md && ls .sdlc/work/597-plan-is-the-builders-choice .sdlc/work/597-plan-is-the-builders-choice/build; cat .sdlc/work/597-plan-is-the-builders-choice/checks.md
Exit: 0
Output:
    is its builder's choice and a hand-built Tier 2 still owes one.

    ```sh
    has() { tr -s '[:space:]' ' ' < "$1" | grep -q "$2"; }
    has AGENTS.md 'a factory build.s plan is its builder.s choice: only a build by hand owes it' &&
    ! has docs/REFERENCE.md 'but while the factory is still writing it' &&
    has docs/REFERENCE.md 'for a change built by hand. A factory build.s plan is its builder.s choice' &&
    has docs/REFERENCE.md 'scaffolds `spec.md` alone' &&
    has guide/process.md 'A Tier 2 change built this way owes `plan.md`' &&
    has guide/process.md 'A change the factory builds is the exception: its plan is its builder.s choice' &&
    has plugins/factory/README.md 'A `plan.md` is the builder.s choice' &&
    has plugins/factory/README.md 'no plan is read by you in plan mode first' &&
    has plugins/factory/README.md 'keeping a plan the builder wrote and scaffolding none' &&
    has plugins/factory/README.md 'and a `plan.md` if it helps' &&
    has plugins/factory/skills/build/SKILL.md 'A `plan.md` is the builder.s choice' &&
    has skills/status/SKILL.md 'a factory build owes no plan' &&
    has docs/FEATURES.md 'to `plan.md` for a Tier 2 built by hand' &&
    has docs/FEATURES.md 'a factory build.s plan its builder.s choice' &&
    has docs/FEATURES.md 'owed by a build by hand, the builder.s choice under the factory'
    ```

### Call 2

Command:
    cat .sdlc/work/597-plan-is-the-builders-choice/build/round-1.gate.md | head -20; cat .sdlc/work/597-plan-is-the-builders-choice/build/land-accept.md | head -30; git grep -n -e first_build -e upgraded_build -- scripts plugins | head; grep -n "SDLC_BASE" scripts/*.py | head -3; echo $SDLC_CPUS
Exit: 0
Output:
    - The plan's build-time exceptions are gone: exit 0, passed
        (no output)
    - The builder's plan is its choice: exit 0, passed
        (no output)
    - Agents read plan.md as optional: exit 0, passed
        (no output)
    - The docs say the plan is the factory builder's choice: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 093c98abe317074c
    By: train

    scripts/sdlc.py:2072:    'change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\'s '
    scripts/sdlc.py:4560:BASE_ENV = "SDLC_BASE"
    scripts/sdlc.py:4564:    """The commit `accept`'s checks compare against, as `SDLC_BASE`, and why `given` is refused:
    1

### Call 3

Command:
    git diff 9d765f8f3764b40ba4a7daee85e97dc4951325d0...HEAD -- scripts/run_records.py | head -150
Exit: 0
Stages: 0 0
Output:
     # stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
     # stage a command may run in without moving it. The guards, each read where its step is taken:
     # `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    -# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at. Where a
    -# restart or an upgrade may begin is `starts_from()`. `tests/test_stage_lifecycle.py`.
    +# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at, and
    +# `owes_plan_by` the builds that owe the plan (`built_by()`, 597): a factory build's is its
    +# builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
    +# `tests/test_stage_lifecycle.py`.
     _OPEN = ("plan", "spike", "design", "build", "test", "ship")
     STAGE_LIFECYCLE = {
         "states": (*_OPEN, "shipped", "dropped"),
    @@ -1584,6 +1553,7 @@ STAGE_LIFECYCLE = {
         "prechecks": ("build",),
         "owes_spec": ("design", "build", "test", "ship", "shipped"),
         "owes_plan": ("build", "test", "ship", "shipped"),
    +    "owes_plan_by": ("hand",),
         "lands": ("test", "shipped"),
         "closes": ("shipped", "dropped"),
     }  # fmt: skip

### Call 4

Command:
    git diff 9d765f8f3764b40ba4a7daee85e97dc4951325d0...HEAD --stat -- tests | tail -1; git diff 9d765f8f3764b40ba4a7daee85e97dc4951325d0...HEAD -- tests/test_output_checks.py | grep -E '^\+def test' ; timeout 600 uv run --group dev pytest -q -n 1 tests/test_output_checks.py tests/test_run_records.py tests/test_stage_lifecycle.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
     22 files changed, 279 insertions(+), 163 deletions(-)
    +def test_a_factory_build_owes_no_plan(tmp_path: Path, stage: str, plan: str) -> None:
    +def test_a_hand_build_still_owes_its_plan(tmp_path: Path, stage: str, plan: str) -> None:
    +def test_plan_owed_follows_the_table(tmp_path: Path, monkeypatch) -> None:
    +def test_ship_commits_a_factory_tier_2_with_no_plan(tmp_path, capsys, plan) -> None:
    bringing up nodes...

    ........................................................................ [ 58%]
    ....................................................                     [100%]
    124 passed in 34.63s

