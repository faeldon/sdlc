---
id: 302
slug: hold-by-overlap-degree
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T12:55Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-07-30
depends_on: [301]
serves: [O3]
origin: self
---

# 302 — Offer a hold only when an open change's overlap is more than a shared file

## Problem

`waits_on()` in `plugins/factory/scripts/factory.py` proposes a wait, `edits <paths>`, for every
open change whose diff (`_changed_paths()`) touches any file the change's intent or spec names
(`named_paths()` over `change_texts()`). One shared file is enough, whatever the open change does
there and however the file is named, and `start` then puts `yes, hold until … land` first in the
run's question. On 2026-12-07 most holds came from it, and several overlaps were trivial: 299 was
proposed for a hold on 300 because its intent names `evidence.py` only as an entry for the heat
indicator's file list, and again on 301 for a different part of `run_state.py`; 300 on 295 for one
agent file that 295 only rewrapped. A landing train already absorbs a small overlap (its resolver
merges a conflict and every reviewer at the run's depth reads the result before the change closes),
so a hold proposed for a small overlap costs more wall-clock than it saves.

## Outcome

- Each `edits` wait carries a measure of its overlap, beside the shared paths: how much of each
  shared file the open change's diff touches, whether the change's intent or spec names a function,
  section or symbol in that file that the open change's diff also touches, whether a shared path
  is only mentioned (a list entry, a doc reference, not something the change says it will edit),
  and whether a shared path is in the base branch's `[review] sensitive`.
- `start` offers the hold first (`hold` given, `yes, hold until … land` the first answer) only for
  a `depends_on` wait or an `edits` wait whose overlap is in the same code; a smaller overlap is
  still shown in the question and its preview, named with its measure, with `yes` first and the
  hold offered as a typed answer.
- A `depends_on:` wait is a hold exactly as today, and `hold`, `runs/held.md` and the landing
  train are unchanged.
- The rule that decides "in the same code" is the script's, stated in `waits_on()`'s docstring
  and the build skill, and each case has a test, today's examples among them.
- **Moves O3:** a change waits on another only when landing them apart saves more than it costs.
