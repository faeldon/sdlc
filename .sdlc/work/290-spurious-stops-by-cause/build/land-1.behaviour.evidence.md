# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1eea136-5740-4036-9ea2-52914be3950a
Task: land-review

### Call 1

Command:
    ls .sdlc/work/290-spurious-stops-by-cause .sdlc/work/290-spurious-stops-by-cause/build; cat .sdlc/work/290-spurious-stops-by-cause/intent.md; git diff --stat ade122a80ae4dade84a77ae16ef6e5fc18bccf52...HEAD
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../290-spurious-stops-by-cause/runs/spec-draft.md |  135 ++
     .../runs/spec-questions.md                         |   12 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/290-spurious-stops-by-cause/runs/step.md  |    6 +
     .sdlc/work/290-spurious-stops-by-cause/spec.md     |  135 ++
     docs/REFERENCE.md                                  |    6 +-
     docs/RETRO-SCORECARD.md                            |    6 +-
     plugins/factory/agents/reviewer-behaviour.md       |    8 +-
     plugins/factory/scripts/factory.py                 |   91 +-
     scripts/factory_records.py                         |   34 +-
     scripts/retro.py                                   |   37 +-
     tests/test_factory_agent.py                        |  147 ++
     tests/test_factory_depth.py                        |    8 +-
     tests/test_land.py                                 |   25 +
     tests/test_modules.py                              |    4 +-
     tests/test_retro.py                                |   89 +
     37 files changed, 3002 insertions(+), 28 deletions(-)

### Call 2

Command:
    cat .sdlc/work/290-spurious-stops-by-cause/spec.md | sed -n 1,135p; git diff ade122a80ae4dade84a77ae16ef6e5fc18bccf52...HEAD -- plugins/factory/agents scripts/retro.py scripts/factory_records.py plugins/factory/scripts/factory.py; ls .sdlc/work/290-spurious-stops-by-cause/checks.md; head -30 .sdlc/work/290-spurious-stops-by-cause/build/round-1.gate.md
Exit: 0
Output:
    id: 290
    slug: spurious-stops-by-cause
    kind: spec
    created: 2026-12-07
    updated: 2026-12-07
    ---

    # 290 — The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    1. R1. Each mend and reask `factory.py agent` files (`--task mend`, `land-mend`, `reask`, `land-reask`) also appends one line to a new record, `runs/mend-causes`. The line is the exact line it appends to `runs/mended`, then one space, then
    2. R2. `runs/mended` keeps its current shape byte for byte: `<role> <round>`, `<role> land-<n>`, `… reask`. `mended()`, `reasked()`, `landing.land_mended()`, `landing.land_reasked()` and `factory_records.autonomy_counts()` read it unchanged
    ...
    </persisted-output>

### Call 3

Command:
    git diff ade122a80ae4dade84a77ae16ef6e5fc18bccf52...HEAD -- plugins/factory/agents scripts/retro.py scripts/factory_records.py plugins/factory/scripts/factory.py; ls .sdlc/work/290-spurious-stops-by-cause/checks.md; head -20 .sdlc/work/290-spurious-stops-by-cause/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: f30062b2fa66e939
    Exit: 0
    Seconds: 396.9
    Waited: 169.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py tests/test_retro.py tests/test_land.py tests/test_modules.py -k "cause or mend or stops or pinned or copies" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........................................................                [100%]
    57 passed, 592 deselected in 40.09s

### Call 5

Command:
    grep -n "cat \`\|gate.md" plugins/factory/agents/reviewer-behaviour.md; grep -rn "behaviour" tests/*.py | grep -n "cat" | head
Exit: 0
Output:
    24:`.sdlc/work/NNN-slug/build/round-N.gate.md`, green or no review would have started. Read it; never
    36:tests/test_evidence_record.py:714:    assert _parted(tmp_path, "cat other.md", calls, "behaviour") == [
    37:tests/test_evidence_record.py:715:        "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; it ran "
    85:tests/test_factory_depth.py:296:    assert "cat .sdlc/work" not in behaviour

