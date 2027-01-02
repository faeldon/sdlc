---
id: 849
slug: card-shows-what-ran
tier: 2
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-02T03:22Z
updated: 2027-01-02
shipped: 2027-01-02
idea: 2027-01-02-11
depends_on:
serves: [O6]
origin: host
---

# 849 — A factory card draws only the steps that ran, a failed gate in orange, and says where its landing is

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory card on the board draws every step of every round, whether or not it happened, so its
rows don't say what did. Seen on a landing card with two build rounds, four patch rounds and three
landing rounds:

- **A failed gate looks like one that hasn't run.** `gate FAIL` is the same grey as a step still to
  come, though orange already means "this step ran and sent work back" on the same card.
- **Most of a landing row is steps that never run.** Each ends in a grey `reviews 0/0` and
  `arbitrate`. Of this repo's 20 newest landing rounds 9 were reviewed, and of its last 129 one
  reached the arbiter. The last build round keeps a grey `arbitrate` and `rework` the same way.
- **Some green ticks are false.** While a change waits for approval, its newest round shows
  `✓ arbitrate` and `✓ rework` by position alone. In 144 of the last 148 closed factory changes that
  round had no arbiter record. A patch round nobody reviewed shows `✓ no review`.
- **The landing's own step is marked nowhere** while it ships, stacks, waits, reruns its acceptance
  checks or closes: a landing row has cells for three of its seven steps.
- **Red stays on after it stops mattering.** A patch round that stopped is drawn red though later
  rounds finished, against the board's rule that red is kept for what needs the person.
- **Orange says nothing in words.** A round that sent work back reads the same as a clean one to
  anyone who can't tell the two colours apart.
- **The lines underneath mislead.** `run` stops at approval while the cost beside it goes on, a
  waiting change says `running`, and one line names an internal command.
- **The drawer's rounds table leaves the patch rounds out.**

## Outcome

- On a finished round, a card shows only the steps that ran. On a landing row, finished or live, no
  grey `reviews` or `arbitrate` appears.
- A tick appears only on a step its records show ran, the round under way included.
- A gate that failed reads `✗ gate` in orange on build, patch and landing rows, the counterpart of
  `✓ gate`, its hover saying in words that it failed. The drawer's table keeps the word `FAIL`, in
  orange. A failed gate a later patch round answered says so.
- While a change lands, its current row marks the step under way, whichever it is, and a stop there
  is marked too.
- A stopped patch round is red only while it is the newest one and the card needs the person.
- Every orange cell says in words what sent work back.
- The foot of a landing card says how long the landing has taken, beside the run's own time.
- A waiting card says what it waits on once, never says `running`, and no line names a command the
  person doesn't run.
- The drawer's rounds table has a row for each patch round, and says why a stopped one stopped.
- The card stays readable at the narrowest column and at phone width.
- Tests show each, and `./check.sh` passes.
- **Moves O6:** a person scanning the board reads what ran, what failed and what is live from the
  card alone, and looks up red only when it needs them.

## Adds or removes

Mostly removes: the cells for steps that never ran, the repeated `n/n`, and two lines under the
rows. It adds one cell state, `✗`, for a failed gate, the landing's time in the foot, and patch rows in
the drawer's table. Folding finished rounds into one line would remove more, but only 9 of the last
150 closed changes had more than three rows, so it isn't worth its cost.

## Affected

- **Area:** the board's factory card and its drawer
- **Files & components:** `scripts/board.html` (`pastRow()`, `patchRow()`, `roundRows()`,
  `progressNotes()`, `footEnd()`, `roundsTable()`, `stepCell()` and the `.step` styles),
  `scripts/board.py` and `scripts/run_records.py` where the page needs a fact it isn't given,
  `tests/fixtures/board/`, `docs/REFERENCE.md`, and their tests
- **Downstream:** anyone with a board open, in this repo or a host's
- **Contracts:** the board writes nothing and serves this machine alone; its columns and its "needs
  you" stay `/sdlc:status`'s own

## Constraints

- Red stays for what needs the person. A state is said in words, never by colour alone.
- Nothing is ticked or called passed from a record the ledger doesn't vouch for.
- A build round with no vouched gate still says so.
- No column moves, and nothing about what needs the person changes.
- Steps still to come stay on a build or patch round that is running: there they show how far it is.
- Every node is built with `textContent`, as today.
- Never say which change caused a red landing gate: the gate tests the whole stack. Patch and
  landing rows keep their order.

## Open questions

- ~~Where the words for an orange cell make a row wrap at card width, which words are short enough?~~
  Resolved: the longer words stay, `reviews <n> · <k> asked for changes` and `arbiter kept <k>`; a
  cell may take its own line, and none spills past its card (R9, R13).
- ~~Does a live landing row mark its step in a cell as well as on the `→ now:` line, or would a row
  with no finished step yet be better left out?~~ Resolved: in a cell too; with no landing row yet, a
  row holds the live cell alone (R7).
- ~~What does the foot say for a landing that was put back and begun again: the time since its first
  step, or since this landing began?~~ Resolved: since its first step, as close times it (R10).
- ~~Does the page already have what it needs to say a patch round answered a red gate, or does
  `patch_round_rows()` return one more fact?~~ Resolved: it returns one more, `answers`, and a landing
  round gets `answered` (R6).
