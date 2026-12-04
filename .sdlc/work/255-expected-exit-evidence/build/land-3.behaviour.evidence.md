# Evidence: reviews/land-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac7fd76a-3d5d-48b3-bd25-401632f37cd1
Task: land-review

### Call 1

Command:
    cat .sdlc/work/255-expected-exit-evidence/intent.md; ls .sdlc/work/255-expected-exit-evidence .sdlc/work/255-expected-exit-evidence/build; git diff --stat b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD
Exit: 0
Output:
     .../reviews/round-1/code.md                        |   14 +
     .../reviews/round-1/docs.md                        |    8 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../255-expected-exit-evidence/runs/costs.jsonl    |    9 +
     .../255-expected-exit-evidence/runs/land-step.md   |    6 +
     .../runs/land-times.jsonl                          |   11 +
     .../255-expected-exit-evidence/runs/land-train.md  |    6 +
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    2 +
     .../runs/reviewer-behaviour.sessions               |    5 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 +
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/builder.md                  |    8 +-
     plugins/factory/agents/resolver.md                 |    5 +-
     plugins/factory/scripts/factory.py                 |   96 +-
     tests/test_evidence_record.py                      |   58 +
     tests/test_factory_loop.py                         |   16 +
     37 files changed, 2576 insertions(+), 31 deletions(-)

### Call 2

Command:
    git diff b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD -- plugins tests; cat .sdlc/work/255-expected-exit-evidence/build/land-3.gate.md | head -20; ls .sdlc/work/255-expected-exit-evidence/checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 7c9fcbc5f1485369
    Exit: 0
    Seconds: 283.6
    Waited: 203.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: .sdlc/work/255-expected-exit-evidence/checks.md: No such file or directory

### Call 3

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "negated" 2>&1 | tail -5; uv run --group dev pytest -q tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 25 deselected in 0.61s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.03s

## Run 2

Session: 72b34d1a-5fa1-4fc1-987a-3f52806676b6
Task: land-mend

### Call 1

Command:
    head -20 .sdlc/work/255-expected-exit-evidence/build/land-3.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 7c9fcbc5f1485369
    Exit: 0
    Seconds: 283.6
    Waited: 203.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    git diff --stat b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD
Exit: 0
Output:
     .../reviews/round-1/code.md                        |   14 +
     .../reviews/round-1/docs.md                        |    8 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../255-expected-exit-evidence/runs/costs.jsonl    |    9 +
     .../255-expected-exit-evidence/runs/land-step.md   |    6 +
     .../runs/land-times.jsonl                          |   11 +
     .../255-expected-exit-evidence/runs/land-train.md  |    6 +
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    2 +
     .../runs/reviewer-behaviour.sessions               |    5 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 +
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/builder.md                  |    8 +-
     plugins/factory/agents/resolver.md                 |    5 +-
     plugins/factory/scripts/factory.py                 |   96 +-
     tests/test_evidence_record.py                      |   58 +
     tests/test_factory_loop.py                         |   16 +
     37 files changed, 2576 insertions(+), 31 deletions(-)

### Call 3

Command:
    git diff b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD -- plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py plugins/factory/agents
Exit: 0
Output:
    +@pytest.mark.portable
    +def test_a_requirement_ends_at_a_heading() -> None:
    +    """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
    +    says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    +    spec = MOVE_SPEC.replace(
    +        "  judged by eye at 375 pixels wide.\n",
    +        "  judged by eye at 375 pixels wide, #3 of 4.\n### Later\nNot an item.\n",
    +    )
    +    items = {x["id"]: x["text"] for x in factory.requirement_items(spec)}
    +    assert items == {
    +        "R1": "Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.",
    +        "R2": "The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.",
    +        "R3": "A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.",
    +    }, items
    +
    +
     def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
         """A Tier 2 run whose builder raised a move in round 1, with the person's answer: its folder."""
         root = _change(tmp_path, 2, "build")

### Call 4

Command:
    uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading -q -k "negated or heading or prompts_ask or 248"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed, 23 deselected in 3.78s

### Call 5

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/land-3.gate.md | head -5; ls .sdlc/work/255-expected-exit-evidence/checks.md
Exit: 1
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    ls: .sdlc/work/255-expected-exit-evidence/checks.md: No such file or directory

