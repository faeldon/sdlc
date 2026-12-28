---
id: 668
slug: train-tests-keep-light-listing
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T12:16Z
updated: 2026-12-28
shipped: 2026-12-28
idea:
depends_on:
serves: [O6]
origin: self
---

# 668 — Train tests that rewrite config.toml keep the light listing

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 659 (tidy after trimmed reviews), `_repo()` in `tests/test_train.py` writes the light listing
(`LIGHT_LISTED`, a `[review] sensitive` path no change touches) by default, so the suite reviews at
the light depth, as most real runs do. Eleven sites then write `.sdlc/config.toml` again whole
(`_commit(root, {".sdlc/config.toml": config}, …)`, and two changes' own `config.toml` through
`_ready()`), which drops the listing: those tests quietly run at the full depth again, unlike the
rest of the suite and unlike the run they stand for. Nothing says which depth they meant.

## Outcome

- Every site in `tests/test_train.py` that writes `.sdlc/config.toml` whole keeps the light listing,
  unless the test needs the full depth, which then says so in its own words (`light=False`, or a
  comment naming why).
- One helper builds such a config, so a later test that rewrites it gets the listing without
  remembering to.
- The train suite passes unchanged in what it asserts.
- Nit 2026-12-28-35 is taken in and retired.

## Adds or removes

It adds one test helper and removes the eleven hand-built config strings' silent depth change.
Nothing in the scripts changes.

## Affected

- **Area:** the factory's train tests.
- **Files & components:** `tests/test_train.py` only.
- **Downstream:** none: no script, skill or doc reads a test.
- **Contracts:** none of the scripts'. The suite's own: tests that drive the train through `uv run`
  stay marked `needs_uv`, and no test leans on the full depth without saying so.

## Constraints

- Test-only: no edit outside `tests/test_train.py`.
- The listing goes first in the file, as `_repo()` writes it, so a test appending a `[commands]`
  key after it still lands under `[commands]`.
- A test whose assertion depends on the full depth's reviewers keeps the full depth, named.

## Open questions

- None.

## Approach

Add a helper beside `_repo()` (say `_config(body: str, light: bool = True) -> str`) that returns
`LIGHT_LISTED.lstrip("\n") + "\n" + body` when light, and `body` otherwise, and have `_repo()` use
it. At each of the eleven sites (`grep -n '".sdlc/config.toml":' tests/test_train.py`) build the
written text with it. For the two changes' own configs (`own`, around lines 5765 and 5860), keep
the listing too, so the base branch's config after that change closes still lists it for the
changes after. Where a test turns out to need the full depth, pass `light=False` there and say why
in a comment. Run the train suite (`uv run --group dev pytest tests/test_train.py -q -n auto`) and
then the gate.

Nits taken in: 2026-12-28-35
