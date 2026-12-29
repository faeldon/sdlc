---
id: 675
slug: seed-filters-say-where-each-seed-is
tier: 2
impact: minor
stage: shipped
created: 2026-12-29
opened: 2026-12-29T14:24Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-29-11
depends_on:
serves: none
origin: self
---

# 675 — The board's seed filters say where each seed has got to

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board's Seeds drawer has four filters, `Not taken`, `All`, `Ready to build` and `Needs a
decision` (`SEED_FILTERS`, `scripts/board.html`), and they answer two different questions at once:
whether work on a seed has started, and whether someone has ranked it. So they overlap and
mislead:

- A seed whose spec is being drafted still shows under `Needs a decision`.
- A seed waiting on another (`After:`) is counted nowhere. On 2026-12-29 seed `2026-12-29-6` was
  in the register, yet the Seeds button read 0 and `Not taken` was empty: the drawer draws a
  waiting seed only under `All`, in a `Waiting` section, and `status` says only "1 waiting on
  earlier seeds", naming none, with or without `--all`.
- The button's number is `next_up()`'s `startable` (`scripts/sdlc.py`): what can start now, never
  a waiting seed. The person reads it as "what is left in the register", and it isn't that.

The person's words: "the number reflected on the dashboard in the seeds should reflect all the
seeds that are in the register but have not yet started its intent or its build."

## Outcome

- The drawer has three filters on one question, where the seed has got to: `Not started`, `In
  progress` and `All`. Every open entry is in exactly one of the first two, and their counts add
  up to `All`'s.
- `Not started` is where the drawer opens and is the number on the Seeds button: every entry no
  seed draft and no open change holds, a waiting one included. A waiting row says what it waits
  on in place of a build command.
- `In progress` lists each entry a draft or an open change holds, each row saying which.
- A `Not started` row says whether it can start (with its command), waits on another, or is
  unranked: the ranking is a tag on the row, no longer a filter.
- `status` gives the same count in the same words, and `status --all` names each waiting seed
  with what it waits on.
- With the register as it stood on 2026-12-29 (one waiting seed, the rest held), the button
  reads 1.

## Adds or removes

It removes two filters and replaces the count's rule; it adds one filter (`In progress`), a tag
on a row, and the waiting seeds' names in `status --all`. Removing alone would not do: dropping
the two ranking filters still leaves a waiting seed uncounted, which is what the person asked to
have fixed.

## Affected

- **Area:** the board's Seeds button and drawer, the register reading the board and `status`
  share, and `status`'s Next up section.
- **Files & components:** `scripts/board.html` (`SEED_FILTERS`, `seedsView`, `seedRow`),
  `scripts/board.py` (`register()`), `scripts/sdlc.py` (`next_up()`'s `startable`, `status`'s
  printing), `tests/test_board.py`, `tests/test_board_browser.py`, `tests/test_next_up.py`,
  `tests/fixtures/board/`, `docs/REFERENCE.md` (the board's Seeds passage), and
  `skills/status/SKILL.md` if `status`'s words change.
- **Downstream:** every host's board and `status`. The factory's supervisor and `/sdlc:status`
  read the Next up section; autopilot reads its candidates from `next_up()`.
- **Contracts:** the board writes nothing and builds every node with `textContent`; its register
  is `next_up()` reshaped, never re-ranked; the rules changes 450, 455, 661 and 667 set for the
  count and the filters, and the tests that pin them; `[ui]` paths, so the ui and ux reviewers
  join; `docs/FEATURES.md` and `docs/PROCESS.md` if they name a filter.

## Constraints

- The board and `status` never disagree on the count: both read it from one place.
- The order `status` ranks seeds in, and what it recommends next, do not change.
- What can start now stays readable: autopilot and the supervisor still learn which seeds a
  command can open.
- A held row never offers a command, and a waiting row never offers one either.
- The drawer keeps the person's chosen filter across polls, and keeps focus.

## Open questions

- ~~When does a seed leave the `Not started` count: once a seed draft exists for it, or only once
  its change is opened? The notes propose the first, and the person has not answered.~~ Resolved: once a seed draft holds it, as the code's `holds` already reads it (spec R1)
- ~~Do `status`'s own `Ready to build` and `Needs a decision` groups change their words, or stay,
  with only the count and the waiting seeds' names added? The status skill's order of picks
  reads those two headings.~~ Resolved: they stay; `status` gains a `Not started · In progress` line beside them (spec R4, R14)
- ~~Is `startable` kept beside the new count, for the readers that need "can start now", or
  replaced?~~ Resolved: kept, unchanged, with `not_started` and `in_progress` beside it (spec R4, R5)
- ~~What is the tag for an unranked seed called: `unranked`, or something else?~~ Resolved: `unranked`, by the rule the groom pass uses (spec R10)
- ~~Does the `Waiting` section under `All` stay, or do waiting rows sit in their theme's group with
  the rest?~~ Resolved: it goes: a waiting row sits in its theme's group (spec R8)
