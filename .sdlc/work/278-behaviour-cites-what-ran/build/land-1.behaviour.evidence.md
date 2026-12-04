# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de502c2d-3494-4b74-800b-ed800dcb6e84
Task: land-review

### Call 1

Command:
    ls .sdlc/work/278-behaviour-cites-what-ran .sdlc/work/278-behaviour-cites-what-ran/build; cat .sdlc/work/278-behaviour-cites-what-ran/intent.md; git diff 7a3333645f178a0b622a27124c031e3595fa7cd0...HEAD --stat
Exit: 0
Output:
     .../work/278-behaviour-cites-what-ran/decisions.md |  10 +
     .../work/278-behaviour-cites-what-ran/findings.md  |  38 ++
     .sdlc/work/278-behaviour-cites-what-ran/intent.md  |  57 ++
     .../reviews/round-1/behaviour.md                   |  17 +
     .../reviews/round-1/code.md                        |  14 +
     .../reviews/round-1/docs.md                        |   8 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../278-behaviour-cites-what-ran/runs/costs.jsonl  |   5 +
     .../278-behaviour-cites-what-ran/runs/land-step.md |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../work/278-behaviour-cites-what-ran/runs/step.md |   6 +
     plugins/factory/agents/reviewer-behaviour.md       |  11 +-
     plugins/factory/scripts/factory.py                 |  30 +-
     tests/test_evidence_record.py                      |  47 +-
     tests/test_factory_depth.py                        |   2 +-
     25 files changed, 1074 insertions(+), 9 deletions(-)

### Call 2

Command:
    git diff 7a3333645f178a0b622a27124c031e3595fa7cd0...HEAD -- plugins tests; cat .sdlc/work/278-behaviour-cites-what-ran/build/round-1.gate.md | head -30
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
    uv run --group dev pytest tests/test_evidence_record.py::test_a_cited_file_read_never_run_says_so tests/test_evidence_record.py::test_the_behaviour_brief_cites_only_what_ran_in_a_shell tests/test_evidence_record.py::test_a_cited_part_of_a_call_counts_as_run -q -p no:xdist 2>&1 | tail -5; grep -rn "gate.md" plugins/factory/prompts | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.45s
    plugins/factory/prompts/fix.md:10:The gate failed on round ${round}: read ${rel}/build/round-${round}.gate.md, fix what it shows, then report.

