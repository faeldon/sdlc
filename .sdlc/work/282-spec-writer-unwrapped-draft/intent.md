---
id: 282
slug: spec-writer-unwrapped-draft
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:11Z
updated: 2026-12-05
shipped: 2026-12-05
idea: 2026-12-04-57
depends_on:
serves: [O6]
origin: self
---

# 282 — The spec-writer returns its draft unwrapped

## Problem

"The spec-writer's prompt could ask for an unwrapped draft. Both writers wrapped it, and 240's
person had to ask for the fence to go." Left undone by 266-split-draft-fences. On
240-spec-failure-metrics and 246-own-files-and-readable-escalations the spec-writer wrapped its
whole draft in a ``` fence opened in its preamble, so `split_draft()` cut the draft and its
questions in the wrong place and each run needed `agent --task spec --recheck`. 266 taught
`split_draft()` to read through such a wrapper (`_wrapped_end()`), but the writer is still never
told not to wrap: its brief's *What you return* (`plugins/factory/agents/spec-writer.md`) says the
spec starts at its opening `---` with "nothing before" it, and says nothing about a fence around
it. A wrapped draft is still one recheck-prone shape away from a cut draft, and the person still
reads a fenced block in the preview.

## Outcome

- The spec-writer's brief says to return the draft as plain text: no code fence around it, and
  nothing before its opening `---` but an optional preamble line.
- A test in `tests/test_factory_agent.py` (or the brief's pin) fails if the brief stops saying it.
- `split_draft()`'s handling of a wrapped reply (266) stays, for a writer that wraps anyway.
- **Moves O6:** a spec draft reaches its person as written, without a recheck run.

## Approach

- One sentence in `spec-writer.md`'s *What you return*: never wrap the spec, or the questions, in a
  fence.
- One test that pins the sentence.

## Constraints

- `split_draft()` and `_wrapped_end()` are unchanged.
- The spec template and the reply's `---` separator are unchanged.
