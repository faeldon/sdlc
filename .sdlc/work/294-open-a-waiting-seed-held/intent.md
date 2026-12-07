---
id: 294
slug: open-a-waiting-seed-held
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T08:24Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-07-21
depends_on: [293]
serves: [O3]
origin: self
---

# 294 — A seed waiting on opened seeds can be opened now and held on their changes

## Problem

A register entry's `After:` line keeps a seed back until every seed it names has left the register:
`_seed_state()` in `scripts/sdlc.py` reads such a seed as `waiting` while a title its `After:`
names is still open, and `status` lists only `ready` seeds. `factory.py seed` (`cmd_seed()`) takes
only what `status` lists, so it refuses a waiting seed with
`isn't among status's open seeds: unknown, or an open change takes it`, which names neither real
reason. `/sdlc:intent <id>` reads the same list.

Since 291 the factory has a better place for that wait: a change can be opened and held
(`factory.py hold`, `runs/held.md`) until the changes its `depends_on:` names have landed. A held
change is queued and on the board, and a Tier 2 held at `stage: plan` drafts its spec only when it
is released, on that day's `main`, so its spec never goes stale behind the wait. But a seed whose
`After:` seeds are already open changes can't reach that hold: it can't be opened until those
changes close and its `After:` seeds leave the register. Found with 2026-11-22-46
(`After: 2026-11-22-45`) while -45 was being built as 293.

## Outcome

- A seed whose `After:` seeds are each taken by an open change (named by its `idea:`) can be opened,
  by `/sdlc-factory:build <id>` and by `/sdlc:intent <id>`, with those changes' numbers on its
  `depends_on:`, and the run's question offers the hold first, as it does for any change that
  waits. Opened and held that way, a Tier 2 is held at `stage: plan` with no spec yet: its spec is
  drafted when it is released.
- A seed whose `After:` names a seed no change has taken yet is still kept back, as today.
- Every refusal for a seed that isn't open says why: it waits on its `After:` seeds (naming each
  one, and whether a change has taken it), an open change already takes it, or no entry has that
  id.
- `status` and the board still show a waiting seed as waiting until it is opened, and once opened
  it is a held change, never both.
- **Moves O3:** a seed planned to follow another is queued the day it's decided, instead of a
  person remembering to come back for it.
