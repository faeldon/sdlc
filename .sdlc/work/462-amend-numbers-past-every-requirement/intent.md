---
id: 462
slug: amend-numbers-past-every-requirement
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T08:44Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-19
depends_on:
serves: [O3]
origin: host
closes: [461]
fixes: [2026-12-19-19]
---

# 462 — An added requirement is numbered past every requirement the spec holds

## Problem

`factory.py amend` gives an added requirement a number the spec already uses (bug 2026-12-19-19,
issue #461, found using the plugin in another repo). `amend_spec()` in
`plugins/factory/scripts/factory.py` numbers the new item `1 + max` over `requirement_items()`,
which reads only lines in `REQ_ITEM_RE`'s `R<n>.` shape. A requirement written another way, as a
spec-writer writes the ones a `Nits taken in:` line adds (`- **R21** (nit …): …`, `R21: …`,
`- R21 (nit …). …`), is not counted, so a spec running R1..R20 and then nit requirements R21..R24
gets `R21. … (added by D7)` beside the R21 already there. Called on a spec whose last requirement
is `- **R3** (nit …): …`, `amend_spec()` returns R3. The duplicate then stops the run later:
`move_spec()` refuses either R21, since it needs exactly one item with that id, and a reviewer
reading "R21" can't tell which is meant.

## Outcome

- `amend_spec()` numbers the new requirement one past the highest `R<n>` id anywhere in
  `## Requirements`, whatever shape its item is written in (`R<n>.`, `**R<n>**`, `R<n>:`,
  `- R<n> (…)`), so an amended spec never holds two requirements with one number.
- The added line keeps today's form, `R<k>. <words> (added by D<n>)`, placed after the last item's
  block as now, and a spec whose requirements are all in the `R<n>.` shape is amended exactly as
  before.
- Tests: a spec whose nit requirements are written `**R<n>**`, `R<n>:` and `- R<n> (…).` after
  `R<n>.` items gets the next number past all of them; a spec of `R<n>.` items alone is unchanged
  in output.

## Adds or removes

Adds nothing new: it widens the one count `amend_spec()` makes. Nothing underneath can be removed
instead, since `requirement_items()` keeps its shape for `move_spec()` and `run_state.py`, which
read only the items an agent or `move` writes.

## Approach

In `amend_spec()`, take `k` from every `R(\d+)` id at the start of an item line in the
`## Requirements` section (a list marker and bold allowed before it, any of `.`, `:`, `)` or a
space after it), not only from `requirement_items()`; keep `requirement_items()` for where the new
line goes and its prefix. Leave `REQ_ITEM_RE` and `requirement_items()` as they are, so `move`,
`run_state.py`'s readers and the reviewers' requirement checks don't change. Add the tests beside
the existing amend tests in `tests/test_factory_loop.py`. A rerun of `amend` still finds the line
it added and adds nothing.
