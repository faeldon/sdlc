---
id: 242
slug: recover-items-as-written
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T00:33Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-3, 2026-11-23-1]
reworks: [103]
serves: [O6]
origin: host
---

# 242 — Landing reads a RECOVER item as the approver wrote it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Landing reads the approver's `- RECOVER:` lines in `decision.md` in two ways that lose what was
written:

- **Steps under an item are dropped (2026-12-04-3).** `landing.py:281` matches each line alone
  against `factory.RECOVER_RE` (`factory.py:6150`), so an item ending in a colon with its steps as
  an indented numbered list keeps only its first line, in `land-check`'s `recover`, the landing
  question's preview and the commit's `How to recover:` (`landing.py:402`, `:488`). Seen in a host
  on 2026-12-03: a three-step recovery reached the person and the commit as `<path>: as <admin
  role>, typed by the person:`, a line that promises steps and gives none. The person approved a
  recovery they couldn't read, and the commit, where a later revert looks, lost the steps.
- **Some ways of naming paths cover nothing (2026-11-23-1).** `unrecovered()` (`landing.py:315`)
  splits each item's subject on every comma before matching the irreversible paths, so a brace list
  (`skills/{intent,spec,plan}/SKILL.md`) or a glob with a note after it (`skills/*/SKILL.md (build,
  intent, …)`) breaks into pieces that match nothing. Seen in a host on 2026-11-23: two changes
  that covered every file were each excluded from `/sdlc-factory:land` with "proposes no How to
  recover for …: ship it by hand", the refusal listing only five paths, so it read as if the
  approver had skipped files it covered.

## Outcome

- An item's indented lines are part of it, shown in `recover`, the landing preview and the commit's
  `How to recover:`; or such an item is refused before the question, quoting the approver's line.
  Never half-shown.
- A brace list and a glob followed by a note each cover the paths they name; a subject the script
  can't read is refused quoting the approver's line, not a list of paths.
- The approver's instructions (`agents/approver.md`) name the shapes a `RECOVER` item may take,
  matching what the script reads.
- Tests in the factory's landing tests fail on each subject above: the multi-line item, the brace
  list, the glob with a note.
- **Moves O6:** a landing shows the recovery the approver wrote, and never sends a covered change to
  `/sdlc:ship` because of how its paths were written.

## Affected

- `plugins/factory/scripts/landing.py` (reading `RECOVER` items, `unrecovered()`, the refusal's
  wording), `plugins/factory/scripts/factory.py` (`RECOVER_RE`).
- `plugins/factory/agents/approver.md` (the `- RECOVER:` line).
- The factory's landing tests.
- Read by every factory landing in a host with `[review] irreversible` paths, and by the
  `How to recover:` lines in their commits.

## Constraints

- An existing one-line item reads as it does now; commits made before are untouched.
- A change is still excluded when an irreversible path has no recovery, and nothing is approved
  that the person wasn't shown.
- The landing's question and preview stay the script's own wording.

## Approach

Read a `RECOVER` item with its indented continuation lines in the same pass over `decision.md`, and
carry them through `recover`, the preview and the composed commit message. In `unrecovered()`, split
a subject on commas outside `{…}` and `(…)`, expand a `{a,b}` brace list, and drop a trailing
parenthetical note before matching; when a subject still can't be read, the refusal quotes the item.
Update the approver's `RECOVER` line to name the shapes read. Add the three failing cases as tests.

## Open questions

- Carry the steps (keeps the approver's natural shape), or refuse them and require one line per item
  (simpler, but puts the burden on the approver's prompt)? The bug offers both.
- Should the refusal list every uncovered path rather than the first five?
