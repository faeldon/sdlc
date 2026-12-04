---
id: 250
slug: person-steps-at-landing
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:42Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-12
depends_on:
serves: [O6]
origin: host
opened_by: autopilot
---

# 250 — A person's step a build meets doesn't end the run; it goes to the landing's checks

## Problem

When a factory build meets a requirement only a person can meet, the run ends. Examples are an upload, a known value typed in by hand, an approval on a canvas, or a paid eval. The builder writes `- UNTESTABLE: R<n>: <why>` in its report (`agents/builder.md`). Once that round has been reviewed, `early_stop()` in `plugins/factory/scripts/run_state.py` returns the line as `untestable`. `cmd_verdicts` then counts the run as exhausted, and that skips the rework: `next` is `rework` only when there are no stuck and no untestable lines. So the round's kept changes are never reworked. The approver is asked next (`prompts/approve.md`'s `untestable` part), and the run ends ESCALATE, because the blockers were never code.

The seed has seen this five times:
- one change's round 1 had five reviews and eight kept changes. None was reworked, and the main deliverable was left unbuilt;
- three more changes ended the same way;
- another change ended this way twice in a row, where a paid eval was a requirement.

Change 241 fixed the spec side: a requirement is only what the factory can check unattended, and in a Tier 2's first round the builder now asks `move R<n> to Verification` / `keep R<n>`. That doesn't cover a step the spec didn't foresee, an older spec, a Tier 1 change or a later round. In those cases the builder still has only `UNTESTABLE`, which stops the run.

## Outcome

- The builder can name such a step as a person's: `- PERSON: <what, who runs it>`. It writes that line instead of `- UNTESTABLE:`.
- A round whose report names a `- PERSON:` step still goes on to rework when the arbiter kept changes and rounds are left. `cmd_verdicts` doesn't count the run as exhausted for it, and the approver isn't told the requirement is untestable.
- `land-check` shows each change's person's steps beside its acceptance checks. The person runs or confirms each one at the landing. A change with one carries a signal, so the landing's WAIT never approves itself over it.
- `- UNTESTABLE:` keeps its current meaning: a requirement nothing can show. It still ends the run as it does today.

## Affected

- **Area:** the factory's build run and its landing
- **Files & components:**
  - `plugins/factory/scripts/factory.py`: a `PERSON` line pattern beside `UNTESTABLE_RE`, `early_lines()` and `cmd_verdicts`;
  - `plugins/factory/scripts/run_state.py`: `early_stop()` and the rework/exhausted rule;
  - `plugins/factory/scripts/landing.py`: `land_parts()`, `land_signals()`, `land_question()`/`land_shown()` and `cmd_land_check`;
  - `plugins/factory/agents/builder.md`;
  - `plugins/factory/skills/build/SKILL.md`;
  - the factory README's builder-report and landing descriptions;
  - `scripts/factory_records.py`, only if core must read the new line. Its copies are pinned by `tests/test_modules.py`.
- **Downstream:** anyone landing a factory batch, and autopilot runs. A person's step now reaches the landing instead of ending the run with an escalation.
- **Contracts:**
  - The landing's WAIT approves itself only when no change carries a signal, and a person's step must be one.
  - Autopilot holds its landing and never approves a step on the person's behalf.
  - No agent but the builder runs `checks.md`, and a person's step is not added there for an agent to run.
  - The literal question comes from `land_question()`, never worded by a skill.

## Constraints

- `- UNTESTABLE:` and the 241 first-round `move`/`keep` decision keep their current behaviour. A person's step never stands in for a test the builder chose not to write.
- The person's step is shown and confirmed at the landing. It is never run by an agent, never run by the train loop, and never counted as a passed acceptance check.
- An approver's READY on a change with person's steps doesn't land it unseen. The step is part of what the yes approves, worded by the script.
- The script alone decides whether a round reworks, from the round files, as `early_stop()` does today.

## Open questions

- Is a person's step held in the builder report only, or also copied somewhere the landing reads without the rounds? Examples: the change's folder, or `checks.md`'s neighbour.
- Does the landing question gain its own clause ("its person's steps run or confirmed as shown"), or a fourth answer for a step the person couldn't do?
- Should a `- PERSON:` line be refused (a mend) when it names no requirement or gives no who/what?
- If the approver meets a person's step, is it told about it (a prompt part beside `untestable`)? Or does it judge the change as if the step will be done at the landing?
