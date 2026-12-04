# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 48aba403-0db1-436a-a239-835fe7710e96
Task: land-review

### Call 1

Command:
    ls .sdlc/work/250-person-steps-at-landing .sdlc/work/250-person-steps-at-landing/build; cat .sdlc/work/250-person-steps-at-landing/intent.md; git diff ef41fe42fde9c8ca6e630f64177e1195e6d0d14f...HEAD --stat
Exit: 0
Output:
     .../250-person-steps-at-landing/runs/spec-draft.md |  120 ++
     .../runs/spec-questions.md                         |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/250-person-steps-at-landing/runs/step.md  |    6 +
     .sdlc/work/250-person-steps-at-landing/spec.md     |  120 ++
     plugins/factory/README.md                          |   10 +
     plugins/factory/agents/builder.md                  |   10 +
     plugins/factory/prompts/approve.md                 |    4 +
     plugins/factory/scripts/autopilot.py               |    9 +-
     plugins/factory/scripts/factory.py                 |   31 +-
     plugins/factory/scripts/landing.py                 |   21 +-
     plugins/factory/scripts/run_state.py               |    1 +
     plugins/factory/skills/build/SKILL.md              |    4 +-
     plugins/factory/skills/land/SKILL.md               |   16 +-
     tests/prompts/approve-person.txt                   |    1 +
     tests/test_autopilot.py                            |   30 +-
     tests/test_factory_loop.py                         |   83 ++
     tests/test_land.py                                 |   83 ++
     tests/test_prompts.py                              |    3 +
     45 files changed, 2618 insertions(+), 19 deletions(-)

### Call 2

Command:
    cat .sdlc/work/250-person-steps-at-landing/spec.md | sed -n 1,120p; cat .sdlc/work/250-person-steps-at-landing/build/round-1.gate.md | head -20; git diff ef41fe42fde9c8ca6e630f64177e1195e6d0d14f...HEAD -- plugins/factory/scripts
Exit: 0
Output:
         if any(c["checks"] for c in batch):
             # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
             parts.append("its acceptance checks run as shown, and again as stacked")
    +    if any(c.get("person") for c in batch):
    +        parts.append("its person's steps run or confirmed by you as shown")
         if with_cases:
             parts.append(
                 f"its skills' cases run as shown (at most ${factory.CASE_CAP_USD * with_cases})"
    diff --git a/plugins/factory/scripts/run_state.py b/plugins/factory/scripts/run_state.py
    index 90c002b..7e83e3c 100644
    --- a/plugins/factory/scripts/run_state.py
    +++ b/plugins/factory/scripts/run_state.py
    @@ -164,6 +164,7 @@ def loop_state(
         out.update(head_moved=moved, problems=problems, warnings=warnings, round=None, missing=[])
         out["mend"] = []
         out.update(exhausted=False, stuck=stuck, untestable=untestable)
    +    out["person"] = factory.person_steps(folder)
         out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})
         out["limit"] = first - 1 + run["rounds"]
         out["first"] = first

### Call 3

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -k "person" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 29.78s

### Call 4

Command:
    ls .sdlc/work/250-person-steps-at-landing/checks.md; head -12 .sdlc/work/250-person-steps-at-landing/build/round-1.gate.md | head -3; uv run --quiet --script plugins/factory/scripts/factory.py verdicts --help 2>&1 | head -8
Exit: 0
Output:
    ls: .sdlc/work/250-person-steps-at-landing/checks.md: No such file or directory
    GATE: PASS

    ## Attempt 1
    usage: factory.py verdicts [-h] [--head HEAD] [--record] id

    positional arguments:
      id

    options:
      -h, --help   show this help message and exit
      --head HEAD  HEAD as `start` printed it; a move is a stop

