---
id: 460
slug: hold-only-on-depends-on
tier: 2
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T07:54Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-18
depends_on:
serves: [O3]
origin: self
---

# 460 — A change holds for another only on depends_on, and a same-code overlap is a signal

## Problem

**A same-code overlap holds a change that the landing would have absorbed (2026-12-19-18).**
`waits_on()` in `plugins/factory/scripts/holding.py` gives each wait a `hold`: true for a
`depends_on` wait, and true for an `edits` wait "in the same code" (302 R6), a function or heading
the new change's intent or spec names whose span, at the open change's fork (`symbol_spans()`),
the open change's diff reaches (`overlap_of()`'s `touched`). A true `hold` makes `held_question()`
put `yes, build once <n> land` first and `yes` second, and autopilot (`autopilot.py`, `got["hold"]`)
holds the seed it opens. The landing train resolves overlaps routinely: about 61 changes carry a
`runs/land-resolved` record and about 40 a resolver session, against 28 ever held, so building now
and resolving at the landing is usually cheaper than waiting a whole build out.

The same-code test is also coarse. The new change has no diff yet, so it can only ask whether the
open change edits inside a function the new change's text names: a spec that names many functions
(457's names `needs_of`, `column`, `answered`, `decide_step`), or two edits in different parts of
one long function, reads as the same code.

**A released hold's yes is voided by an overlap `start` would never hold for.** `release_state()`
refuses to start an approved hold when `start` now gives a wait the yes didn't weigh (not on its
`HELD:` or `SEEN:` lines), whatever its kind, so a file-only overlap opened after the yes spends
the person's yes and asks the question again.

## Outcome

- A change holds for another by default only on a `depends_on` wait: `waits_on()`'s `hold` is
  true for `depends_on` alone (and for a path git couldn't read, which still errs towards asking).
- A same-code overlap is still measured and shown, with its `touched` symbols, as a signal in the
  question's text and preview, `yes` first and `yes, build once <n> land` left on `hold.typed`, as
  a file-only overlap is today; the question says it is in the same code, so the person can still
  type the hold.
- `release_state()` voids an approved hold's yes only for a new `depends_on` wait (or an unread
  one); a new `edits` wait, same code or not, is shown when the run starts and stops nothing.
- Autopilot opens and builds a seed whose only waits are `edits` overlaps, as the landing train
  absorbs them; a `depends_on` wait still holds it.
- `waits_on()`'s docstring, the factory README's paragraph on holds and the build skill's
  *What the change waits on* say the new rule, and the tests that pin 302 R6's same-code hold are
  updated to it.

## Adds or removes

Removes a rule rather than adding one: the same-code hold goes, and the measure stays as
information. Dropping the measure altogether would be simpler, but it is what lets the person see
a real clash (two changes giving one function different meanings, as 457 and 459 did with
`dur()`) and type the hold, and the supervisor raises that clash in words.

## Affected

- **Area:** the factory's waits and holds: `start`'s `waits_on` and `hold`, the question's
  answers, the release of an approved hold, autopilot's opening of a seed.
- **Files & components:** `plugins/factory/scripts/holding.py` (`waits_on()`, `held_question()`,
  `release_state()`), `plugins/factory/scripts/autopilot.py` where it reads `hold`,
  `plugins/factory/README.md`, `plugins/factory/skills/build/SKILL.md`, and the tests that pin
  302's hold rule.
- **Downstream:** a person answering `/sdlc-factory:build`'s question, an approved hold waiting in
  a supervisor session, and autopilot's runs.
- **Contracts:** a skill's WAIT (what `yes` and the hold's answer approve is unchanged; only which
  answer comes first and when a released yes is spent); `run_digest()` and the `HELD:`/`SEEN:`
  record, which existing held changes carry; `tests/test_skills.py`'s WAIT and preview rules.

## Constraints

- An approving hold already recorded keeps working: its `HELD:` and `SEEN:` lines read as they do.
- Nothing starts a run the person didn't approve: the change is only in which answer the dialog
  offers first, and in which new waits spend a released yes.
- `depends_on` keeps holding, and so does a seed's `After:` line, which becomes `depends_on`.

## Open questions

- ~~Should a same-code overlap stay a landing signal for `land-check` (so a train it lands in asks
  rather than approving itself), or is the train's resolver and its re-review enough?~~ Resolved: no new signal (spec, Alternatives rejected); a resolved conflict already gives the `resolved` landing signal until a landing review passes it.
- ~~Does autopilot need a bound on how many open changes may share a function before it holds one,
  since no person is there to type the hold?~~ Resolved: no; autopilot never reads `waits_on()`, and its planner keeps same-code seeds out of one wave (spec, Design).
