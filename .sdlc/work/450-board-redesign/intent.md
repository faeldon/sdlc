---
id: 450
slug: board-redesign
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T12:19Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-18
depends_on:
serves: [O6]
origin: self
---

# 450 — Board redesign: header, machine strip, attention band and collapsible cards

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board (`scripts/board.html`, served by `scripts/board.py`) puts the two states that ask
something of the person, Needs you and Stalled, last of seven columns in a six-wide grid
(`repeat(6, …)`), so on a desktop Needs you wraps onto a second row below the work in flight; it
comes first only at phone width (`columnOrder()`). The header is a title, three status spans and a
grey `N open seeds` pill at its far end, with no count per state. The machine's state is one run-on
line in the gate queue's strip (`machineLine()`), shown only while a step holds slots or waits.
Every card is fully expanded, so with a dozen open changes the page is long. The register opens in
the same right-hand drawer as a change, as one flat list with no way to see only what is ready to
build. A change's drawer lists its files as bare paths, so finding the round that failed, or the
decision, means opening them one by one. Dark mode follows the system alone.

A redesign was agreed on 2026-12-18 after review in a design canvas (the seed's text, 2026-12-18-18,
says every part of it). Its mock is kept, ignored, under `.sdlc/reports/design/board-redesign/`
(`Main.dc.html` the board, `Card.dc.html` the card, `MainSeeds`, `MainChange`, `MainCollapsed` and
`MainDark` each the board with one panel or switch on), and is copied into the change's worktree
for the builder; nothing committed links to it. Beside it, `map.md` maps the current page, its
server's state, the tests that pin it and the data the design needs against the mock, each claim
checked against the code.

