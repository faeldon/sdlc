---
id: 525
slug: deploy-drawer-opens
tier: 1
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-22T06:03Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-10
depends_on:
serves: [O2]
origin: self
fixes: [2026-12-22-10]
---

# 525 — Clicking a deploy card on the board opens its drawer again

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Clicking a deploy card on the board opens nothing. `paintDeploy()` in `scripts/board.html`
(line 1940) writes the deploy's `said` line to `$("d-needs")`, but the drawer's markup no longer
has that id: it is `d-yours` (line 523, which `paintChange()` already writes at line 1888). So
`$("d-needs")` is null, the `replaceChildren` call throws, and the drawer never opens; the same
throw comes again from each repaint while the drawer is meant to be open (`render()` calls
`paintDeploy()` at line 1637), so the board stops short of the rest of that repaint and misses
what changed. A deploy that stopped or is waiting on the person is exactly the card they would
click.

The review of 521-board-page-tests-under-node found it, and the test that would have caught it,
`test_the_deploy_drawer_is_built_by_h` in `tests/test_board.py`, landed marked
`xfail(raises=RuntimeError, strict=True)`. Nit 2026-12-22-11 adds that `raises=RuntimeError`
accepts any node failure, so the mark could hide a second bug behind this one.

## Outcome

- A click on a deploy card opens its drawer with the deploy's `said` line, and a later poll
  repaints it, as 463 R13 and 501 say: `test_the_deploy_drawer_is_built_by_h` passes with no
  `xfail` mark.
- No `$("…")` lookup in `scripts/board.html` names an id its markup lacks.
- `./check.sh` passes.
- **Moves O2:** a stopped or waiting deploy, the one thing a landed change still owes, can be read
  from the board without the page breaking.

## Adds or removes

Removes: the `xfail` mark, and with it the nit's concern, since a test with no mark hides
nothing. Changes one id in `paintDeploy()`. Adds nothing, unless the builder finds a cheap test
that every `$("…")` id the page's script names exists in its markup, which would catch the next
rename.

## Affected

- **Area:** the board's page.
- **Files & components:** `scripts/board.html` (`paintDeploy()`), `tests/test_board.py`.
- **Downstream:** the person reading the board; nothing reads the page's output.
- **Contracts:** the board builds every node with `textContent`, never from a string of HTML
  (AGENTS.md, *The board*): the `said` line stays text.

## Constraints

- The drawer's other parts (`d-files` and `d-raw` hidden for a deploy, the title, focus on
  `d-close`) stay as 463 R13 says.
- No change to `scripts/board.py` or what `/state.json` holds.

## Open questions

- Should `paintDeploy()` write its `said` line where `paintChange()` writes the person's part
  (`d-yours`), or into the drawer's head, which the test reads? The test asserts `said` is in the
  `.d-head` text, so the builder checks which one the test and 501 mean.

## Approach

Point `paintDeploy()`'s write at the element the markup has (`d-yours`, or the head, as the
test's `.d-head` assertion and 501 settle), and remove the `xfail` mark from
`test_the_deploy_drawer_is_built_by_h`, so the test fails on any throw again. If it is cheap, add a
test that every id the page's script looks up with `$("…")` exists in the markup.

Nits taken in: 2026-12-22-11.
