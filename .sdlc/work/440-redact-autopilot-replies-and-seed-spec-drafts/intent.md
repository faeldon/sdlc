---
id: 440
slug: redact-autopilot-replies-and-seed-spec-drafts
tier: 1
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T04:44Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-17-10
depends_on:
serves: [O6]
origin: self
---

# 440 — Redact autopilot's replies and a seed's spec draft with the host's patterns

## Problem

414 made every reply `factory.py agent` files for a change pass through the base branch's
`[evidence] redact` patterns (`_host_redacted()`, `plugins/factory/scripts/factory.py`), so a
filed reply and its evidence record never disagree, and a host's secret or internal name a reply
quotes is written as `<redacted>`. Two filings it left out still run through `_placeholders()`
alone:

- **Autopilot's own replies.** `cmd_autopilot_agent()` files the planner's `wave` reply as
  `.sdlc/reports/autopilot/<id>/waves/wave-<n>.md` and the intent-writer's as
  `.../intents/<seed>.md` with `reply = _placeholders(reply, main)`, and no `_host_redacted()`.
- **A seed's spec draft.** `cmd_seed_spec()` files the spec-writer's reply for a seed group through
  `_file_draft(main, folder, _placeholders(reply, main))`, also with no `_host_redacted()`. That
  draft does not stay in the ignored seed folder: `open-seed` moves it into the change's `runs/`,
  and `write-spec` copies it byte for byte into `spec.md`, both committed with the change.

So a host that lists a pattern in `[evidence] redact` gets it redacted from every change reply
but these, and the spec draft is the one that reaches its history. 414 left them because they owe
no evidence record; the redaction protects the host's text, though, not the record. The idea is
2026-12-17-10, carried forward from 414's notes.

## Outcome

- With the base branch's `[evidence] redact` set, a seed's `runs/spec-draft.md` (and so the
  `spec.md` `write-spec` copies from it) holds no match of a pattern: each is written
  `<redacted>`, as a change's reply is. A test runs `cmd_seed_spec()` with a fake spec-writer
  reply holding a match and fails if the draft keeps it.
- Autopilot's `waves/wave-<n>.md` and `intents/<seed>.md` hold no match either. A test runs
  `cmd_autopilot_agent()` for each task under a live-run marker with a fake reply and fails if
  the filed reply keeps one.
- With no `[evidence] redact`, both are filed exactly as they are today
  (`_placeholders()` alone), which the same tests check.

## Adds or removes

Adds nothing new: the two filings call the `_host_redacted()` the change replies already go
through. Removing a step would not do instead; the only alternative is leaving the host's patterns
unredacted in the one draft that is committed.

## Approach

In `plugins/factory/scripts/factory.py`, wrap both filings as `cmd_agent()` wraps a change's
reply: `_host_redacted(_placeholders(reply, main), main)` in `cmd_autopilot_agent()` and in
`cmd_seed_spec()`, the patterns read from the base branch by `evidence_redact(main)` as now. Then
add the two tests above, beside `test_a_reply_is_filed_redacted_as_its_record` in
`tests/test_evidence_record.py` (or the autopilot and seed tests' own files, where their fixtures
already live), using its `base_redacts()` helper and `HOST_PATTERN`. Update
`_host_redacted()`'s docstring to name the two new callers, and the README's or REFERENCE.md's
line on `[evidence] redact` if it says which replies are redacted.

## Open questions

- None the build can't settle: whether a reply filed before the pattern was set is re-redacted is
  out of scope here, as it is for change replies (`defuse` handles a change's folder only).