Most of what the design shows is already in `/state.json` and the page ignores it: the base branch
(`trunk`), each card's `waits_on`, `held` and `held_approves`, and each idea's and bug's
`group` (`ready` or `decide`, `next_up()`'s `READY_RULES`) in `register.groups`. Three things are
not: a factory run's start and end, for the card's clock; a status note for each file in a change's
folder; and the CPU load, which seed 2026-12-18-19 (change 449) adds to the machine reading.

The page also renders a factory card's `findings` as if it were the by-hand count dict
(`Object.entries` over a list of `{id, by, text}`), so a factory card with an open finding prints
`[object Object]`.

## Outcome

- **Header:** a filled Seeds button with its count first, opening the register; the repo name small
  above `N open · base <branch>` and the live dot; on the right, a chip per state (Needs you,
  Stalled, Planned, Designing, Building, Ready, Landing) with its count, each taking the reader to
  its place; a collapse-all/expand-all switch; and an icon-only light/dark switch, the system's
  choice by default and the person's remembered in `localStorage`.
- **Machine strip** under the header, compact, in one row: slots in use as a meter by kind, memory,
  and the CPU load when the reading has it (never a stand-in figure when it hasn't); the gate queue
  as one-line rows (place, change, kind, cause, waited, detail on hover); and "Waiting on others",
  one row per held or `depends_on` wait from the cards' `waits_on` and `held`.
- **Attention band** of Needs you and Stalled side by side, above a labelled divider
  (`Workflow · N in flow`), then five columns: Planned, Designing, Building, Ready, Landing.
- **Cards** as the design draws them: id, mode and badges with a per-card collapse chevron; title;
  the round label (`B1 of 3`, `landing L1`) before the step track; the progress bar against the
  typical time with its timing line; `plan: N of M files touched`; review rounds as verdict chips;
  the amber machine-wait box; the needs or stalled box; a footer with the next command, the run's
  total time (counting up while it runs) and its cost. Collapsed, a card is one line: its needs,
  live step or first badge as a pill, with time and cost. A card's own toggle overrides the global
  one until the global one changes. Cards render expanded on a fresh page.
- **Seeds drawer** from the left: filter pills All / Ready to build / Needs a decision (status's
  two groups, its nits counted as ready, as status counts them), Next up boxed with its command
  and a copy button, then each theme's rows (id, kind pill, title, facts, command) with its
  "as one change" command, then the waiting seeds.
- **Change drawer** from the right: a header with id, mode, decision, tier, stage, rounds, time and
  cost, the title, and the needs line with its command; the files grouped (the change's documents,
  build rounds and their gates, the newest review round, earlier rounds folded, runs), each with a
  status dot and note (PASS, CHANGES, FAIL, ESCALATE, open or undone counts); the selected file
  rendered as today.
- `board.py` adds only what the page can't derive: each factory change's run start and end, and
  each file's status note, both from `scripts/factory_records.py`'s existing parsers.
- A factory card's open findings render as findings, never as `[object Object]`.
- The board's tests and fixture are updated to the new layout, and the fixture gains what the
  design needs to be seen in the UI reviewers' screenshots (a stalled change, a wait, a plan).
- The docs that describe the board's layout say what it now shows.
- **Moves O6:** a person away from the terminal sees what needs them first, on one screen, and why
  each factory step is waiting, without reading every card.

## Adds or removes

Adds a layout, two switches kept in the browser, and two fields per card in `/state.json` (a run's
start and end, and each file's note). Removes the seven-column grid and the run-on machine line.
Nothing underneath can be removed instead: the columns, needs and stalls are already decided by
`column()`, `needs_of()` and `stalled_of()`, and the redesign only moves where the page shows them.

## Affected

- **Area:** the board: its page, its server's state, its fixture and tests, and the docs describing
  it.
- **Files & components:** `scripts/board.html` (most of it); `scripts/board.py` (`state()`, the
  card entry, `register()` for nit rows' group); `scripts/factory_records.py` if a reader is
  needed for a run's end or a file's note (pinned by `tests/test_modules.py`);
  `tests/test_board.py`, `tests/test_board_browser.py`, `tests/test_feature_map.py`,
  `tests/test_stalled.py`, `tests/test_gate_queue.py`; `tests/fixtures/board/`;
  `docs/REFERENCE.md` (the board's columns, header, cards and drawer), `docs/FEATURES.md`,
  `plugins/factory/MACHINE.md`, `plugins/factory/README.md`, `skills/dashboard/SKILL.md`.
- **Downstream:** the person reading the board; the factory's `ui` and `ux` reviewers, whose
  screenshots of this page come from the base branch's `[ui] shoot`, which waits for a `.col`
  element.
- **Contracts:** the board writes nothing, binds `127.0.0.1` alone and serves only its four GET
  routes; every node is built with `textContent`, never from a string of HTML; `column()`,
  `needs_of()`, `seen_stage()` and `stalled_of()` and `status` are unchanged; core never imports
  `factory.py` or `holding.py`, and core's copies of a run's records live in
  `factory_records.py`, pinned; the register is one `next_up()` call, never ranked again.

## Constraints

- The page stays one self-contained file: no external font, stylesheet or script (the board's CSP
  blocks them, and `tests/test_board.py` refuses them). The mock's web fonts become system fonts,
  and its inline SVG icons need a namespaced builder beside `h()`, or text glyphs.
- At least one rendered element keeps the class `col`: the UI reviewers' screenshot command,
  read from the base branch, waits for `.col`, and a change can't change it for its own review.
- Round labels stay `B<n>` and `L<n>` (`R<n>` names a requirement); the mock's `R1` chips were
  placeholders.
- The autopilot band and the instructions band, absent from the mock, keep a place on the page.
- Stalled stays a column key the server sends (`stalled`); it only moves on the page, into the
  attention band.
- No colour alone carries meaning: step states keep their words, and the bar stays `aria-hidden`
  with its meaning in text. `#status` stays the page's one live region.
- "Waiting on others" shows only what core can read (`depends_on` and holds). The factory's overlap
  measure needs every open change's diff and lives in `holding.py`, which core may not import, so
  the mock's `overlap · not held` row is out of scope here.
- Change 448 (deploys after each landing) and change 449 (the CPU load) also edit `board.html`;
  whichever lands later carries the other's lines over. The CPU figure is shown only when the
  machine reading has it.

## Open questions

- ~~Where do the autopilot band and the instructions band go: above the Machine strip, or inside
  it?~~ Resolved: under the header in today's order, autopilot, the Machine strip, instructions,
  then the board (spec R13).
- ~~What does a factory run's end mean for the clock, and does a change built by hand show one?~~
  Resolved: the approver's last costs row before the landing began, close's `ready` mark; a
  change built by hand shows no clock (spec R1, R8).
- ~~Which status note does each kind of file get, and where does each come from?~~ Resolved: spec
  R2, each from a parser `factory_records.py` already has, gate records only while vouched.
- ~~Should the collapse state and theme in `localStorage` be kept per repo or for every board on
  the port?~~ Resolved: the theme for every board on the port, collapse-all per repo by
  `repo_id`, per-card overrides in memory only (spec R8, R9).
- ~~The pinned strings that the design changes: which does the redesign keep, and which tests
  change with it?~~ Resolved: spec R12 keeps `COLUMNS` and its `who` strings, the column-head
  grid, the B/L labels and the one `JSON.stringify`; the Seeds text, `#totals`, `columnOrder()`
  and the strip's wording change with their tests.
