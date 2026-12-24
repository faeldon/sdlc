---
id: 544
slug: failed-scratch-move-stays-home
tier: 1
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T12:43Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-23-17
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-23-17]
---

# 544 — A failed call into a scratch directory leaves the session at home

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory's evidence check reads a behaviour reviewer's cited `cd <its own worktree> && X` as a
command never run, though the session ran X itself from that worktree and X passed. Seen
2026-12-23 on 540: the transcript shows the pytest run without the cd, 4 passed, and the cited
copy with the cd has no result, so the stop said never ran. Its mend and its reask were both spent
on it, and 540 had to be shipped by hand. It is the second behaviour stop on how a command was
cited rather than on what it found.

540's committed record (`build/round-1.behaviour.evidence.md`) shows why, the same way in all
three of its runs. The call just before the bare pytest was a scratch-repo step,
`cd <tmp>/…/host && perl … spec.md && uv run … sdlc.py vet --strict`, which exited 1 and whose
output has no `Shell cwd was reset to <own>` line. `_home_walk()` (in
`plugins/factory/scripts/evidence.py`) keeps the session away after a move with no reset line, and
337's exception (a failed call leaves the session at home) covers only moves home or inside the
checkout, so the next call, the bare `uv run --group dev pytest -q … tests/test_sdlc.py::…`, was
read as run in `<tmp>`. `_home_cd()` then looked for the citation's rest among the calls run at
home and found none. The record itself shows the session never left: that pytest names
`tests/…` paths relative to the worktree and passed, which it can only do there. The harness
resets a call's directory after a failed call too; it just doesn't print the reset line then.

## Outcome

A behaviour reviewer's `## Evidence` citing `cd <own worktree> && X`, where the session ran X bare
right after a failed call that moved into a scratch directory with no reset line, is accepted as
run, its exit X's. A test built on 540's shape (a failed `cd <tmp>/… && …` with no reset line, then
the bare command, exit 0, cited with the `cd` home) passes, and fails without the change. These are
still refused, each pinned by a test: a move into `<tmp>` that exited 0 with no reset line, and a
failed move into another change's worktree or the main checkout.

- **Moves O6:** a factory change stops its person only for what needs them: no mend, reask or
  hand ship spent on a command the session ran and passed.

## Adds or removes

It widens one existing exception rather than adding a rule: 337's "a failed call leaves the
session at home" grows from moves home or inside the checkout to moves into a scratch directory
outside every checkout (`<tmp>/…`, as the record writes it). Nothing underneath removes the need.
Matching a cited `cd <own> && X` to X wherever the judge thinks the session was would be simpler,
but it would let a run in a scratch repo vouch for a command cited as run in the worktree, which
is the mistake the home walk exists to prevent.

## Affected

- **Area:** the factory's evidence judge.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_home_walk()`, its docstring and
  the module docstring's *A move inside the checkout* paragraph), and `tests/test_evidence.py` or
  `tests/test_evidence_record.py` for the cases.
- **Downstream:** every builder report, behaviour check and mend the factory judges, through
  `verdicts`, `land-verdicts` and the board's step. A wider rule passes more citations, so a wrong
  one would vouch for a command run elsewhere.
- **Contracts:** AGENTS.md's factory rule that a builder report and behaviour check end with
  evidence the script checks against what the session ran; the shapes in `factory.py`'s
  `NEVER_RAN_SHAPES` stay as they are.

## Constraints

- A move that exited 0 with no reset line still keeps the session away, as 322 R6 has it.
- A failed move into another checkout (another change's worktree, or the main checkout from a
  worktree's session) is still read as before: the record shows nothing about those.
- No citation is matched by its rest alone outside the home walk.

## Open questions

- Does the harness also leave out the reset line for a failed call that moved into a directory
  inside the session's working directories but outside the checkout? 540's record shows only
  `<tmp>`, so the change covers only that, and says so in the docstring.

## Approach

In `_home_walk()`, the failed-call branch that keeps `at_home` takes one more kind of move beside
`_home()` and `_inside()`: a path under the record's `<tmp>` placeholder, the scratch directory
the record already writes for the system temp folder. A successful call keeps today's reading, and
so does any other move. Update `_home_walk()`'s docstring and the module docstring's *A move inside
the checkout (337, D1)* paragraph to name the scratch case and 540's record as its evidence. Add
the tests the Outcome names to `tests/test_evidence.py`, built the way that file builds a record:
the accepted 540 shape, a success with no reset line, and a failed move into another worktree,
each failing without the change where it should.
