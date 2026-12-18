---
id: 453
slug: close-values-escape-hidden-characters-and-the-copy-test-tells-failure
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-18T22:51Z
updated: 2026-12-19
shipped: 2026-12-19
idea:
depends_on:
serves: [O6]
origin: self
---

# 453 — Close values escape hidden characters, and the board's Copy test tells failure from success

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two small gaps two reviews left open.

`_close_value()` in `plugins/factory/scripts/landing.py:956` renders a close key's value for the
landing's WAIT with `json.dumps(..., ensure_ascii=False)`, which escapes control characters but
lets Unicode format and separator characters through: category Cf (a right-to-left override, a
zero-width joiner), Zl and Zp (line and paragraph separators). A `.sdlc/config.toml` value holding
one can make the deploy or cleanup command the question names read as something other than what
close will run, or break the question's line. 452's security review raised it (2026-12-19-1).

`tests/test_board_browser.py:541` clicks the board's Copy button and waits for either `Copied` or
`Copy failed`, so it passes on whichever branch runs and proves neither. 450's R10, that a failed
copy says so, has no test that forces a rejected `writeText`. 450's test review raised it
(2026-12-18-24).

## Outcome

- `_close_value()` escapes every character of categories Cf, Zl and Zp in the value it renders
  (as `\uXXXX`), so the question shows them visibly; plain values, non-ASCII letters included,
  render as before. A test feeds a value holding a right-to-left override, a zero-width space and a
  line separator and checks the rendered text holds none of them raw.
- The board's browser tests check Copy both ways: one with the clipboard granted, which waits for
  `Copied`; one with `navigator.clipboard.writeText` made to reject, which waits for
  `Copy failed`. Neither accepts the other's text.

## Adds or removes

Adds an escape for three Unicode categories in one function, and splits one assertion into two
forced cases. Nothing underneath does it instead: `json.dumps` has no option for these categories,
and the test can't tell the branches apart without forcing one.

## Affected

- **Area:** the factory's landing question; the board's browser tests
- **Files & components:** `plugins/factory/scripts/landing.py` (`_close_value()`), its test in
  `tests/test_land.py` (or wherever 452's close-key tests sit), `tests/test_board_browser.py`
- **Downstream:** a person reading a landing question that names a close key's value; nothing
  reads the test but the gate
- **Contracts:** the landing's WAIT text is the script's (its wording is unchanged; only a hidden
  character becomes visible)

## Constraints

- A value with no Cf, Zl or Zp character renders byte for byte as it does today.
- The board's code is unchanged: only its test changes.

## Open questions

## Approach

In `_close_value()`, after `json.dumps`, replace each character whose `unicodedata.category()` is
`Cf`, `Zl` or `Zp` with its `\uXXXX` escape (`\U%08x` past the BMP), and add a test beside 452's
close-key tests. In `tests/test_board_browser.py`, keep the granted-clipboard case waiting for
`Copied` alone, and add one that overrides `navigator.clipboard.writeText` with a rejecting
function (`page.add_init_script` or `page.evaluate` before the click) and waits for
`Copy failed` alone, so R10's failure branch is proved.

Nits taken in: 2026-12-19-1, 2026-12-18-24.
