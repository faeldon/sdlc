---
id: 266
slug: split-draft-fences
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:54Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-46]
serves: [O6]
origin: self
---

# 266 — A spec-writer's reply splits into draft and questions where its author meant

## Problem

`split_draft()` (`plugins/factory/scripts/factory.py`) splits the spec-writer's reply into the
draft, its questions and any preamble: the draft runs to the last bare `---` after the
frontmatter that sits outside a fence. On 240-spec-failure-metrics and
246-own-files-and-readable-escalations the split landed in the wrong place, so the draft or its
questions came back cut or merged, and each needed `agent --task spec --recheck`. The bug as
filed blames a fence in the notes, but `split_draft()` has tracked fences since 105; what
actually broke is unconfirmed. The replies are in history (`runs/spec-draft.md` and
`runs/spec-questions.md`, before `Close 240-…` at 8128f1f and `Close 246-…` at 496f0eb).

## Outcome

- The cause is found from those two replies and named in the change.
- A reply shaped like either one splits into the draft and the questions its author meant.
- A test built from each shape fails before the fix and passes after.
- **Moves O6:** a spec draft reaches its person whole, without a recheck run.

## Approach

- Rebuild each reply from its recorded draft and questions, and run `split_draft()` on it.
- Fix the split for the shape that breaks it: a `---` in the questions (a rule, not the closing),
  an unclosed fence, or a `~~~` fence, whichever the replies show.
- Tests in `tests/test_factory*.py`, one per shape found.

## Constraints

- The draft stays the reply's own characters: nothing is re-joined (the function's contract).
- A `---` inside a fence is still the draft's text.

## Open questions

- If the recorded files don't reproduce it (they hold the split's output, not the raw reply),
  is the spec-writer's session transcript the source, or is a test from the likely shapes enough?
