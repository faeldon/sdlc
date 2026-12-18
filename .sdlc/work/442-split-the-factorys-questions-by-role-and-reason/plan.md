---
id: 442
slug: split-the-factorys-questions-by-role-and-reason
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 442 — Split the factory's questions by role and reason · plan

> Written after reading `raised_decisions()`, `cmd_decisions()`, `cmd_answer()`, `read_ledger()`,
> `sub_lines()` (both copies), `open_ledger()`, `confirmed_defaults()`, `run_counts()`,
> `autonomy_counts()`, `retro._autonomy()`/`_autonomy_text()`/`_stops_by()`/`_stop_order()`,
> `sdlc._tick_confirmed()`, `run_state._reanswered()` and both `read_instructions()`.

## Files to change

- `plugins/factory/scripts/factory.py`: `RAISED_RE` gains an optional `: <reason>` inside the
  brackets (the text moves to group 3); new `QUESTION_REASONS`, `QUESTION_REASON_RE` and
  `normal_reason()`; `raised_decisions()` returns a 7th field, the normalised reason;
  `cmd_decisions()` files `  - REASON: <word>` after a new line's `sub_text()`;
  `read_instructions()` refuses a `line` row of the wrong types (R13); module docstring names
  the `- REASON:` line.
- `plugins/factory/scripts/run_state.py`: `_reanswered()` unpacks the 7th field (ignored).
- `scripts/factory_records.py`: copies of `QUESTION_REASONS` and `QUESTION_REASON_RE`; its own
  `ledger_reasons()`; `autonomy_counts()` adds `asked_roles`, `asked_rounds`, `asked_reasons`;
  `read_instructions()` copy of the R13 refusal.
- `scripts/retro.py`: `_autonomy()` adds `questions`, `by_role`, `by_round`, `by_reason` under
  `asked`; `_autonomy_text()` gets the line from a new `_asked_by()`.
- `plugins/factory/agents/builder.md`, `reviewer-{code,security,test,behaviour,ui,ux,docs}.md`:
  the reason form and the four reasons.
- `plugins/factory/README.md` (*Decisions that are yours*), `docs/REFERENCE.md`
  (*Retrospectives*): describe the reason line and the splits.
- Tests: `tests/test_factory_decisions.py` (R1–R6), `tests/test_retro.py` (R7–R10, and the
  exact `asked` dict in `test_retro_autonomy_counts_auto_landed_from_the_change_commit` gains the
  new keys), `tests/test_modules.py` (R11 names in `RECORD_NAMES`, R13 rows in
  `INSTRUCTION_TEXTS`), `tests/test_supervisor.py` (R13).
- `.sdlc/work/442-…/checks.md` (new): R12's acceptance check.

Reused, not re-derived: `sub_text()`/`sub_lines()` for the run under a line, `fill()`'s insert
right after the `D` line (so options land above the reason), `RENAMED` for roles,
`_stop_order()` for ordering, the existing `asked` sum for `questions`.

## Work order

1. **Raise and file a reason** (R1–R4, R6; constants for R11). Tests in
   `test_factory_decisions.py` first, red; then `RAISED_RE`, `normal_reason()`,
   `raised_decisions()`, `cmd_decisions()` and `_reanswered()`.
2. **Readers and writers keep the reason line apart** (R5). Tests over `read_ledger()`,
   `sub_lines()`, `open_ledger()`, `confirmed_defaults()`, `run_counts()`, `autonomy_counts()`'s
   old keys; ticks by `answer`, `decisions`' supersede/settle, ship's `_tick_confirmed()`. These
   readers need no code change: the tests pin it (they pass on first run, which is the claim).
3. **Core's copies and the split** (R7, R8, R11): copies pinned in `RECORD_NAMES`,
   `ledger_reasons()`, the three counts in `autonomy_counts()`.
4. **The retro** (R9, R10): `_autonomy()` keys and `_asked_by()`.
5. **The nit** (R13) in both `read_instructions()`.
6. **Docs and `checks.md`** (R12).

## Tests

- R1, R2: `test_a_raised_decision_reads_its_reason_in_every_shape`.
- R3: `test_a_reasonless_raise_files_the_ledger_it_did`, `test_a_reason_is_filed_last_under_its_line`.
- R4: `test_a_reason_is_filed_once_and_options_fill_above_it`.
- R5: `test_every_ledger_reader_ignores_a_reason_line` (parametrised),
  `test_a_tick_keeps_the_reason_under_its_line`.
- R6: `test_a_reason_changes_no_stop_hold_or_signal`.
- R7: `test_autonomy_counts_split_the_questions_by_role_round_and_reason`.
- R8: `test_autonomy_counts_read_an_old_ledger_as_before`.
- R9: `test_retro_autonomy_splits_the_questions`; `test_retro_says_what_autonomy_cannot_count`
  stays green.
- R10: `test_autonomy_text_names_questions_by_role_and_reason`.
- R11: `test_every_shared_name_is_the_factorys` and `test_the_record_readers_live_in_factory_records`.
- R12: `checks.md`, *Reasons are taught and described*.
- R13: `test_a_row_of_the_wrong_types_is_a_problem`; `test_the_instruction_readers_are_the_factorys`
  over the new `INSTRUCTION_TEXTS` rows.

## Rollback

`git revert` covers it all. Ledgers filed while it was in carry `  - REASON:` lines; an older
reader ignores them (no `LEDGER_RE` matches an indented line, `sub_lines()` stops at one), so
nothing outside the repo needs undoing.
