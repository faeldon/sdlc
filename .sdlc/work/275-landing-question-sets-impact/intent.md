---
id: 275
slug: landing-question-sets-impact
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T11:00Z
updated: 2026-12-05
shipped: 2026-12-05
idea: 2026-12-04-16
depends_on:
serves: [O6]
origin: host
---

# 275 — The landing's question lets the person change the impact

## Problem

"`/sdlc-factory:land` stamps the approver's impact. An approver said `major`, the person judged
`minor`, and the only way to land it with `minor` was to ship by hand." Seen in a host. The
landing's question offers `yes / yes, with a fix / leave one out / no`; none of them sets the
impact, and `land` writes the approver's (`read_impact()`, `_set_impact()` in
`plugins/factory/scripts/landing.py`). A release's version bump follows the impact, so a wrong one
ships as the wrong version.

## Outcome

- The landing's question lets the person change a change's impact, as ship's "edit the message"
  does, and the change lands with the person's.
- The commit records the impact as the person's when they changed it, so a retrospective can tell
  the approver's call from theirs.
- Tests: a batch landed with a changed impact stamps it; one without keeps the approver's.
- **Moves O6:** the person corrects a call at the landing instead of leaving the factory for it.

## Constraints

- Changes a skill's WAIT (land's question), so Tier 2.
- Words never go on a command line: a changed impact is one of the fixed values (`patch`, `minor`,
  `major`), passed by value, never prose.
- `impact: major` stays a signal: a batch with one never lands without asking.

## Open questions

- ~~A new answer (`yes, with impact`) or a part of `yes, with a fix`?~~ Resolved: `yes, with a
  fix` becomes `yes, with a change`, covering a fix, an impact or both (spec R2, R8).
- ~~Does a changed impact make the batch not clear, so a self-approving landing asks?~~ Resolved:
  it can't arise there; only a person's yes carries one, and `--begin` refuses it otherwise (spec
  R3, R7).
