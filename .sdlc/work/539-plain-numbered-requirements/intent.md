---
id: 539
slug: plain-numbered-requirements
tier: 1
impact: minor
stage: shipped
created: 2026-12-23
opened: 2026-12-23T10:17Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-23-1
depends_on: []
serves: [O3]
origin: self
fixes: [2026-12-23-1]
---

# 539 — The factory edits a spec whose requirements are numbered 1., 2., …

## Problem

`requirement_items()` in `plugins/factory/scripts/factory.py` reads a spec's requirement only when
its line holds `R<n>.` (`REQ_ITEM_RE`). The spec template's scaffold is a plain list, `1.` and
`2.`, and spec-writers often keep that shape, so a spec numbered `1.` … `25.` has items the
factory can't see. Every edit the person's answer asks for then stops the change: a move, an
addition, a change or a drop. `verdicts` reads `D1 changes R25, but spec.md's ## Requirements
holds no R25: edit spec.md by hand, then rerun`, though item 25 is there. `run_state.py`'s
readers of moves, additions and rewrites all go through `requirement_items()`, so all four stop
the same way.

`scripts/metrics.py`'s `requirements()` already reads a plain-numbered list as `R1`, `R2`, …
when the section has no `R<n>` item, so close's measuring and the factory disagree on what the
same spec's requirements are.

Met on 2026-12-22 by 535, whose `change R<n> to:` answer stopped its run; the specs of 533, 534
and 537 were numbered the same way.

Taken in with it, nit 2026-12-22-28: `factory.py instruct --set` can replace a supervisor ledger
line's how-to-check words or its name, but never clear one, since an empty file is skipped. The
instruct skill says so and offers to close the line and write a new one instead.

## Outcome

- On a spec whose `## Requirements` holds no `R<n>` item, `requirement_items()` reads each
  top-level `<n>.` item as `R<n>`, as `metrics.requirements()` does. A person's `move R<n> to
  Verification`, `add a requirement:`, `change R<n> to:` or `drop R<n>` answer then edits that spec
  as it would an `R<n>.` one, and `verdicts` names the step instead of stopping.
- An edit keeps the spec's own shape: an added item on a plain-numbered spec is `<k>.`, one past
  the highest, never an `R<k>.` among plain items. A changed, moved or dropped item keeps its
  number where it was.
- A spec holding any `R<n>` item reads exactly as it does today: its plain sub-items are never
  requirements.
- Tests in `tests/test_factory_loop.py` build a plain-numbered spec and run each of the four edits through
  `move_spec`, `amend_spec` and `rewrite_spec`, and one `verdicts` reading past a `change R<n>
  to:` answer on it; each fails on today's code.
- `factory.py instruct --set S<n> --clear check` (or `--clear name`, either or both) sets that part
  of an open line to none. `instruct --list` then shows it with none, and the instruct skill passes
  `--clear` where its preview showed a part as `none`, instead of offering a close and a new line.
  A test in `tests/test_supervisor.py` covers each.
- **Moves O3:** a person's answer about a requirement edits the spec and the run goes on, with no
  stop to edit `spec.md` by hand.

## Adds or removes

It widens one reader: `requirement_items()` takes a second, plain shape, the one
`metrics.requirements()` already takes, so the two read the same items. The other way, refusing
plain numbering at `write-spec` or rewording the template's scaffold, would leave every host spec
already written in that shape unreadable, and a host's own template override would keep producing
it. For the nit, it adds one flag, `--clear`, to an existing command; no new key or file.

## Affected

- **Area:** the factory's spec edits (moves, additions, rewrites) and the supervisor ledger's
  `instruct` command.
- **Files & components:** `plugins/factory/scripts/factory.py` (`requirement_items()`,
  `amend_spec()`, `move_spec()`, `rewrite_spec()`, the regexes they use, `cmd_instruct_set()` and
  its argument), `plugins/factory/scripts/run_state.py` only if a message there names the shape,
  `plugins/factory/skills/instruct/SKILL.md` (its "For a change" step),
  `tests/test_factory_loop.py`, `tests/test_supervisor.py`.
- **Downstream:** the supervisor and the person answering a decision about a requirement; the
  spec-writer's `Nits taken in:` line and `verdicts`' readers of `R<n>` ids; `instruct --list`,
  the board's and `status`'s instruction lines, which already read a part set to none.
- **Contracts:** "No agent edits an approved spec: `move`, `amend` and `rewrite` are its only
  edits, each fixed, on the person's answer" (AGENTS.md) still holds: those three stay the only
  edits, now on either shape. The instruct skill's WAIT, what it asks and what its yes approves,
  is unchanged.

## Constraints

- A spec with any `R<n>` item reads as today; a plain list inside one (a requirement's own
  sub-items) is never read as requirements.
- The edits still change only the item they name and the line they add.
- `instruct --set` stays the person's write, refused in an agent's session; `--clear` is refused
  beside a file that sets the same part, and for a closed line or an id with no line, as `--set`
  is today.
- AGENTS.md's `## Architecture` section is at its 400-line cap: the change adds no net lines there.

## Open questions

- Should an item numbered `R3` under a plain `3.` marker (`3. R3. …`, which `REQ_ITEM_RE` reads
  today) still read as written? The Approach keeps it: only a section with no `R<n>` item at all
  takes the plain reading.

## Approach

In `factory.py`, beside `REQ_ITEM_RE`, add a plain item pattern for a top-level `<n>.` line, and
have `requirement_items()` read items with it only when the section has no `REQ_ITEM_RE` match,
giving each the id `R<n>` and its `<n>.` marker as its prefix. `amend_spec()` then numbers the new
item from those ids too and writes `<k>.` when the last item's prefix holds no `R<n>`, so the added
line keeps the list's shape; check `move_spec()` and `rewrite_spec()` keep a plain prefix as they
keep an `R<n>.` one, and that `REQ_ID_RE`'s scan of the section counts plain items where it has to.
Name the plain shape in each docstring. Tests: a plain-numbered spec through each edit, a mixed
spec read as today, and a `verdicts` reading past a `change R<n> to:` answer.

For the nit, `instruct --set` takes `--clear check|name` (repeatable); each adds that key as None
to the `set` row, which `run_records.instruction_state()` already applies field by field, and the
refusals above. The instruct skill's "For a change" step passes `--clear <part>` for a part its
preview showed as `none`, and its sentence offering a close and a new line goes.

Nits taken in: 2026-12-22-28.
