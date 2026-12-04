---
id: 276
slug: stop-on-agent-ledger-edit
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T11:01Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-5
depends_on:
serves: [O6]
origin: self
---

# 276 — A factory run stops when an agent edits decisions.md or spec.md

## Problem

Left undone by 241-requirements-the-factory-checks: "the run never checks the builder's own edits
under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's
`→ decided:` answer itself." The builder has Edit and Write in the change's worktree, and the
change's folder is in it. The rule that no agent edits an approved spec or answers for the person
is stated (AGENTS.md, *The factory*: `move_spec()` is the one fixed edit of `spec.md`), but nothing
enforces it for `decisions.md` and `spec.md`.

## Outcome

- A run records the hashes of `decisions.md` and `spec.md` before each agent session and checks
  them after; an agent's change to either is a stop, naming the file.
- The script's own writes (`decisions`, `move`, `write-spec`, the supervisor's recorded answers)
  are recorded as the run's, so they never trip it.
- Tests: a builder session that edits `decisions.md` stops the run; `move` and `write-spec` don't.
- **Moves O6:** the person's answers and the approved spec are theirs alone, by check, not by
  trust.

## Approach

- Around each `factory.py agent` session (`plugins/factory/scripts/factory.py`), hash both files
  before and after, and record a stop on a change, as the evidence check records its own.
- Each script write to either file updates the recorded hash.
- Tests in `tests/test_factory*.py`.

## Constraints

- Agents that judge have no Write; this guards the builder and the resolver, which do.
- `verdicts` decides from the run's own records.

## Open questions

- Is the supervisor's own `Edit` of `decisions.md` (recording an answer) seen as the run's, or
  should every answer go through a script command first?
