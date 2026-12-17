---
id: 411
slug: machine-words-say-what-they-count
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:28Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-14-18, 2026-12-14-19, 2026-12-14-22]
depends_on:
serves: [O3]
origin: self
---

# 411 — The machine's waits and counts say what they mean: a fallback announced, slots named, one claim qualified

## Problem

Three places where the machine pool's words leave the person to guess, each left by the review of
the change that wrote them:

- **A switch to the fixed weight mid-wait is silent (2026-12-14-18).** A step admitted by
  measured fit that loses its CPU reading while it waits falls back to its fixed weight
  (`plugins/factory/scripts/factory.py`, the `# No reading now: the fixed weight for the rest of
  the wait (R8)` branch, near line 5965). Its slot count changes, but nothing says so: the
  "waiting for slots" line printed earlier still names the old count, so a person watching sees a
  wait that no longer matches what it waits for.
- **The admission split reads as a count of steps (2026-12-14-19).** `/sdlc:status`'s Machine line
  (`scripts/sdlc.py`, near line 12477) prints `by measured fit 1, by fixed weight 7`. Those are
  slots, not steps, so the line suggests eight steps where there may be two. 366's R13 fixed the
  words then; nothing pins them now but its test.
- **One README sentence is true only under the default `gate_jobs` (2026-12-14-22).**
  `plugins/factory/README.md` (near line 370) says a gate waiting for cores keeps a free turn "so a
  gate on its fixed weight never starts ahead of it". With the deprecated `gate_jobs = 2`, still
  read, `take_plan()` holds back only one turn, so a fixed-weight gate behind does start: 370's
  review showed it on 10 slots.

## Outcome

- When a waiting step falls back to its fixed weight, the wait says so once, with the new slot
  count, on the same channel as its first "waiting for slots" line.
- `/sdlc:status`'s Machine line names the split as slots: `slots by measured fit 1, by fixed
  weight 7` (or words to the same effect), and the board's matching text, if it has one, agrees.
- The README sentence reads "so under the default `gate_jobs` a gate on its fixed weight never
  starts ahead of it".
- Tests pin the announced fallback and the new Machine words.
- `./check.sh` passes.
- **Moves O3:** a person reading a wait or the machine line knows what it is waiting on without
  asking.

## Affected

- **Area:** the factory's machine pool's messages, `status`'s Machine line, the factory README.
- **Files & components:** `plugins/factory/scripts/factory.py` (the fallback branch's message),
  `scripts/sdlc.py` (the Machine line), `scripts/board.py` if it words the split, the README, and
  `tests/test_gate_queue.py` (which asserts the current words).
- **Downstream:** a person watching a wait, `/sdlc:status`, the board.
- **Contracts:** core reads the machine's files through pinned copies (`factory_records.py`); no
  record's format changes, only printed words.

## Constraints

- No admission rule changes: what waits, and for how many slots, is exactly as today.
- No record or JSON field is renamed; only human-facing text.

## Open questions

None.

## Approach

In the fallback branch, print one line naming the step and its new slot count (reuse
`_slots_text(kind, need)`, already computed there) where the first wait line goes. Change the
Machine line's words in `sdlc.py` to name slots, and the board's text if it has the same split;
update the test that asserts the old words. Edit the README sentence as 2026-12-14-22 gives it.
