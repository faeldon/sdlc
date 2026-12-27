# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 09cd9643-f576-4b2b-842d-faf7d6c4e475
Task: land-review

### Call 1

Command:
    ls .sdlc/work/625-tunes-are-pointed-to .sdlc/work/625-tunes-are-pointed-to/build; cat .sdlc/work/625-tunes-are-pointed-to/intent.md; git diff 213d939570e55aa1b27ce462a9e58d9f5850c4e7...HEAD --stat
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../625-tunes-are-pointed-to/runs/builder.sessions |   1 +
     .../work/625-tunes-are-pointed-to/runs/costs.jsonl |   7 +
     ....md.ca8c2752-8b8f-4310-85e6-4101a7907eb7.before |   7 +
     .../625-tunes-are-pointed-to/runs/land-step.md     |   6 +
     .../runs/machine-use.jsonl                         |  48 ++
     .../runs/machine-waits.jsonl                       |   1 +
     .../work/625-tunes-are-pointed-to/runs/mend-causes |   1 +
     .sdlc/work/625-tunes-are-pointed-to/runs/mended    |   1 +
     .sdlc/work/625-tunes-are-pointed-to/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .sdlc/work/625-tunes-are-pointed-to/runs/step.md   |   6 +
     docs/REFERENCE.md                                  |   4 +-
     skills/retro/SKILL.md                              |  18 +-
     tests/test_skills.py                               |  17 +
     33 files changed, 1301 insertions(+), 3 deletions(-)

### Call 2

Command:
    cat .sdlc/work/625-tunes-are-pointed-to/decision.md .sdlc/work/625-tunes-are-pointed-to/decisions.md .sdlc/work/625-tunes-are-pointed-to/build/round-1.gate.md; git diff 213d939...HEAD -- skills docs tests; ls plugins/factory/skills/ ; grep -n "setup tune" plugins/factory/skills/tune/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
    +        "When the process pass found a setting the figures argue against, end with: `<n> "
    +        "setting(s) the figures argue against: run /sdlc:setup tune to see their figures and "
    +        "propose values.`" in steps["7"]
    +    )
    +
    +
     def test_intent_proposes_what_a_change_serves_and_its_gate_names_it() -> None:
         """Asking which outcomes a change serves was most of intent's stops beyond its gate, though the
         seed usually said: intent proposes the line in its draft, and the retrospective still counts
    autopilot
    build
    decide
    eval
    instruct
    land
    review
    spike
    tune
    3:description: Put each .sdlc/factory.toml setting (the panel, the rounds, each role's model and effort, the machine's slots, the landing's batch and moves) beside what the factory's own run records show, and propose edits to it behind one
    101:- `.sdlc/config.toml`, the register, a change folder or any other file: `/sdlc:setup tune` tunes

### Call 3

Command:
    uv run --group dev pytest tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting -q -p no:xdist 2>&1 | tail -4; grep -n "land_rest\|stop_allowance\|round_check" scripts/retro.py | head -12; grep -n "slot_wait\|slot waits\|gate_seconds\|put back" scripts/retro.py scripts/metrics.py | head; cat .sdlc/work/625-tunes-are-pointed-to/reviews/round-1/behaviour.md | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/retro.py:3566:    """Speed's pipeline part: the gates' seconds and slot waits (the round checks' apart, 321),
    scripts/retro.py:7884:    (None, "slot waits per command, seconds",
    scripts/retro.py:7991:            row("changes a landing's gate put back after a round check",
    VERDICT: PASS

    I checked the retrospective half of 625 as it now stands. The factory half is out of scope: decision D1 chose to ship the core half now and file the rest as a seed, and `entries.md` holds that seed.

    ## Notes
    - There is no `checks.md` in the change folder, so there are no acceptance checks to read.
    - The spec's end-to-end path is the retro skill's text, since the skill is prose a model follows. The closest runnable path is the change's own test, which I ran.
    - The Step 2 paragraph names the key, its value and the figure, with disposition `/sdlc:setup tune`. It says "never a seed and never a proposed value", and that a small `n` argues against nothing. This matches the intent's Outcome.
    - Step 7's end line is conditional: "When the process pass found a setting…; with none, leave it out". This covers the Outcome's "no such line" case.
    - The intent says the line names `/sdlc-factory:tune` too when the setting is the factory's. That part is deferred to the seed, as D1 decided.
    - I read the build record and the diff only, so I didn't test the paragraph's "Read no tune output" claim or its figure names against what `retro.py` counts actually hold.
    - The gate record `build/round-1.gate.md` shows PASS for attempts 1 and 2 (`./check.sh --round --remote`, scope round). I didn't rerun the gate.

    ## Evidence
    I read `intent.md`, `decisions.md`, `entries.md`, the gate record, the builder's `round-1.md` and the full diff. The diff touches `skills/retro/SKILL.md` (Step 2, Step 3 and Step 7), `docs/REFERENCE.md` (one sentence) and `tests/test_skills

    I ran `uv run --group dev pytest -q tests/test_skills.py -k "points_to_tune"`. It passed (1 passed, 664 deselected). The test asserts the Step 2 phrases, the **Tune** disposition in Step 3 and the exact Step 7 end line with its condition.

