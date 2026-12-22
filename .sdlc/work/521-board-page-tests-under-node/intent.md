---
id: 521
slug: board-page-tests-under-node
tier: 1
impact: none
stage: shipped
created: 2026-12-22
opened: 2026-12-21T23:01Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-3
depends_on:
serves: none
origin: self
---

# 521 — The board's page-text tests that still read the page's source run its code under node instead

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

514 rewrote most of `tests/test_board.py`'s page-text tests, which checked `scripts/board.html` by
reading its source text, to run the page's code under node over a stand-in DOM (`_run_cards()`,
`_drawer()`). Its notes left 11 tests marked `kept: outside the harness`, and 4 rewritten ones
with a part still outside it, because the code they check sits outside the page's `// ---- cards`
section that `_run_cards()` loads:

- `render()` (the columns' order, an empty column, focus put back after a rebuild, the header
  subtitle, running deploys split into Landing, seed cards into Designing, the autopilot band's
  toggle, the render key);
- `poll()` and `say()` (the status line's `aria-live`, a board that won't reload);
- `columnOrder()`, `trapTab()` (the drawer's focus trap, a hidden node skipped);
- `paint()` and `show()` (only a markdown file is rendered), and the drawer's openers
  (`openDeploy()`, `paintDeploy()`, `closeDrawer()`, `openSeeds()`).

Those tests still assert on the source text, so a change that keeps the text but breaks what it
does passes them, and one that rewrites the code without changing what it does fails them. The
notes say running them needs a fuller stand-in DOM (`$`, `document`, `window`, `fetch`,
`localStorage`), or `_drawer()` for `paint()` and `show()`.

## Outcome

- Each of the 11 `kept: outside the harness` tests, and the outside part of the 4 rewritten ones,
  runs the page's own functions under node and asserts on what they build or do, not on the
  source text; or, where running it would need a real browser (layout, real focus), stays a text
  check and says why in its docstring.
- One stand-in DOM, extended from the one `_run_cards()` and `_drawer()` share, is the only fake:
  no second copy of it, and no test loads a section of the page by a regex of its own beyond the
  helper's.
- Each rewritten test is first seen to fail with the code it checks broken (a mutation, as 514
  recorded them), and the notes list each one with its mutation.
- The tests stay skipped where node isn't installed (`needs_node`), as today, and CI's Windows job
  is unchanged.
- `./check.sh` passes.

## Adds or removes

Adds to the test harness only: a fuller stand-in DOM and a loader for the page's script outside
the cards section. It removes the source-text assertions those tests make. No product code
changes, unless a function has to be lifted out of a closure to be callable, which is said in the
build report.

## Affected

- **Area:** the board's page tests.
- **Files & components:** `tests/test_board.py` (the 15 tests, `_FAKE_DOM`, `_CARDS_DOM`,
  `_run_cards()`, `_drawer()`), possibly `scripts/board.html` if a function must be reachable.
- **Downstream:** nobody outside the suite; the gate's time grows by the node runs.
- **Contracts:** AGENTS.md's *The board* (every node built with `textContent`, never HTML): the
  page-wide sink scans stay contract checks.

## Constraints

- `scripts/board.html`'s behaviour doesn't change.
- The suite's time grows by no more than a few seconds: batch node runs where a test runs many cases.
- Tests marked `kept: contract` in 514's table (CSS and static markup) stay as they are.

## Open questions

- Which of the 15 can't be run without a real browser (layout, focus order), and stay text checks?

## Approach

Extend `_FAKE_DOM` with what `render()`, `poll()`, `say()`, `trapTab()` and the drawer's openers
touch (`$`, `document.activeElement`, `classList.toggle`, `addEventListener`, a `fetch` stub and
`localStorage`), and add one loader beside `_run_cards()` that runs a named list of the page's
top-level functions over it. Rewrite each of the 15 tests to call the function and assert on the
nodes or calls it makes, with the test's mutation shown red before green. Keep a text check only
where the behaviour is layout or real focus, saying so. 514's notes table (in its commit,
`.sdlc/work/514-tests-502-left/notes.md`) lists every test and what it reads.
