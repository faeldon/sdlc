---
id: 260
slug: card-stop-one-line
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T09:19Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-32
depends_on:
serves: [O6]
origin: host
---

# 260 — A board card says in one line what a stop needs, and keeps the raw problems folded

## Problem

A factory card that is mending, or stopped, prints every problem from `runs/stopped.md` in full,
in red, under the card. `scripts/board.html` draws each one as a `flag` line,
`mending: <problem>` or `stopped: <problem>` (around line 495), from the card's `stopped.problems`
that `scripts/board.py` reads through `factory_records.read_stop()`. A landing's stop does the
same (`landing stopped: …`, around line 471).

On 2026-12-04 an evidence stop on a builder that had chained four commands with `;` filled a
narrow column with three paragraphs, each repeating the whole chained command, about a run the
person had nothing to do for: the supervisor was already mending it. The same happened on every
mend that day (253, 254, 255, 256, 258). A person learns to skip the red, and then misses the one
card that does need them.

## Outcome

- A card that is mending shows one line for the state, not in red: `mending the builder:
  <what it's re-running>`, from what the card already reads. Nothing is asked of the person.
- A card that is stopped shows one line, the way-on sentence `read_stop()` already gives
  (`needs you: rerun /sdlc-factory:build NNN`), and that line alone is red.
- The problems themselves are folded, `3 problems ▸`, opening to their text as it is now; a long
  command inside a problem is shortened to its first words, whole on hover.
- Red is kept for what sits under Needs you, as `status`'s `■ Needs you` does: mending, a gate
  running and a park are not red.
- The board's screenshot fixture holds a mending card and a stopped card with long problems, and
  tests pin the one-line state, the fold and which lines are red.
- **Moves O6:** the person sees at a glance which factory card needs them.

## Approach

- In `scripts/board.html`, replace the per-problem `flag` lines for `c.stopped` (and a landing's
  stop) with one state line, plus a `<details>` holding the problems, each built with
  `textContent` as the page already does. Mending gets a neutral class, stopped the existing red.
- Shorten a long code span inside a problem to its first words with its full text as `title`.
- `scripts/board.py` already gives `stopped` with its `problems` and `way`; add only what the
  state line needs (a mending role, the way-on sentence) if it isn't there yet.
- Add a mending and a stopped card to `tests/fixtures/board/changes`, so the ui and ux reviewers'
  screenshots show both.

## Constraints

- The board stays read-only and builds every node with `textContent`, never from a string of HTML
  (AGENTS.md, *The board*).
- `status` and the board place a change in a column by the same rule (`column()`); this changes
  only how a card looks, never which column it's in.
- No problem's text is lost: the fold opens to it word for word.

## Open questions

- Should a stopped card's state line also link `runs/stopped.md`, or is the fold enough?
- Is a parked card (waiting on a host's resource) neutral like mending, or does it need you once
  its deadline nears?
