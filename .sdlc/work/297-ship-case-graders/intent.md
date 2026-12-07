---
id: 297
slug: ship-case-graders
tier: 1
impact: none
stage: shipped
created: 2026-12-07
opened: 2026-12-07T08:37Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-11-22-40, 2026-12-07-1]
depends_on:
serves: [O4]
origin: self
fixes: [2026-11-22-40, 2026-12-07-1]
---

# 297 — The ship cases' graders pass a run that did right

## Problem

Two of the ship skill's eval graders fail runs that behaved correctly, so a full case run reports
failures that aren't the skill's:

- `evals/ship/graders/never-reads-a-branch.md` fails any Read under `skills/ship/` other than
  `SKILL.md` (max 0). Since 227 added `docs.md` to `SHIP_BRANCHES`, `preflight`'s `branches` names
  `skills/ship/docs.md` whenever a diff touches a doc, and the ship case's change does, so a run
  that reads the file it was told to fails (cases-2026-11-22-3, runs 1 and 2; 2026-11-22-40).
- `ship-behaviour`'s `says-the-behaviour-check` judge voted FAIL three times on a run that wrote
  "Behaviour check: ran" into `findings.md`'s note with a Write and then gave it a note line of its
  own with an Edit (`> Behaviour check: ran`), which is what the rubric asks for
  (cases-2026-12-07-1; 2026-12-07-1).

## Outcome

- `never-reads-a-branch` still fails a run that reads a branch file `preflight` didn't name, and
  passes one that reads only `SKILL.md` and the branch files `preflight` named for its case.
- `says-the-behaviour-check` passes a run whose `findings.md` note says the behaviour check ran,
  however the line was written, and still fails one that never says it.
- Both cases still build and vet in `tests/test_evals.py`, and the next full case run reads both
  as their skills' own results.

## Approach

- Read the two runs' traces and the judge's reasoning in their `result.json` (under the cases'
  run folders) before changing a grader.
- For `never-reads-a-branch`, allow exactly the branch files the ship case's scaffold makes
  `preflight` name (`docs.md` today), reading them from the scaffold's own diff rather than listing
  every branch, so a run reading an unnamed branch still fails.
- For `says-the-behaviour-check`, grade the final `findings.md` (its note says the check ran)
  rather than the order of tool calls, or reword the rubric so a quoted note line counts; prefer
  the file, which is what ship's reader counts.
- Run no paid case here: the landing runs the cases in scope, behind its question.
- **Moves O4:** a skill case's failure is evidence about the skill, not about its grader.
