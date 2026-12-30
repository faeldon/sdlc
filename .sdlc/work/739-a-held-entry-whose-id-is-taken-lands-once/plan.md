---
id: 739
slug: a-held-entry-whose-id-is-taken-lands-once
kind: plan
created: 2026-12-31
updated: 2026-12-31
---

# 739 — An entry a change holds is filed once, under a free id, however the change lands · plan

> The builder's plan: the files the build touches and the order it went in.

## Files to change

- `scripts/closing.py`: `_branch_register_plan()` takes the rename (records first, then the text
  match, then the next free id), with `_renamed()`, `_entry_texts()`, `_say_renumbered()`,
  `_composed()` and `RENUMBERED_NOTE`; `_close_commit()` records before its writes, reports and
  names the final ids; `_register_beside()` passes the commit's renames; `_close_refusals()` shows
  them with the note.
- `scripts/land_change.py`: `_pr_register()` calls close's plan; `_step_register()` records before
  its writes and reports the composed ids; `_landing_refusals()` and `_pr_commit()` show them with
  the note, the commit naming them only with the file register; `_direct_steps()` shared by
  `_finish_direct()` and `_check_direct()`.
- `scripts/register_github.py`: `given()`, `give()`, and `ids_used()` counting each given id.
- `skills/close/SKILL.md`, `skills/close/pull-request.md`, `docs/REFERENCE.md`: R13's wording.
- `tests/test_register_github.py`, `tests/test_register_lands.py`, `tests/test_direct_landing.py`,
  `tests/test_pull_request.py` (a docstring): R1–R12.
- `.sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/checks.md`: R13.

## Work order

1. R1, R3: the rename in close's one plan, the record before the write, on all three ways.
2. R4–R7, R9–R11: the record's rules, the text fallback, the refusal, the count, the report.
3. R2, R8, R11 on the file register; R12's shared list; R13's docs and check.

## Tests

R1–R12 by the tests the spec names, plus `test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed`
for R5's recorded id; R13 by `checks.md`; R14 by the whole gate.

## Rollback

`git revert` of the change's commit. It doesn't remove the `given:` records a close wrote to
`sdlc-register-sends.json` in the git common dir, which the reverted code ignores; ids they hold
stay spent only while this code reads them.
