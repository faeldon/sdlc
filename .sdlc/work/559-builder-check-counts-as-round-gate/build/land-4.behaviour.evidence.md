# Evidence: reviews/land-4/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0f7f125f-d4fe-4784-9e3e-e190dfb32c3d
Task: land-review

### Call 1

Command:
    ls .sdlc/work/559-*/ .sdlc/work/559-*/build 2>/dev/null; git diff b643a9c588851bf3b43c426676f5e44f6529bc71...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/session-start.jsonl                       |   10 +
     .../runs/spec-draft.md                             |  256 +++
     .../runs/spec-questions.md                         |   30 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../559-builder-check-counts-as-round-gate/spec.md |  256 +++
     docs/REFERENCE.md                                  |   15 +-
     plugins/factory/README.md                          |   23 +-
     plugins/factory/agents/builder.md                  |   11 +-
     plugins/factory/scripts/factory.py                 |  242 ++-
     scripts/retro.py                                   |   10 +-
     scripts/run_records.py                             |   22 +-
     tests/test_factory_gate.py                         |  335 ++-
     tests/test_land.py                                 |    2 +-
     tests/test_modules.py                              |   32 +-
     tests/test_patch_round.py                          |   18 +
     tests/test_retro.py                                |   38 +
     tests/test_train.py                                |   29 +
     66 files changed, 4984 insertions(+), 72 deletions(-)

### Call 2

Command:
    cat .sdlc/work/559-*/build/land-4.gate.md | head -40; cat .sdlc/work/559-*/decisions.md; git diff b643a9c588851bf3b43c426676f5e44f6529bc71...HEAD -- plugins/factory/scripts/factory.py scripts/run_records.py scripts/retro.py
Exit: 0
Output:
         the output is indented, so a line of it never reads as the record's."""
         attempts: list[dict] = []
    @@ -3081,7 +3089,7 @@ def read_gate_attempts(text: str) -> list[dict]:
             if line.startswith("## Attempt "):
                 attempts.append(
                     {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
    -                 "command": None, "scope": "full", "timed_out": None, "tail": []}
    +                 "command": None, "scope": "full", "timed_out": None, "source": None, "tail": []}
                 )  # fmt: skip
                 in_tail = False
             elif in_tail and line.startswith("    "):
    @@ -3092,6 +3100,8 @@ def read_gate_attempts(text: str) -> list[dict]:
                 attempts[-1]["scope"] = m.group(1)
             elif attempts and (m := TIMED_OUT_RE.match(line)):
                 attempts[-1]["timed_out"] = m.group(1)
    +        elif attempts and (m := FROM_CHECK_RE.match(line)):
    +            attempts[-1]["source"] = m.group(1)
             elif attempts and TAIL_RE.match(line):
                 in_tail = True
             elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):

### Call 3

Command:
    grep -c 'From: check' plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; grep -nE 'records nothing|recording nothing' plugins/factory/README.md plugins/factory/scripts/factory.py; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "check" 2>&1 | tail -5
Exit: 0
Output:
    plugins/factory/agents/builder.md:2
    plugins/factory/README.md:2
    docs/REFERENCE.md:2
    bringing up nodes...
    bringing up nodes...

    ..........................................                               [100%]
    42 passed in 38.83s

