---
id: 636
slug: unseen-cases-under-their-head
tier: 1
impact: none
stage: shipped
created: 2026-12-27
opened: 2026-12-27T12:34Z
updated: 2026-12-27
shipped: 2026-12-27
idea:
depends_on:
serves: [O6]
origin: self
---

# 636 — Unseen cases read only their own head, and the docs name seed-spec's session

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two nits left open by recent changes, taken in together.

`landing.unseen_cases()` (632) decides whether a change's skills' cases gave a result the landing's
question never showed: it lists the change's result lines (`failed`, `hit the environment`,
`inconclusive`, `skipped`) and counts one as seen when the same line is anywhere in the change's
recorded block of the last question (`read_shown()`). The block holds every part the question
showed, the approver's `- SHOWN:` notes, findings and nits among them, so a result line that
appeared under another head, by an agent's words, counts as seen though the `Skills' cases` part
never showed it, and the change lands on a yes that never saw it (nit 2026-12-27-25, raised by
632's security review).

`AGENTS.md`'s *The factory* paragraph, the factory README's *Mechanism* list and `landing.py`'s
docstring each say `agent` is the one place `factory.py` runs a `claude` session. `seed-spec`
(`cmd_seed_spec()`) runs one too, through the same `_claude()`, for a seed's spec draft before any
change exists (nit 2026-12-27-19, from 627).

## Outcome

- A result line counts as seen only when the last question showed it as an item under the change's
  `Skills' cases` head; the same words under any other head leave it unseen, and the change is left
  out of the train with its way on, as an unseen result is today.
- The three docs name both places `factory.py` runs a `claude` session, `agent` and `seed-spec`,
  and nothing else in them changes.

## Approach

Nits taken in: 2026-12-27-19, 2026-12-27-25

- `unseen_cases()` builds `seen` from `block_items()` over the recorded block, keeping only the
  items whose head is `Skills' cases`, and compares each result line bare of its `  - ` against
  them. A missing record or entry still leaves every result unseen.
- A test in `tests/test_landing.py` (or wherever `unseen_cases()`'s tests live): a record whose
  block holds a result line's words under another head (a `Shown at landing:` note) and not under
  `Skills' cases` names the result unseen; the same words under `Skills' cases` name it seen. It
  fails against today's code.
- Reword `AGENTS.md` (*The factory*: "`factory.py agent` is the one place it runs a `claude`
  session"), the factory README (*Mechanism*, `agent`'s line) and `landing.py`'s module docstring
  to say `agent` and `seed-spec` are where it runs one, both through `_claude()`.

## Affected

- **Area:** the factory's landing question, and the docs on where the factory runs `claude`.
- **Files & components:** `plugins/factory/scripts/landing.py` (`unseen_cases()`, its docstring),
  its tests, `AGENTS.md`, `plugins/factory/README.md`.
- **Downstream:** every landing of a change whose skills' cases are in scope.
- **Contracts:** the landing's yes covers only what its question showed (632 R6, R7); the record of
  what a question showed is the factory's own state (`read_shown()`).

## Constraints

- A missing or shorter record leaves more out, never less.
- No new command, file or step; the record's format is unchanged.

## Open questions
