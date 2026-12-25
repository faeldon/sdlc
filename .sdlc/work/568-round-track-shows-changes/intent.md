---
id: 568
slug: round-track-shows-changes
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T09:25Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-13
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-25-13]
---

# 568 — The board's round track shows a round that sent work back as all green

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`pastRow()` in `scripts/board.html` marks a past round's reviews cell done once every reviewer
replied, whatever they said (`done(n > 0)`), and its arbitrate cell done once the arbiter ran
(`done(Boolean(r.verified))`). So a round whose review said CHANGES and whose arbiter kept a change
reads all green, the same as a clean one. The verdicts only show in the cell's hover title
(`reviewsSaid()`) and as plain, uncoloured text in the drawer's `roundsTable()`.

This came up on 2026-12-25 with 565's round B1. Its gate and four reviewers passed, but security said
CHANGES 1 (the remote gate helper never checked that the mirror was private), and the arbiter kept
it. The person read the green track as a clean pass and asked why 565 went to B2 "when no issues
found on B1". The board already has the data: `state.json` carries
`rounds[].reviews[role].verdict` and `rounds[].verified.kept`, and the file list shows an amber
"CHANGES 1" beside `reviews/round-1/security.md`. Only the track hides it.

## Outcome

- In a past round's row (a build round `B<n>` or a landing round `L<n>`), the reviews cell takes the
  board's amber changes tone (`--changes` / `--changes-bg`) when any reviewer said CHANGES. The
  arbitrate cell takes the same tone when the arbiter kept anything. A round that passed clean stays
  green.
- The cells still say the state in words (`✓ reviews 4/4`, `✓ arbitrate`), so a screen reader still
  hears that the step ran. The tone and the existing hover title add the verdict, so colour is never
  the only signal.
- In the drawer's rounds table, each reviewer's `CHANGES <n>` cell, and the arbiter's cell when it
  kept anything, take the same tone.
- `tests/test_board.py` and `tests/test_board_browser.py` pin it: one round that sent work back and
  one clean round, each checked in the track and in the table.

## Adds or removes

Adds one tone to step cells that already exist. Nothing underneath needs to change: the verdicts are
already in `state.json`, and the tone and its colours already exist for the file list's notes and the
CHANGES chip. Today `done` means "the step ran". The fix keeps that meaning and adds the verdict as a
tone, so no step gets a new state that `STEP_WORDS` or a screen reader would have to learn.

## Affected

- **Area:** the board's page
- **Files & components:** `scripts/board.html` (`pastRow()`, `patchRow()`'s reviews cell, the
  current round's done reviews cell in `roundRows()`, `roundsTable()`, and one CSS rule each for the
  track and the table); `tests/test_board.py`, `tests/test_board_browser.py`
- **Downstream:** the person reading the board. Nothing reads the page's DOM but its tests.
- **Contracts:** the board builds every node with `textContent`, never from a string of HTML (AGENTS.md,
  *The board*). The fix stays inside `h()`.

## Constraints

- The step words don't change. A cell's state is still said in text, and the tone is added as a class
  beside `done`, never in its place.
- A clean round looks exactly as it does today.
- Only the existing `--changes` / `--changes-bg` colours, in light and dark.

## Open questions

- ~~Should a patch round's reviews cell and the current round's finished reviews cell take the tone
  too?~~ Resolved: yes. They have the same done-means-ran rule and the same data, and leaving them
  green would bring the bug back one row down.

## Approach

In `scripts/board.html`, a helper reads a round's reviews and returns whether any reviewer said
CHANGES. `stepCell()` takes an optional extra class. `pastRow()` passes `changes` to the reviews cell
when the helper says so, and to the arbitrate cell when `r.verified.kept > 0`. `patchRow()`'s reviews
cell and the current round's done reviews cell in `roundRows()` use the same helper. A CSS rule,
`.step.done.changes`, gives the cell the changes background and colour. In `roundsTable()`, a
`CHANGES` cell and an arbiter cell that kept anything get `class: "changes"`, and a
`.rounds-table td.changes` rule colours them.

Tests: in `tests/test_board.py`, a fixture round with one reviewer at CHANGES and the arbiter keeping
1, next to a clean round, checking each cell's classes in the rendered track and the table. In
`tests/test_board_browser.py`, the computed background of the reviews cell differs between the two
rounds.
