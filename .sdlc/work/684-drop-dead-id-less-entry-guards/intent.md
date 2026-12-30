---
id: 684
slug: drop-dead-id-less-entry-guards
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T02:05Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-9
depends_on:
serves: [O7]
origin: self
---

# 684 — Remove the remaining dead id-less register-entry guards in status and next_up

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`scripts/sdlc.py` still guards against a register entry with no id in four places, though no such
entry can exist: `parse_entries()` makes an entry only from an `ENTRY_RE` heading, which requires
the `[YYYY-MM-DD-N]` id. 678 removed two such guards (`seed_command()`, `_next_themes()`) and left
these, noted as undone when it landed:

- `_standings()`: `if not e["id"]: continue`.
- `next_up()`'s `waits`: `ids[t] or f'"{t}"'`, the quoted-title fallback from 675 R3.
- `cmd_status`'s waiting row under `--all`: `f"{w['id']} {w['title']}" if w["id"] else w["title"]`.
- `tests/test_next_up.py`'s `_free_and_held()`, which keys a row by `r["id"] or r["title"]`.

Each is a branch no input reaches. A reader has to work out that it is dead, and a test keyed "by
id or title" suggests a case the code doesn't have.

## Outcome

- The four guards are gone: `_standings()` reads every entry, `waits` holds ids, the `--all`
  waiting row always prints `<id> <title>`, and `_free_and_held()` keys by id.
- `rank`'s `if i["id"]` in `_next_themes()` stays: a ranked `nits` line really has no id.
- `sdlc.py status`, `status --all` and `status --json` print the same as before on the suite's
  registers, and `./check.sh` is green.

## Adds or removes

It only removes: four unreachable branches and their wording in docstrings. It adds no rule, check
or case.

## Affected

- **Area:** core's status and next-up reading of the register.
- **Files & components:** `scripts/sdlc.py` (`_standings()`, `next_up()`, `cmd_status`),
  `tests/test_next_up.py` (`_free_and_held()`).
- **Downstream:** `/sdlc:status`, the board and the factory's seed path read these; none sees an
  id-less entry today, so none changes.
- **Contracts:** none.

## Constraints

- No change in what any command prints for a register `parse_entries()` can produce.
- `_next_themes()`'s `rank` guard is left alone.

## Open questions

- None.

## Approach

Delete each guard and simplify the expression around it; where a docstring or comment says "or its
title, with none", drop those words. Before deleting, confirm for each that every caller's entries
come from `parse_entries()` (or the GitHub register's equivalent, which also gives every entry an
id), and say in the report which were checked. If one turns out reachable, leave it and say why.
No new test: the existing status and next-up tests pin the output, and a test for an unreachable
input would be the same dead case kept alive.
