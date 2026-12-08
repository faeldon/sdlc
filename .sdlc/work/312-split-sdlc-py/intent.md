---
id: 312
slug: split-sdlc-py
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:58Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-11-22-46
depends_on: [298, 299, 302, 303, 304, 305, 306, 307, 308]
serves: [O6]
origin: self
---

# 312 — sdlc.py's self-contained jobs move into modules of their own

## Problem

`scripts/sdlc.py` is 12,291 lines, up from 9,884 before its last split and 11,322 at the
retrospective of 2026-11-22, and it changes together with `docs/REFERENCE.md` in nearly every
change. The jobs it took on since stand alone: among them the update check (`check_update()`,
`update_nudge()`, the update cache), the base branch's CI reading (`base_ci()`, `CI_CACHE`), and
upstream bugs (`upstream_send()`, `UPSTREAM_INPUT`, `UPSTREAM_RECORD`); others may, such as setup's
drift and readiness, or the register's intake. Each is code a change must read the whole file
around to touch, which the factory has just split out of `factory.py` for its own evidence (292)
and park (293) code.

## Outcome

- Each job that stands alone lives in its own module under `scripts/`, loaded by path and bound to
  a live view of `sdlc.py`'s globals as `closing.py`, `retro.py` and `board.py` are, its docstring
  the contract for its rules; `sdlc.py` keeps only the calls into it and what other modules read.
- Every behaviour is unchanged: the same commands, JSON, refusals in the same words, caches and
  records, and every test passes with no test removed, skipped or renamed.
- `tests/test_modules.py` knows each new module's boundary as it knows `closing.py`'s, the Windows
  rules cover each, and AGENTS.md and REFERENCE.md point to each docstring instead of restating
  its rules.
- `sdlc.py` is measurably smaller, the figure in the change's notes.
- **Moves O6:** core's code behind updates, CI and upstream bugs can be changed without reopening
  the whole of `sdlc.py`.
