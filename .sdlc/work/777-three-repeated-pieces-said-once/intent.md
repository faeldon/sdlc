---
id: 777
slug: three-repeated-pieces-said-once
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T01:07Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-13, 2026-12-31-26]
depends_on:
serves: none
origin: self
---

# 777 — The held-entry rename and the cost rows are each read by one function, and a check that can't matter is gone

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three small pieces of duplicate or dead code. None loses anything today, but each is a second place to
remember when the first one changes.

- **The rename of a held entry is written twice** (nit `2026-12-31-9`). When a register entry's id is already
  taken, its new id has to replace the old one everywhere the text names it, in one pass, so an id just given
  is never replaced again. `closing._renamed()` does that for a change's close, and `renumber()`, inside
  `land_record._replayed_register()`, repeats the same pattern for a retrospective's pull request.
- **A change's cost rows are read twice** (`2026-12-31-13`). `factory.cost_rows()` parses `runs/costs.jsonl`
  itself, though `run_records.parse_costs()` already does. The two disagree on a damaged file: a byte that
  won't decode makes `cost_rows()` raise, which stops the agent about to start, while `parse_costs()` counts
  the line as unknown and goes on. They also differ on a row with no `session`, which only `cost_rows()` keeps.
- **Two functions parse words that no longer matter there** (`2026-12-31-26`). `factory.built_after_raise()` and
  its copy, `run_records._built_after_raise()`, take `(supersedes D<n>)` off the line that raised a decision.
  Those words belong on a default, and since 760 a changed default never reaches either function. On a blocking
  line that carries them by mistake, the parsing does harm: the ledger keeps the words, the two texts no longer
  match, and an answer the builder built still reads as unbuilt.

## Outcome

- One function holds the one-pass replacement of ids in a text. Close's held entries, a retrospective's new
  entries and the lines it added to its other files all go through it, with the same result as today.
- `factory.cost_rows()` returns `run_records.parse_costs()`'s rows and parses nothing itself. A costs file with a
  byte that won't decode no longer stops an agent from starting: that line is skipped.
- A cost row with no `session` is left out, as it already is from every total.
- Neither copy of `built_after_raise()` reads `(supersedes D<n>)`. A blocking line that carries the words, and
  whose answer the builder reports built in the same round, reads as built in both copies.
- Every other decision reads as it does today, and which ids are given, and when, does not change.
- The undecodable cost line and the blocking line each have a test that fails on today's code. `./check.sh`
  passes.

## Adds or removes

Removes a second regex pass, a second parser of the cost rows and two dead reads. It adds one small helper, which
the first two callers share. Nothing underneath can go instead: both renames and all the callers of `cost_rows()`
are in use.

## Affected

- **Area:** close's and a record's landing (`scripts/`), and the factory's run records.
- **Files & components:** `scripts/closing.py`, `scripts/land_record.py`, `scripts/run_records.py`,
  `plugins/factory/scripts/factory.py`, and their tests.
- **Downstream:** close, a retrospective landed through a pull request, the factory's cost labels (`purpose_of()`),
  its read of a moved session's commands (`session_moves()`), the `/code-review` trial, and the board and
  `status`, which read unbuilt answers.
- **Contracts:** a number is never given twice. This changes only how a new id is written into text, never how
  one is chosen. `run_records._built_after_raise()` stays a pinned copy of `factory.py`'s.

## Constraints

- How each caller picks a new id, and what it counts as taken, stays as it is: close first reuses an id an
  earlier run filed with the same text, and a record also counts an id that landed and left again.
- `SUPERSEDES_RE` stays: filing a decision and matching one raised again both use it.
- The core still never runs `factory.py`, nor the factory `sdlc.py`'s code beyond what it loads today.

## Open questions

- ~~Does a cost row with no `session` count in `purpose_of()`?~~ Resolved: no. `record_cost()` always writes one, and
  none of the 4,940 rows in the last 400 closed changes lacks it, so only a hand-edited or damaged file could.
- ~~Do `trial.tagged_cost()` and `trial._rework_cost()` join this?~~ Resolved: no. Each picks lines out first and
  then hands them to `parse_costs()`, and the trial goes when it ends.

## Approach

Nits taken in: 2026-12-31-9.

In `closing.py`, take the regex and its substitution out of `_renamed()` into a helper that takes a text and
`{old: new}` and returns the text, unchanged when there is nothing to rename. `_renamed()` calls it for each held
entry. `land_record._replayed_register()` drops its own `renumber()` and calls it, as
`sdlc.closing.<name>`, for the added entries and, through `_in_added_lines()`, for the record's other files.
The close's own check on refusals, which only searches with the same pattern, may share the pattern if that reads
more simply.

In `factory.py`, `cost_rows()` reads the file's bytes and returns `run_records.parse_costs(...)["rows"]`, empty with no
file. Its callers don't change. Its docstring says a row with no session is left out.

In both copies of `built_after_raise()`, compare with the raised line's text as it is, and take the words out of the
docstring. The pinned comparison in `tests/test_modules.py` gains the new case through the shared fixture.

Tests go beside the ones that cover each today: `tests/test_board.py` (the costs parsed in one place, the
undecodable byte), `tests/test_factory_decisions.py` (a blocking line with the words), and the existing rename tests
in `tests/test_record_pull_request.py`, `tests/test_register_lands.py` and `tests/test_register_github.py`, which
should pass unedited.
