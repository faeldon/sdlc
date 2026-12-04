---
id: 254
slug: stopped-run-assumed-decisions
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 254 — A stopped factory change shipped by hand shows its assumed decisions · plan

> Written by the builder after reading `scripts/sdlc.py` (`cmd_preflight()`, `SHIP_BRANCHES`,
> `ship_question()`, `ship_preview()`, `cli_preflight()`, `cmd_ship()`), `scripts/factory_records.py`
> (`LEDGER_RE`, `reading()`, `card_reading()`, `autonomy_counts()`), `factory.py`'s `read_ledger()`,
> `sub_lines()`, `OPTION_RE`, `WHY_RE`, `landing.py`'s tick of open defaults, `skills/ship/`, and
> the tests that pin them.

## Files to change

- `scripts/factory_records.py`: copies of `OPTION_RE`, `WHY_RE`, `sub_lines` (factory.py's names);
  new pure readers `open_ledger(folder)` (R1's three lists; each item also carries `line`, its
  1-based line number, which R7's refusal and R8's tick need) and `confirmed_defaults(folder)`
  (the ids ticked exactly `DECIDED + CONFIRMED`, for R8).
- `scripts/sdlc.py`:
  - `cmd_preflight()`: a `decisions` part from `open_ledger()`, its problems prefixed `decisions: `.
  - `SHIP_BRANCHES`: `assumed.md` right after `factory.md`.
  - `ship_question()`: `assumed`, `changed` args and R4's clause; R5's refusal of a `--changed` id
    that isn't an open default.
  - `ship_preview()`: the `Assumed decisions:` block (R6).
  - `cmd_ship_question()`, `cmd_ship_preview()`: read the ledger themselves, take `changed`.
  - `cli_preflight()`: `--changed D<n>` (repeatable), allowed with `--preview` and `--question`
    only.
  - `cmd_ship()` / `cli_ship()`: `--confirmed IDS`, R8's and R7's refusals after the undone-items
    one, and the tick after the last refusal (after `stamp_shipped`'s own check), before the
    intent is written.
- `skills/ship/assumed.md` (new): Step 0, Step 4, Step 6.
- `skills/ship/factory.md`: the open-defaults paragraph moves out; CONFIRM and settled stay.
- `skills/ship/SKILL.md`: Step 0's `branches` list, Step 4's list of branch sections, Step 5's
  example and what the approval covers, Step 6's `--confirmed` and refusal paragraph; within its
  line budget if the rewrap allows, else the budget rises with a note.
- `AGENTS.md`: *The factory*'s "only reads" sentence names ship's tick (the spec's contract edit).
- `docs/REFERENCE.md`: preflight's `decisions` part, `--changed`, ship's `--confirmed`.
- Tests: `tests/test_preflight.py` (R1–R6, R10), `tests/test_sdlc.py` or a new
  `tests/test_ship_ledger.py` (R7, R8), `tests/test_modules.py` (R9), `tests/test_skills.py` (R12).

## Work order

1. **The reader.** `factory_records.open_ledger()`, `confirmed_defaults()` and the copies; tests
   for R1's reader shape and R9's pins. Nothing calls it yet.
2. **Preflight and the branch.** The `decisions` part, its problems (R3), `assumed.md` in
   `SHIP_BRANCHES` with the new file written (R2's file test needs it). Tests R1–R3.
3. **The question.** Clause and `--changed`, refusal (R4, R5), the example in `SKILL.md`.
4. **The preview.** Block and `--changed` with `--preview` (R6), R10's no-ledger test.
5. **The stamp.** `--confirmed`, refusals, tick (R7, R8); run `test_land.py`, `test_train.py` (R11).
6. **The skill and docs.** `assumed.md` filled out, `factory.md` trimmed, `SKILL.md`, AGENTS.md,
   REFERENCE.md; R12's tests.

## Tests

- R1: `test_preflight_reads_the_ledger_s_open_lines`, `test_preflight_s_decisions_part_is_empty_without_a_ledger`.
- R2: rows in `test_ship_branches_condition`; `test_ship_branches_are_the_files_beside_ship` (existing).
- R3: `test_preflight_refuses_an_open_blocking_line`.
- R4: `test_ship_question_confirms_each_open_default`, `test_ship_question_names_a_changed_default`,
  `test_question_with_every_clause_matches_ship_s_example` (updated).
- R5: `test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default`.
- R6: `test_ship_preview_lists_each_assumed_decision`, `test_preview_refuses_question_only_flags_but_changed`.
- R7: `test_ship_refuses_an_open_ledger_line_then_ships_once_each_is_answered`.
- R8: `test_ship_confirmed_ticks_exactly_as_the_landing_does`,
  `test_ship_confirmed_refuses_a_blocking_or_unknown_id`, `test_ship_confirmed_is_harmless_on_a_rerun`.
- R9: `RECORD_NAMES` gains the names; `test_every_shared_name_is_the_factorys` pins the regexes;
  a new test pins `sub_lines` to factory.py's on sample inputs.
- R10: `test_a_change_without_a_ledger_ships_as_before`.
- R11: `tests/test_land.py`, `tests/test_train.py`, unchanged.
- R12: `test_ship_s_assumed_branch_confirms_and_changes_by_the_script`; the two existing
  factory.md tests on open defaults now read `assumed.md` for the rules that moved.

## Rollback

`git revert` undoes all of it. Nothing outside the repo is written. A change shipped while this
was in place has its `decisions.md` lines ticked in its own commit, in the landing's own form, which
every reader already reads; a revert leaves them ticked, which is correct.

## As built

- `open_ledger()`'s items carry `line` beside R1's keys, and `confirmed_defaults()` is a second
  reader, both in `factory_records.py` and in `RECORD_NAMES`; `sub_lines` is pinned by its own
  test (`test_sub_lines_is_the_factorys`), the regexes by `test_every_shared_name_is_the_factorys`.
- `preflight --preview --changed` refuses an id that isn't an open default, as `--question` does
  (R5's rule, applied to both outputs so neither shows a change the other refuses).
- `cmd_ship()`'s ledger refusals sit after the undone-items one (`_ledger_refusal()`); the tick
  (`_tick_confirmed()`) runs after `stamp_shipped`'s own refusal, just before the intent is
  written, and keeps each line's ending and every other byte.
- R7–R8's tests live in a new `tests/test_ship_ledger.py`, which reads `landing.py`'s tick
  expression from its source and evaluates it with `factory.py`'s constants to compare.
- `skills/ship/SKILL.md` is 488 lines: its budget in `test_ship_s_skill_stays_under_its_budget`
  rose by 5, for the pointers to `assumed.md` and `--confirmed` in Steps 0, 4, 5 and 6.
- Docs: AGENTS.md (*The factory*: ship's tick) and REFERENCE.md (preflight's `decisions`,
  `--changed`, ship's `--confirmed`).
