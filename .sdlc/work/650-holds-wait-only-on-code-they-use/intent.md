---
id: 650
slug: holds-wait-only-on-code-they-use
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T02:41Z
updated: 2026-12-28
shipped: 2026-12-28
idea: [2026-12-28-10, 2026-12-28-11]
depends_on:
serves: [O6]
origin: self
---

# 650 — A factory build waits only on code it uses

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A held build waits hours for changes whose code it never uses, and the landing train would have
absorbed most of what it waited on.

- **Overlap holds (2026-12-28-10).** When a change's or a seed's `start` finds open changes that
  edit a file its texts name, `held_question()` (`plugins/factory/scripts/holding.py`) recommends
  the hold whenever any of them reaches the same code (`recommended = "hold" if first or
  any(same_code(w) ...)`, line 177), and a chosen hold waits on every overlapping change, not only
  those in the same code (`held_on = holding or waits`, line 169). `runs/held.md` records only the
  ids, so nothing afterwards can tell a dependency's hold from an overlap's. Measured over the
  records of 556-644 (2026-12-28): 170.7 held hours, 53.2 of them true code dependencies and 88.8
  overlap holds. Building alongside cost anything in 28 of 237 path-sharing pairs; a resolve costs
  about 2 minutes with its re-review; most of that cost was 4 red tips where two changes broke each
  other's tests with no text conflict. About 63 of the hours were one burst on 2026-12-26, much of
  it typed before 592 added the recommendation, and since 2026-12-27 holds saved about 3 h.
- **Declared waits (2026-12-28-11).** A `depends_on:` wait holds first, so no overlap rule reaches
  it, and drafts propose one for an ordering preference as readily as for code the change uses:
  555 waited 19.4 h on 553, 577 1.4 h on 572 (using none of its 59 new symbols), 595 10.4 h on 589
  (advice text naming `/sdlc:setup register`), and 603 16.9 h on 595, about 48 h. Both the
  autopilot's `intent-writer` (`plugins/factory/agents/intent-writer.md`, "the change numbers, or
  seed ids, it must land after") and `/sdlc:intent` (`skills/intent/SKILL.md`, "Ask too whether it
  waits on another open change") invite it.

## Outcome

- An overlap question recommends `yes` (build now, the train absorbs it), whatever the overlap's
  measure, with the reason in one sentence; the hold stays one answer away, and the question still
  says which overlap is in the same code.
- A hold chosen on overlaps alone waits only on the changes in the same code (`same_code()`), when
  any is; on all of them only when none is. A `depends_on` or unread-path hold is unchanged.
- `runs/held.md` records, for each id it holds on, whether it is a dependency (`depends_on`, or an
  unread path) or an overlap, and its reader gives that apart from the ids, so a later measure can
  count the two kinds without rereading transcripts. Old records with no kind still read.
- The intent-writer and `/sdlc:intent` propose a `depends_on:` id only for an open change whose
  new code, interface or file this one uses; an ordering preference is left to the landing train,
  and the person can still declare one.
- Tests fail without each: the recommendation, the hold's narrower set, the recorded kind and its
  reader; the prompt texts are pinned where the repo pins prompt wording.

## Adds or removes

Removes a recommendation and narrows a default; adds one line to a record and one rule to two
prompts. Dropping the overlap hold altogether was turned down: the rule can't tell a real
dependency from an intent alone, and would miss a port of another change's text (615); it stays
one typed answer away.

## Affected

- **Area:** the factory's holds (`start`'s question, `hold`, `held.md`), the autopilot's intent
  drafts, and core `/sdlc:intent`'s question about waits.
- **Files & components:** `plugins/factory/scripts/holding.py` (`held_question()`,
  `_recommended()`, `cmd_hold()`), `scripts/run_records.py` (`held()` and its regexes),
  `plugins/factory/agents/intent-writer.md`, `skills/intent/SKILL.md`, the build skill's
  `hold.md`, the factory README's account of holds, and their tests.
- **Downstream:** the board and `status`, which read `held()`; the person, who sees the new
  recommendation at every overlap question.
- **Contracts:** a hold is the person's answer and never autopilot's; the records ledger vouches an
  approving hold before it is written; `sdlc` reads a factory record only through
  `run_records.py`.

## Constraints

- No hold is taken or dropped without the person's answer; autopilot still never holds.
- A `held.md` written before this change reads as it does today.
- `skills/intent/SKILL.md` and the factory skills stay inside their size budgets.

## Open questions

- ~~Should the retrospective count dependency holds and overlap holds as a figure now?~~
  Resolved: no; the spec records the kind only (R5, R6), a figure left to a later change.
- ~~Does `seed`'s own `depends_on` (from an entry's `After:` seeds) change?~~ Resolved: no; an
  `After:` seed's change stays a `dependency` (spec R5, Design).
