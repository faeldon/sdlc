---
id: 242
slug: recover-items-as-written
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 242 — Landing reads a RECOVER item as the approver wrote it · plan

> Written by the builder after reading `landing.py`'s `read_proposals()`, `unrecovered()`,
> `land_parts()`, `land_shown()`, `land_message()` and `land_signals()`'s exclusion, and
> `factory.py`'s `RECOVER_RE` and `risk_paths()`.

## Files to change

- `plugins/factory/scripts/factory.py`: `RECOVER_RE` lets the way back on the first line be empty
  (`- RECOVER: <path>:` with its steps indented below); a one-line item reads as before.
- `plugins/factory/scripts/landing.py`:
  - `read_recover()` (new): one pass over `decision.md`'s lines giving each item as (subject, way),
    its indented continuation lines (blank lines between them kept out) carried in `way` after a
    newline, dedented and indented two spaces; and the `- RECOVER:` lines it can't read (no
    `<subject>: `, or no way back at all), verbatim. `read_proposals()` takes its items from it,
    so `recover` keeps its shape for every caller; `recover_unread()` gives the unread lines.
  - `recover_item()` (new): `subject: way` as one string, for `land_parts()`'s `recover` and
    `land_message()`'s `How to recover:`, so the three readers never word it apart.
  - `land_shown()`'s `listed()`: an item's later lines indented under its `- `.
  - `recover_subjects()` (new): a subject's paths: split on commas outside `{…}` and `(…)`, a
    trailing `(…)` note dropped, backticks stripped, `{a,b}` expanded; None when the brackets
    don't balance. `unrecovered()` reads subjects through it, reusing `factory.risk_paths()`, and
    `covering_none()` (new) gives the subjects that cover none of the irreversible paths.
  - `land_signals()`'s exclusion (read by `land-check` and `land`): an unread `- RECOVER:` line
    refuses the change quoting it; a missing path's refusal lists every uncovered path, and
    quotes the item whose subject covers none of the irreversible paths when there is one.
- `plugins/factory/agents/approver.md`: the `- RECOVER:` bullet names the shapes read.
- `tests/test_land.py`: the three failing cases and the refusal's wording.

## Work order

1. Steps under an item: `RECOVER_RE`, `read_recover()`, `recover_item()`, `listed()`. Test: a
   decision.md with a three-step item reads whole in `land_parts()`'s `recover`, `land_shown()`
   and `land_message()`; the one-line item's existing tests unchanged.
2. Subjects: `recover_subjects()` and `unrecovered()`. Test: the brace list and the glob with a
   note each cover their paths; a plain comma list still does.
3. Refusals: `land_signals()`'s wording, with an unread line and an item covering nothing.
4. `approver.md`.

## Tests

- The multi-line item (2026-12-04-3): `test_a_recover_item_keeps_the_steps_under_it`.
- The brace list and the glob with a note (2026-11-23-1):
  `test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names`.
- The refusal quotes what it can't read: `test_a_recover_item_the_script_cant_read_is_quoted`.
- Existing: `test_a_landed_commit_says_who_passed_its_gate_and_carries_no_review_count` and
  `test_the_approver_proposes_dispositions_and_recovery` pin the one-line item and the refusal.

## Rollback

`git revert` undoes it all: nothing is written outside the repo. Commits landed with multi-line
`How to recover:` paragraphs stay as they are, which is the point.
