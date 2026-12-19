---
id: 457
slug: one-action-row-and-drawer-head
tier: 2
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T02:02Z
updated: 2026-12-19
shipped: 2026-12-19
idea: [2026-12-19-7, 2026-12-19-12]
depends_on: [455, 456]
serves: [O6]
origin: self
---

# 457 — One action row on a card that waits on the person, and a drawer head that follows the card

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**A card says what it wants from the person in up to four places (2026-12-19-7).** A card in
`scripts/board.html` has a red `needs you:` line, a `flag` line ("the approver escalated it to
you"), a `next:` line at the foot holding `next_action()`'s full command, and a "▸ N problems" fold
under the card; a badge at the top adds "escalated: answered". The `next:` line is hard to read and
rarely read, and the person asks Claude Code for the command anyway. Nothing on the card says
whether a change reached Ready on the happy path (READY, nothing escalated, every answer built) or
by a detour (an escalation, open or answered, or answers not built).

**The change drawer's head still reads the way the card did before the review (2026-12-19-12).**
`drawerMeta()` and `openDrawer()` put the number, a coloured `factory` badge, the approver's word
("was ESCALATE"), "T1", "stage: shipped", "1 round", the run's clock and "$2.04 API-equivalent · 9
min" on one line, then the title and a bare "issue" link, then a red "needs you:" line and "next:"
with the raw command for every change.

The design canvas "Board redesign from the review" shows both as the person approved them on
2026-12-19: one action row with a state icon, left-aligned words and an approval-path badge (a
straight arrow on the happy path, a detour arrow off it), and a drawer head that reuses the card's
action row, size line and foot. Both build on what 455 and 456 add: 455's SVG builder, size line,
foot and rounds table, and 456's reading of answers not built, without which the "Answers not
built · build it first" state has nothing to read.

## Outcome

- A card that waits on the person (Needs you, Stalled, Ready, a stopped landing) shows one action
  row under its title, and no card shows it while the factory or a session works on it. The row is
  a state icon, then one left-aligned block of words that wraps, then an approval-path badge at the
  right end; it is coloured as the card's stripe (red, orange, blue). Its states are flag
  "Escalated · answer D2", flag-check "Escalated, answered · land it", wrench "Answers not built ·
  build it first", stop "Landing stopped at the build · fix it, then land again", check "Approved ·
  land it"; any other need keeps the row with `needs_of()`'s words and no icon.
- The badge is a straight arrow for READY with nothing escalated and no answer unbuilt (defaults
  carried to the landing's yes still count as the happy path), a detour arrow for an escalation,
  open or answered, or answers not built, and none on a stopped landing. The row's hover is one
  plain sentence on why.
- The `needs you:`, `flag`, `next:` lines, the problems fold and the "escalated: answered" badge
  leave the card. `board.py` computes the row once per card, as a `yours` field beside `next`, from
  `needs_of()`, `answered()`, `land_stop` and the run's reading; the card and the drawer read the
  same field.
- Clicking the row opens the drawer at a new Yours section, replacing `#d-needs`'s lines: the full
  description, the problems that folded under the card, and `next_action()`'s exact command with a
  copy icon after it; the Copy handler reaches it.
- The drawer's head is: the number with neutral lowercase pills (`factory` or `by hand`, and the
  card's column as its word); the title; the card's action row, only when the change waits on the
  person; the card's size line and foot. It drops the decision word, the tier, "stage: …" and the
  round count. Beside Raw, in its style, a button opens the issue in a new tab, reading "GitHub
  issue #N" with the GitHub mark when `issue` is set (the id as an int, never "#014"); it shows
  only when `issue` is set.
- `test_the_change_drawer_groups_its_files` and the other tests that pin the old words are updated,
  and REFERENCE.md's board paragraph matches.

## Adds or removes

It adds one field (`yours`), one row, one badge, one drawer section and one button. It removes
more: four places a card said what it needs, the escalated badge, the drawer head's decision word,
tier, stage and round count, and the `needs you:`/`next:` lines. Removing the old lines alone
wouldn't do: the person still needs the command, which moves to the Yours section, and the
happy-path or detour reading exists nowhere today.

## Affected

- **Area:** the board (page and server).
- **Files & components:** `scripts/board.html` (`card()`, `drawerMeta()`, `openDrawer()`, the Copy
  handler), `scripts/board.py` (`_entry()` or beside it, the `yours` field), `tests/test_board.py`,
  `tests/test_board_browser.py`, `docs/REFERENCE.md`, `docs/FEATURES.md`.
- **Downstream:** the person reading the board; `/state.json` gains a field; nothing writes.
- **Contracts:** the board writes nothing and serves `127.0.0.1` alone; every node is built with
  `textContent` and 455's SVG builder, never a string of HTML; `column()`, `needs_of()` and
  `answered()` decide the state and are read, not changed; `next_action()` stays the command.

## Constraints

- The row and the drawer head come from one computation, so the card and the drawer never
  disagree.
- No new reading of a run's records beyond what 455 and 456 add.
- The generic tracker button ("issue #N" with a link icon) is decided but waits for a tracker that
  gives the board a link; nothing renders it today.

## Open questions

- ~~Does the `yours` field live in `board.py` alone, or beside `needs_of()` in `sdlc.py` so `status`
  could print the same words?~~ Resolved: in `board.py` alone (spec R1, R7); `status --json` gains no board field.
- ~~How does the row read a change with two needs at once (a decision open and a gate reason)?~~ Resolved: the first state in R2's order wins, and ` · N more` counts the rest (spec R3).
