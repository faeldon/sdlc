---
id: 287
slug: board-shows-the-register
tier: 2
impact: minor
stage: shipped
created: 2026-12-06
opened: 2026-12-06T12:22Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-12-05-9, 2026-12-05-10]
depends_on:
serves: [O6]
origin: self
---

# 287 — The board shows the register and the seeds being drafted

## Problem

The board (`scripts/board.py`, `scripts/board.html`) shows open changes only. Two things it
doesn't show:

- **The register.** `.sdlc/work/inbox.md` is seen only through `/sdlc:status`. A person watching
  the board can't see how many seeds are waiting, how they group by theme, or which one `status`
  would recommend next, so they leave the board for the terminal to choose the next change
  (2026-12-05-9).
- **A seed while build's seed path drafts it.** `/sdlc-factory:build <register id>` drafts a
  seed's intent and, for a Tier 2, runs the spec-writer in `.sdlc/reports/seeds/<id>/` before any
  change exists, so the board shows nothing while a paid agent runs. On 2026-12-05 seed
  2026-12-05-7's spec draft ran with no card, and the change (285) appeared only after the yes,
  already at Building (2026-12-05-10).

## Outcome

- The board's header shows a count of open seeds. Clicking it opens a view that lists every seed
  grouped by theme, as `status --all` groups them, each with its kind, severity or cost, priority,
  age, `Issue:` and `After:` lines, and the command that starts it (the one `status` names). The
  one seed `status` recommends next is marked. The view is built from the functions `status` uses
  (`next_up()` and its grouping), never a second ranking, and is read-only like the rest of the
  board.
- A seed whose folder exists under `.sdlc/reports/seeds/` shows on the board as a card of its own
  (in Designing, or a band of its own), labelled with the seed id or ids and title, saying whether
  its spec-writer is running or its draft waits for the person's yes. The card is gone once
  `open-seed` opens the change or `seed --discard` removes the folder.
- Core reads the seed folders through a copy of the factory's parsing in
  `scripts/factory_records.py`, pinned by a test, as it reads a run's other files; the board never
  runs `factory.py`.
- Tests: the header count matches `status`'s open seeds; the view's groups and its marked seed
  match `next_up()`'s; a seed folder with a spec-writer running and one with a draft waiting each
  show a card, and none shows once the folder is gone; `/state.json` carries both.
- **Moves O6:** a person can see what the factory is drafting, and what waits to be started, from
  the board alone.

## Affected

- **Area:** the board, and core's reading of the factory's seed folders.
- **Files & components:** `scripts/board.py`, `scripts/board.html`, `scripts/factory_records.py`
  (a reader for `.sdlc/reports/seeds/<id>/`), `scripts/sdlc.py` where `next_up()`'s grouping is
  shared, `tests/fixtures/board/`, the board's tests, `tests/test_modules.py` (the pin), README and
  `docs/REFERENCE.md` (The board).
- **Downstream:** the person watching the board; `/state.json`'s readers gain fields, none change
  meaning.
- **Contracts:** the board writes nothing and serves `127.0.0.1` alone; core never runs
  `factory.py` and reads its files through `factory_records.py`'s pinned copies; the page builds
  every node with `textContent`.

## Constraints

- One ranking: the board shows `status`'s, never its own.
- Read-only: no write, and no file outside the seed folder and the register read.
- A seed folder's text is untrusted (the person's draft, an agent's output): shown as text, never
  HTML.

## Open questions

- ~~A seed card in the Designing column, or a band of its own above the columns?~~ Resolved: in
  Designing (spec R9).
- ~~Does the seeds view replace the columns while open, or slide over them?~~ Resolved: it opens
  in the existing drawer, over the columns (spec R9).
