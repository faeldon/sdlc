# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8d214308-2ba8-49b2-8c95-89ed2c0f474c
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran/.sdlc/work/563-behaviour-evidence-by-what-ran && ls -R . | head -50; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-*.gate.md | tail -20; cat decisions.md 2>/dev/null | head -30; git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD --stat
Exit: 75
Output:
    563-behaviour-evidence-by-what-ran: the machine's slots stayed short for 303.7s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran/.sdlc/work/563-behaviour-evidence-by-what-ran && ls -R . | head -50; cat intent.md; cat checks.md; git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD --stat
Exit: 0
Output:
     plugins/factory/README.md                          |   21 +-
     plugins/factory/agents/reviewer-behaviour.md       |    9 +-
     plugins/factory/prompts/mend.md                    |    4 +
     plugins/factory/scripts/evidence.py                |   49 +-
     plugins/factory/scripts/factory.py                 |   18 +-
     plugins/factory/skills/build/SKILL.md              |    8 +-
     tests/fixtures/evidence-560-behaviour.evidence.md  |  254 ++++
     tests/fixtures/evidence-560-behaviour.md           |   22 +
     tests/fixtures/evidence-561-behaviour.evidence.md  |  311 ++++
     tests/fixtures/evidence-561-behaviour.md           |   37 +
     tests/prompts/land-mend-evidence.txt               |    2 +-
     tests/prompts/land-reask-evidence.txt              |    2 +-
     tests/prompts/mend-behaviour.txt                   |    2 +-
     tests/test_evidence_record.py                      |  296 ++--
     tests/test_factory_agent.py                        |   56 +-
     tests/test_factory_depth.py                        |   19 +-
     tests/test_factory_loop.py                         |    2 +
     tests/test_land.py                                 |    8 +-
     tests/test_skills.py                               |    4 +-
     46 files changed, 3320 insertions(+), 181 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran && git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD -- plugins/factory/scripts/evidence.py plugins/factory/agents plugins/factory/prompts; head -30 .sdlc/work/563-*/build/land-1.gate.md
Exit: 0
Output:
    Waited: 404.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran && uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_evidence_record.py tests/test_factory_agent.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 84.08s (0:01:24)

## Run 2

Session: 7489f7e2-4aa5-40cb-8f06-20b8a493456d
Task: land-mend
Replaced: e3b0c44298fc1c14

### Call 1

Command:
    cat .sdlc/work/563-*/intent.md | head -60; ls .sdlc/work/563-*/ .sdlc/work/563-*/reviews/* ; git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD --stat
Exit: 0
Output:
     plugins/factory/README.md                          |   21 +-
     plugins/factory/agents/reviewer-behaviour.md       |    9 +-
     plugins/factory/prompts/mend.md                    |    4 +
     plugins/factory/scripts/evidence.py                |   49 +-
     plugins/factory/scripts/factory.py                 |   18 +-
     plugins/factory/skills/build/SKILL.md              |    8 +-
     tests/fixtures/evidence-560-behaviour.evidence.md  |  254 ++++
     tests/fixtures/evidence-560-behaviour.md           |   22 +
     tests/fixtures/evidence-561-behaviour.evidence.md  |  311 ++++
     tests/fixtures/evidence-561-behaviour.md           |   37 +
     tests/prompts/land-mend-evidence.txt               |    2 +-
     tests/prompts/land-reask-evidence.txt              |    2 +-
     tests/prompts/mend-behaviour.txt                   |    2 +-
     tests/test_evidence_record.py                      |  296 ++--
     tests/test_factory_agent.py                        |   56 +-
     tests/test_factory_depth.py                        |   19 +-
     tests/test_factory_loop.py                         |    2 +
     tests/test_land.py                                 |    8 +-
     tests/test_skills.py                               |    4 +-
     46 files changed, 3320 insertions(+), 181 deletions(-)

### Call 2

Command:
    git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD -- plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py plugins/factory/agents/reviewer-behaviour.md; ls .sdlc/work/563-*/checks.md; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_land.py 2>&1 | tail -5
Exit: 0
Output:
    -    (those starting with its path), joined by `; `, and no other reply's."""
    -    return prompt_part(
    -        "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
    -    )
    +    (those starting with its path), joined by `; `, and no other reply's. A behaviour check's,
    +    under `reviews/`, is the `behaviour-evidence` part, which asks for no citation: its record
    +    alone is judged (563)."""
    +    found = "; ".join(p for p in problems if p.startswith(where))
    +    if where.startswith("reviews/"):
    +        return prompt_part("mend", "behaviour-evidence", problems=found)
    +    return prompt_part("mend", "evidence", problems=found)


     def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    (eval):1: no matches found: .sdlc/work/563-*/checks.md
    ........................................................................ [ 69%]
    ........................................................................ [ 80%]
    ........................................................................ [ 92%]
    .................................................                        [100%]
    625 passed in 163.76s (0:02:43)

