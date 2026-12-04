# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 25438c6c-9f05-400d-8900-33627b8f3618
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/264-mend-spent-way-on; ls .sdlc/work/264-mend-spent-way-on .sdlc/work/264-mend-spent-way-on/build; cat .sdlc/work/264-mend-spent-way-on/intent.md | head -60; git diff 71fc8c2af316f39d8b350728b9e24afb060b2a4b...HEAD --stat
Exit: 0
Output:
     plugins/factory/skills/land/SKILL.md               |   11 +
     scripts/factory_records.py                         |    2 +-
     scripts/sdlc.py                                    |   17 +-
     .../board/changes/006-draft-purge/runs/stopped.md  |    2 +-
     .../board/changes/013-draft-rename/runs/stopped.md |    2 +-
     tests/prompts/land-reask-evidence.txt              |    1 +
     tests/prompts/reask-builder.txt                    |    3 +
     tests/prompts/reask-verdict.txt                    |    1 +
     tests/test_board.py                                |   21 +
     tests/test_factory_agent.py                        |  212 +-
     tests/test_factory_decisions.py                    |    6 +-
     tests/test_factory_docs.py                         |   11 +
     tests/test_factory_loop.py                         |   31 +-
     tests/test_land.py                                 |   46 +-
     tests/test_prompts.py                              |   22 +
     tests/test_sdlc.py                                 |    9 +-
     tests/test_skills.py                               |   21 +
     tests/test_train.py                                |   30 +-
     tests/train_driver.py                              |   18 +-
     80 files changed, 6804 insertions(+), 91 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/264-mend-spent-way-on; cat .sdlc/work/264-mend-spent-way-on/build/land-1.md; tail -5 .sdlc/work/264-mend-spent-way-on/build/round-2.gate.md; ls .sdlc/work/264-mend-spent-way-on/checks.md; git status --short | head; grep -n "^## " .sdlc/work/264-mend-spent-way-on/spec.md
Exit: 0
Output:
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ls: .sdlc/work/264-mend-spent-way-on/checks.md: No such file or directory
     M .sdlc/work/264-mend-spent-way-on/runs/land-step.md
     M .sdlc/work/264-mend-spent-way-on/runs/land-times.jsonl
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-behaviour.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-code.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-docs.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-security.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-test.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-ui.sessions
     M .sdlc/work/264-mend-spent-way-on/runs/reviewer-ux.sessions
    16:## Requirements
    135:## Design
    235:## Contracts touched
    269:## Alternatives rejected
    294:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/264-mend-spent-way-on; uv run --group dev pytest -q -n auto -k "mend or reask or verdicts or edited or stopped" tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_factory_decisions.py 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........................s............................................ [ 70%]
    ........................s.....                                           [100%]
    100 passed, 2 skipped in 38.10s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/264-mend-spent-way-on; git diff 71fc8c2af316f39d8b350728b9e24afb060b2a4b...HEAD -- plugins/factory/scripts/run_state.py
Exit: 0
Output:
         if problems:
             out["next"] = "stop"
    +        replied = set(problems) <= replies
             out["way"] = (
                 "ship" if moved
    -            else "mend" if set(problems) <= every
    +            else "mend" if replied and left
    +            else "reask" if replied and spent
    +            else "hand" if replied
                 else "parked" if set(problems) <= parks
                 else "rerun"
             )  # fmt: skip
             if out["way"] == "mend":
    -            out["mend"] = [role for role, found in mendable.items() if found]
    +            out["mend"] = left
    +        elif out["way"] == "reask":
    +            out["reask"] = spent
         elif out["pending"]:
             out["next"] = "decide"
         elif out["moving"]:

