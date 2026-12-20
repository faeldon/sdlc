---
id: 497
slug: clarified-directions
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 497 — The supervisor may word a direction more clearly, for the person to approve · plan

> Written after reading `cmd_tell()`, `cmd_instruct()`, the instruction readers in `factory.py`
> and `scripts/factory_records.py`, `sdlc.instructions()` and `instruction_line()`, the ledger
> readers (`read_ledger()`, `sub_lines()`, `ledger_risk()`, `decisions`' `fill()`, the records
> module's `open_ledger()` and `reading()`), the prompt parts, the build skill and the docs.

## Files to change

- `plugins/factory/scripts/factory.py`: `TELL_FROM_FILE`; `cmd_tell(..., clarified=False)` reads
  and checks the from-file before any write, writes the sub-line (after the direction line, or last
  in a finding's indented run), one `_write_row()`, removes both files, reports `clarified_from`;
  `cli_tell` gains `--clarified`. `INSTRUCTION_FROM_FILE`; `cmd_instruct(..., clarified=False)`;
  `cli_instruct` gains `--clarified` (refused with `--list`, `--close`, `--hook`, `--set`);
  `read_instructions()` checks `clarified_from`; `instruction_state()` carries it;
  `open_instructions()`'s keys gain it.
- `scripts/factory_records.py`: the copies of `read_instructions()` and `instruction_state()`.
- `scripts/sdlc.py`: `instructions()`'s keys gain `clarified_from`; `instruction_line()` prints
  `clarified from:`.
- `scripts/board.py`: its docstring names the key (the page is untouched, as the spec says).
- `plugins/factory/prompts/common.md` (`direction`), `review.md`, `arbitrate.md`, `approve.md`:
  the directed words (R9).
- `plugins/factory/agents/builder.md`: *The person's direction*.
- `plugins/factory/skills/build/SKILL.md`: *Words for a running change*, **Findings**, `decide`,
  *Words about the queue*.
- `plugins/factory/prompts/orienting.md`: *Recording instructions*.
- Docs: `plugins/factory/README.md` (*Your direction for a running build*, *Your instructions
  about the queue*), `docs/REFERENCE.md` (*A factory run's words mid-run*), `docs/FEATURES.md`
  (`tell`, `instruct`).
- Tests: `tests/test_factory_decisions.py` (R1–R3), `tests/test_factory_edits.py` (R4),
  `tests/test_modules.py` (R5, R7's pin case), `tests/test_supervisor.py` (R6, and
  `test_no_flag_takes_the_persons_words`'s flag list), `tests/test_status.py` (R7, R8),
  `tests/test_board.py` (R7), `tests/test_factory_docs.py` (R9's new test), the golden prompts
  `tests/prompts/{direct,review-directed,arbitrate-directed,approve-directed}.txt` (regenerated).
- `.sdlc/work/497-clarified-directions/checks.md` (new): R10, R11, R12.

Reused, not re-derived: `_write_row()` for the person's row, `_instruction_text()` for the new
instruction file, `_remove_read()`, `_agent_refusal()`. The finding's indented run is walked as `ledger_risk()`
walks it, except that a blank line ends it (round 1's review): `isspace()` would read a blank
line as indented and put the sub-line past the gap, before the next entry.

## Work order

1. **`tell --clarified` for a direction** (R1, R3): the test, then `TELL_FROM_FILE`, the checks
   and the two-line write; the refusal cases parametrized.
2. **`tell --clarified` for a finding** (R2): the sub-line last in the line's indented run.
3. **Mid-session** (R4): a stand-in builder session during which `tell --clarified` runs.
4. **No ledger reader sees the sub-line** (R5): a test only, through both modules; code changes
   only if a reader differs.
5. **`instruct --clarified`** (R6): the from-file, the row key, the refusals, the CLI flag.
6. **The readers carry `clarified_from`** (R7): both copies, `--list`, `sdlc.instructions()`, the
   pin case, status and board assertions.
7. **`status` prints it** (R8).
8. **The prompts** (R9): the parts, regenerated goldens, the new test.
9. **The skill, orienting, builder.md and the docs** (R10–R12), with `checks.md`.

## Tests

- R1: `test_tell_records_a_clarified_direction_with_the_persons_words`.
- R2: `test_tell_answers_a_finding_with_a_clarified_text`.
- R3: `test_tell_refuses_a_clarified_write_it_cannot_record`, parametrized.
- R4: `test_a_clarified_tell_mid_session_is_the_persons_write`.
- R5: `test_a_clarified_sub_line_is_read_by_no_ledger_reader`.
- R6: `test_instruct_records_a_clarified_line_with_the_persons_words`, new cases in
  `test_instruct_refuses_and_writes_nothing`.
- R7: a new `INSTRUCTION_TEXTS` case for `test_the_instruction_readers_are_the_factorys`, and
  assertions in `test_status_lists_the_open_instructions` and
  `test_the_state_lists_the_persons_open_instructions`.
- R8: `test_status_shows_a_clarified_instructions_own_words`.
- R9: the four golden prompts and `test_the_direction_part_names_a_clarified_line`.
- R10–R12: `checks.md` sections.

## Rollback

`git revert` undoes it all. Nothing is written outside the repo by the change itself. A
`decisions.md` that gained a `CLARIFIED FROM:` sub-line, or a supervisor-ledger row with
`clarified_from`, still reads under the reverted code: no reader matches the sub-line, and the old
`read_instructions()` ignores an extra key.
