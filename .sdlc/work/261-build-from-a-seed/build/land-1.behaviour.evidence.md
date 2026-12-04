# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b2e9118d-6b73-4489-9bcf-8491667a2ea5
Task: land-review

### Call 1

Command:
    cd .sdlc/work/261-build-from-a-seed && ls . build reviews 2>/dev/null; cat build/round-*.gate.md | tail -20; cat checks.md; git diff 69797a006b67b4fdde2c28d457cb7d37253d7854...HEAD --stat | tail -30
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../work/261-build-from-a-seed/runs/spec-draft.md  |  224 ++
     .../261-build-from-a-seed/runs/spec-questions.md   |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/261-build-from-a-seed/runs/step.md      |    6 +
     .sdlc/work/261-build-from-a-seed/spec.md           |  224 ++
     AGENTS.md                                          |   15 +-
     docs/FEATURES.md                                   |    2 +-
     docs/PROCESS.md                                    |    2 +-
     plugins/factory/README.md                          |   37 +-
     plugins/factory/prompts/spec.md                    |    4 +
     plugins/factory/scripts/factory.py                 |  674 ++++-
     plugins/factory/skills/build/SKILL.md              |  118 +-
     tests/prompts/spec-seed.txt                        |    1 +
     tests/test_factory_seed.py                         |  804 ++++++
     tests/test_prompts.py                              |    3 +
     53 files changed, 5883 insertions(+), 36 deletions(-)

### Call 2

Command:
    cd .sdlc/work/261-build-from-a-seed && cat spec.md | head -120; cat build/land-1.md | head -40
Exit: 0
Output:
    (eval):cd:1: no such file or directory: .sdlc/work/261-build-from-a-seed
    I resolved the one conflict in `AGENTS.md`. The conflict markers are gone. I ran no tests, because the file is documentation only. Only grep for leftover markers and the new wording, which is listed below.

    **What I kept from each side:**
    - **The change before it (HEAD):** the longer sentence about ship's marker. It says the marker holds ship's review rounds, which `findings --shipping` records and `preflight --fixes` and the question read (`review_rounds_of()`). It also kee
    - **261:** the count. Its change adds the seed path as a seventh named write before a WAIT, so "outside the six above" now reads "outside the seven above". I did not take 261's shorter wording of the sentence, because it would have dropped

    I didn't open the other four changes' diffs or specs. I read only the conflict hunk in `AGENTS.md`, and nothing else was touched.

    I noticed nothing else to report.

    ## Evidence

    $ grep -n 'outside the seven\|<<<<\|>>>>' AGENTS.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/261-build-from-a-seed && grep -n 'outside the seven\|<<<<\|>>>>\|=======' AGENTS.md; ls .sdlc/work/261-build-from-a-seed/reviews/land-1; head -30 .sdlc/work/261-build-from-a-seed/build/round-2.gate.md; grep -n '^## \|^### ' .sdlc/work/261-build-from-a-seed/spec.md | head -40
Exit: 0
Output:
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
    16:## Requirements
    124:## Design
    179:## Contracts touched
    196:## Alternatives rejected
    207:## Verification

### Call 4

Command:
    uv run --group dev pytest tests/test_factory_seed.py -q -n auto 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 10.60s

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py seed --help 2>&1 | head -20
Exit: 0
Output:
    usage: factory.py seed [-h] [--discard] id

    positional arguments:
      id          the register id, YYYY-MM-DD-N

    options:
      -h, --help  show this help message and exit
      --discard   remove the seed's draft folder, and nothing else

