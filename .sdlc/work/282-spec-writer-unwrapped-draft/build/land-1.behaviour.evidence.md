# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b23ab24b-03aa-4259-b057-71f326e09dea
Task: land-review

### Call 1

Command:
    cat .sdlc/work/282-spec-writer-unwrapped-draft/intent.md; ls .sdlc/work/282-spec-writer-unwrapped-draft .sdlc/work/282-spec-writer-unwrapped-draft/build; git diff 28d47016901ff7ea8e738eca6f1bdfd362d55843...HEAD --stat
Exit: 0
Output:
     .../build/round-1.md                               |  23 +++
     .../282-spec-writer-unwrapped-draft/decision.md    |  18 ++
     .../282-spec-writer-unwrapped-draft/findings.md    |  18 ++
     .../work/282-spec-writer-unwrapped-draft/intent.md |  49 +++++
     .../reviews/round-1/behaviour.md                   |  13 ++
     .../reviews/round-1/code.md                        |   8 +
     .../reviews/round-1/docs.md                        |  10 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../282-spec-writer-unwrapped-draft/runs/mended    |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../282-spec-writer-unwrapped-draft/runs/step.md   |   6 +
     plugins/factory/agents/spec-writer.md              |  10 +-
     tests/test_factory_agent.py                        |   9 +
     23 files changed, 593 insertions(+), 4 deletions(-)

### Call 2

Command:
    git diff 28d47016901ff7ea8e738eca6f1bdfd362d55843...HEAD -- plugins tests; head -30 .sdlc/work/282-spec-writer-unwrapped-draft/build/round-1.gate.md
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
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
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft -q -p no:xdist 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.28s

