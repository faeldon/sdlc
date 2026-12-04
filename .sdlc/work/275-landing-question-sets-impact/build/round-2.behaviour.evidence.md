# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f34e6d59-6d69-40b7-bd71-82b0dc0f7995
Task: review

### Call 1

Command:
    grep -n "impact=" docs/REFERENCE.md | head; ls .sdlc/work/275-landing-question-sets-impact .sdlc/work/275-landing-question-sets-impact/build; cat .sdlc/work/275-landing-question-sets-impact/build/round-2.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: cd39c25368098d5d
    Exit: 0
    Seconds: 382.7
    Waited: 202.1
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
    cat .sdlc/work/275-landing-question-sets-impact/checks.md; grep -n "impact" .sdlc/work/275-landing-question-sets-impact/spec.md | head -30
Exit: 0
Output:
    41:   - `test_train_begin_stores_the_persons_impact`
    42:   - `test_train_begin_refuses_an_impact_not_by_person`
    43:   - `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values`
    44:   - `test_factory_impacts_match_sdlcs`
    45:4. **R4. The change lands with the person's impact.** `land <NNN> --by person` reads its change's
    46:   train entry (`train_names()`, as `_train_fix()` does). When that entry holds an `impact`, it sets
    47:   that value on `intent.md`'s `impact:` line through `_set_impact()`. Otherwise it sets the
    49:   - `test_a_batch_landed_with_a_changed_impact_stamps_it`: the commit's `intent.md` reads the
    52:5. **R5. The commit says whose impact it is.** When the person's impact was set, the change's
    53:   commit ends `Sdlc-Landed: by=person impact=<person's> proposed=<approver's, or unset>`, and any
    55:   `parse_trailers()` reads it back as `landed: {"by": "person", "impact": …, "proposed": …}`, and
    57:   - `test_a_changed_impact_is_recorded_on_sdlc_landed` (`tests/test_land.py`)
    58:   - `test_sdlc_landed_reads_back_impact_and_proposed` (`tests/test_metrics.py`)
    59:6. **R6. The person can supply an impact the approver didn't.** When `decision.md` has no
    60:   `- IMPACT:` and the train entry holds a person's impact, `_land_readiness()` no longer refuses
    61:   with `no impact to set`, and the change lands with the person's impact. The `decision.md proposes
    63:   `test_a_persons_impact_lands_a_change_with_none_proposed` fails if the refusal stands or the
    65:7. **R7. `impact: major` stays a signal.** `land_signals()` reads only the approver's `decision.md`,
    66:   never the train's stored impact. A change whose approver proposed `major` keeps the
    67:   `impact: major` signal and `clear: false`, and `land --by auto` refuses it, whatever the person

### Call 3

Command:
    sed -n 1730,1746p docs/REFERENCE.md; git diff --stat HEAD~0 | tail -3; git status --short | head
Exit: 0
Output:
    before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries
    the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose commit has it; no other
    change has the field.

    A stop is the person: an entry the harness sent (a background task's notice, a compaction summary)
    is counted as `harness=`, and a slash command other than the plugins' skills (`/reload-plugins`)
    as `command=`, both on `Sdlc-Totals`, and neither is a stop. Each stop beyond the gates and
     tests/test_metrics.py                |  17 +++
     tests/test_train.py                  |  70 +++++++++++-
     9 files changed, 430 insertions(+), 63 deletions(-)
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/metrics.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_train.py
    ?? .sdlc/work/275-landing-question-sets-impact/

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_metrics.py -k "impact" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 331 deselected in 35.11s

