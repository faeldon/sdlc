---
id: 292
slug: evidence-module
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T06:27Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-07-8
depends_on:
serves: [O6]
origin: self
---

# 292 — The factory's evidence check has a module of its own

## Problem

The evidence code is what kept failing in the window the retrospective of 2026-12-07 read: 244
(evidence from the transcript) and 249 (a cited part of a command) let six escapes through between
them, and six later changes went back over 244 (257, 259, 264, 276, 278, 280), 280 alone reworking
65 of its lines. That code lives in `plugins/factory/scripts/factory.py`, now 10,307 lines and
touched by 18 of the last 30 changes, with the factory README changed beside it 15 times:
`EVIDENCE_ROLES` and `SECRET_NAME` (~2275–2300), `_redacted()` and `redacted_calls()`,
`evidence_run_text()` (~2419), `cited_commands()` (~2513), the refusals `CITED_NEVER_RAN` and
`READ_NOT_RUN` (~2716–2723), `evidence_problems()` (~2743) and `session_calls()` (~6719). Since
2026-12-07 290's `mend_causes()` (~7332) also reads those refusals, to name each mend's cause, so
the evidence rules now have a second reader inside `factory.py`. The rules those functions enforce
are restated in the factory README and AGENTS.md, which is where the docs review kept finding lists
left incomplete. M30 in the direction doc makes this the first of the factory's module splits.

## Outcome

- The evidence code (reading a session's calls from its stream, the record `agent` writes, its
  redaction, reading a reply's citations, the refusals' wording, and `evidence_problems()`'s
  judgement) lives in its own module under `plugins/factory/scripts/`, loaded by path as
  `landing.py` and `autopilot.py` are, pure where it can be (no subprocess of its own), with its
  docstring as the contract; `mend_causes()` reads the refusals from it, so their wording lives in
  one place.
- `factory.py` keeps only the calls into it; every behaviour is unchanged: the same refusals in the
  same words, the same records, the same mend causes, the same pinned copies in
  `scripts/factory_records.py`.
- The factory README and AGENTS.md point to that docstring for the evidence rules instead of
  restating them.
- The module's tests move with it, the suite passes unchanged in count, and `tests/test_modules.py`
  knows the new module's boundary as it knows `landing.py`'s.
- **Moves O6:** the code behind the factory's most frequent stop can be changed without reopening
  the whole of `factory.py`.
