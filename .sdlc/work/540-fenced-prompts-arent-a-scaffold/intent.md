---
id: 540
slug: fenced-prompts-arent-a-scaffold
tier: 1
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T10:19Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-23-8
depends_on: []
serves: [O3]
origin: self
fixes: [2026-12-23-8]
---

# 540 — A written spec whose fenced example holds `<…>` lines reads as written

## Problem

`is_unfilled()` in `scripts/sdlc.py` counts every line matching `PROMPT_RE` (`^<[^>]`) and calls
the file a scaffold at `UNFILLED_THRESHOLD` (2) or more, including lines inside fenced code
blocks. A written spec whose example shows a layout with placeholder lines, such as `<what the
review says overall>` inside a ``` fence, is read as the template. `artifact_gaps()` then reports
"spec.md is still the template", `sdlc.py ship` refuses to stamp it, `status` marks it `spec~` all
along, and the board's readers of `is_unfilled()` show it unwritten. `open_items()`, beside it,
already skips fenced blocks for the same reason: a marker inside a fence is an example, not the
thing itself.

The factory carries a copy of the rule, `PROMPT_RE` and `UNFILLED_THRESHOLD` with `_scaffold()`
in `plugins/factory/scripts/factory.py`, pinned to `sdlc.py`'s by
`tests/test_factory_agent.py`, which `write-spec` uses to refuse writing over a person's text. It
misreads the same spec the same way.

Met on 2026-12-23 by 537, whose landing stopped at its commit step until the three fenced lines
were indented by hand.

## Outcome

- `is_unfilled()` counts only `<…>` prompt lines outside fenced blocks (`FENCE_RE`, as
  `open_items()` reads them), so a spec whose only such lines sit in a fence is written:
  `sdlc.py ship` stamps it, `vet` and `artifact_gaps()` report no template gap, and `status` shows
  `spec` with no `~`.
- A file whose prompts are outside any fence reads as a scaffold exactly as today: every template
  and default still does (`tests/test_defaults.py`, `tests/test_acceptance.py` and
  `tests/test_retro.py` pass unchanged).
- The factory's `_scaffold()` reads a fence the same way, and `tests/test_factory_agent.py`'s pin
  covers the fence rule as well as the pattern and the threshold.
- A test in `tests/test_sdlc.py` writes a spec with two `<…>` lines inside a fence and checks
  `is_unfilled()` is false; it fails on today's code. Another with one prompt inside a fence and two
  outside checks it is still true.
- **Moves O3:** a written spec no longer stops its landing at the commit step.

## Adds or removes

It narrows one rule to what it was meant to count: prompt lines outside fences. No new key,
refusal or reader; the fence reading is `open_items()`'s, reused. Nothing underneath would do
instead: the template's own prompts must still read as a scaffold, so the count has to tell the
two apart.

## Affected

- **Area:** the scaffold check that `vet`, `ship`, `status`, the board and the factory's
  `write-spec` share.
- **Files & components:** `scripts/sdlc.py` (`is_unfilled()`), `plugins/factory/scripts/factory.py`
  (`_scaffold()` and its comment), `tests/test_sdlc.py`, `tests/test_factory_agent.py`, and the
  one AGENTS.md sentence that states the rule ("A file with two or more lines starting with `<` is
  an unfilled scaffold"), reworded in place to say outside a fence.
- **Downstream:** every host's specs and plans as `status`, `vet`, `ship` and the board read
  them; a host doc whose prompts are only inside fences would now read as written, which no
  shipped default or template does.
- **Contracts:** the scaffold rule in AGENTS.md's *Tiers and stages*; `factory.py` never imports
  `sdlc.py`, so its copy stays a copy, pinned.

## Constraints

- Every file in `defaults/` and `templates/` still reads as unfilled.
- `factory.py` keeps its own copy of the rule, never an import of `sdlc.py`.
- AGENTS.md's `## Architecture` section is at its 400-line cap: the change adds no net lines there.

## Open questions

- Should an unclosed fence (an opening ``` with no closing one) hide the rest of the file? The
  Approach follows `open_items()`, which treats everything after it as fenced; a stray fence in a
  scaffold is unlikely, since the templates hold none.

## Approach

In `scripts/sdlc.py`, give `is_unfilled()` a count of `PROMPT_RE` lines outside fences, toggled
by `FENCE_RE` line by line as `open_items()` does, and say so in its docstring. In
`plugins/factory/scripts/factory.py`, copy the same reading into `_scaffold()`, with its own fence
pattern beside `PROMPT_RE`, and extend the comment above them. Extend
`tests/test_factory_agent.py`'s pin to check the fence pattern too, and add the two
`tests/test_sdlc.py` cases above, plus one for `_scaffold()`. Reword the AGENTS.md sentence in
place, keeping its line count.
