---
id: 622
slug: stage-line-test-and-patched-line
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T03:21Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-27-9, 2026-12-27-10]
depends_on:
serves: [O3, O4]
origin: self
fixes: [2026-12-27-9, 2026-12-27-10]
---

# 622 — The stage-line test can't race, and a gate's patch round says what opened it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two faults the 615 and 620 landing train met, each filed as a high bug:

- **2026-12-27-9: a flaky test turned a landing gate red.**
  `tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash]` runs
  `set -e; echo a | false` and expects its stopped call's stage line to be `<key>` or
  `<key> 0 1`. When `false` exits before `echo` writes, `echo` dies of a broken pipe and exits
  141, so the line reads `<key> 141 1` and the test fails with nothing wrong. It turned the
  train's tip gate red (3,284 other tests passed), which opened a patch round on 615 that changed
  nothing and cost another full gate.
- **2026-12-27-10: a landed commit blames the person for a round the gate opened.**
  `_patched_line()` in `plugins/factory/scripts/landing.py` builds a landed commit's
  `Patched (patch-<k>): …` paragraph from the round's ask record: its answers, kept lines and
  directions. A round the landing gate opened has none of them, so the paragraph falls back to
  `the person's words`. 615's landed commit `5cf57be8` says `Patched (patch-1): the person's
  words`, though the person gave none and the round changed nothing. History is the record the
  retrospective and a later reader trust.

- **Moves O3:** a landing gate is red only for a real fault, so a train stops less.
- **Moves O4:** a landed commit says truly what opened its patch round.

## Outcome

- The test's stopped call can't race: its pipeline's first stage never writes into a closed pipe
  (or the test accepts the broken-pipe exit for that stage), so it passes however the two
  processes are scheduled, and still fails if the stopped call's capture goes missing or doubles.
- `_patched_line()` never says `the person's words` for a round with no person's words. A round
  the landing gate opened (its ask record's `CAUSE: gate`) names that cause, `the landing gate`
  with the gate record it read; any other round with nothing to list names its cause, never the
  person. A round with answers, kept lines or directions reads as it does today.
- A test pins each: the gate round's paragraph names the gate and not the person; one with
  directions keeps the person's words.
- `./check.sh` passes.

## Adds or removes

It adds nothing: the test's pipeline loses its race, and the fallback phrase is replaced by the
round's own cause, which the ask record already holds.

## Affected

- **Area:** the factory's landing, and the machine tests.
- **Files & components:** `tests/test_machine.py`, `plugins/factory/scripts/landing.py`
  (`_patched_line()`), a test for the paragraph (`tests/test_land.py` or `tests/test_train.py`).
- **Downstream:** a landed commit's `Patched (patch-<k>):` paragraph, read by people and by
  `retro`; nothing parses its text.
- **Contracts:** none: no trailer, record format or lifecycle table changes.

## Constraints

- The test still proves 611 R5: one stage line per captured call, for each case it covers.
- A round with the person's words keeps naming them exactly as today.

## Open questions

## Approach

In `tests/test_machine.py`, change the stopped call's pipeline so its first stage writes nothing
(`set -e; true | false`), and its expected first line to match (`<key>` or `<key> 0 1`, as
today), or keep `echo a | false` and accept `141` for the first stage too; the builder picks the
one that keeps the test's meaning plainest. In `plugins/factory/scripts/landing.py`, give
`_patched_line()` the ask record's `cause` (`ask["cause"]`, which `read_patch_ask()` already
returns): with nothing in `said`, it writes the cause, `the landing gate (<its GATE: record>)` for
`gate`, and the cause's own name for any other, never `the person's words`. Its docstring says so.
Add a test that builds a gate round's ask record with no answers, kept lines or directions and
checks the paragraph names the gate and holds no `person`.
