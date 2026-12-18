---
id: 443
slug: sweep-prompt-assertions-and-two-nits
tier: 1
impact: none
stage: shipped
created: 2026-12-18
opened: 2026-12-18T08:44Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-12
depends_on:
serves: [O3]
origin: self
---

# 443 — Sweep fragile `not in prompt` assertions, and two nits

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Tests that assert a short word is absent from a builder's prompt can fail on the worktree's own
name, because the prompt carries the script's path (`check_line()`), and the path carries the
change's slug. 441's first gate went red this way: `test_rework_hands_the_builder_its_cheap_nits`
asserted `"later" not in prompt`, and the slug was `…-moves-later`. 441's builder fixed that one
test by asserting the full line instead. The other `not in prompt` assertions (18 in `tests/`,
such as `test_factory_loop.py:795`'s `"two things" not in prompt and "name it" not in prompt`)
were never swept, so any later change whose slug holds one of their words turns the gate red for
a reason that has nothing to do with its code (2026-12-18-12).

Two small nits sit on code nearby and go with it:

- 2026-12-17-7: `plugins/factory/MACHINE.md` quotes the machine strip and the `waiting for …`
  messages as the code printed them when 417 wrote the page. 411 reworded the strip since, and
  the quotes were never checked against what the code prints today.
- 2026-12-18-10: `_stalled_changes()` in `scripts/sdlc.py` (`status --stalled`'s JSON) sets
  `mode` to `"factory"` whenever a change has a `runs/` folder, while the non-JSON path takes
  `mode` from the reading. A change with a `runs/` folder isn't always read as a factory change,
  so the two outputs can disagree about whether it is stalled.

## Outcome

- Every `not in prompt` assertion in `tests/` asserts something that can't appear in a worktree
  path or a slug: a whole line, a phrase with punctuation or spacing a slug can't hold, or a
  check scoped to the part of the prompt that isn't the script's path. A test proves the point:
  the swept assertions still pass when the change's slug contains each word they assert absent.
- `plugins/factory/MACHINE.md` quotes the strip and each `waiting for …` message exactly as the
  code prints them today, checked against the strings in the factory's scripts.
- `_stalled_changes()` and the non-JSON path derive `mode` the same way, from one helper, so
  `status --stalled` and `status` agree on which changes are stalled. A test covers a change with
  a `runs/` folder that isn't read as a factory change.
- `./check.sh` passes.
- **Moves O3:** a change's gate goes red only for its own code, never for the words in its name.

## Adds or removes

Adds nothing to what the plugin does: it tightens tests, corrects a doc's quotes, and replaces two
derivations of `mode` with one shared helper, removing a duplicate rather than adding a rule.

## Affected

- **Area:** the test suite, the factory's machine doc, `status`'s stalled reading.
- **Files & components:** `tests/test_factory_loop.py` and the other tests holding
  `not in prompt` assertions; `plugins/factory/MACHINE.md`; `scripts/sdlc.py` (`_stalled_changes()`
  and the non-JSON stalled path).
- **Downstream:** the gate, which every change runs; readers of `plugins/factory/MACHINE.md`;
  `status --stalled`'s JSON and the board's Stalled, which read `mode`.
- **Contracts:** none.

## Constraints

- No assertion is weakened into something that can't fail: each swept test must still fail if
  the word it guards against really did reach the prompt.
- `status`'s non-JSON output stays as it is today for every change it reads correctly.

## Open questions

- Which of the 18 assertions are actually exposed (the word could be in a slug) and which are
  safe already (punctuation, long phrases)? The builder decides per assertion, and says which in
  its report.

## Approach

Grep `tests/` for `not in prompt` (and close variants reading the same prompt), and rewrite each
exposed one to assert a full line or a phrase a slug can't hold, as 441 did, or to check the
prompt with its script path removed; add one test that builds a change whose slug holds the
guarded words and runs the swept checks. Check every quoted string in `MACHINE.md` against the
factory scripts' current output strings and correct each that differs. Move `mode`'s derivation
into one helper that both `_stalled_changes()` and the non-JSON path call, and add a test for a
`runs/` folder that isn't a factory run.

Nits taken in: 2026-12-17-7, 2026-12-18-10.
