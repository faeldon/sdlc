---
id: 485
slug: supervisor-keeps-the-person-oriented
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 485 — The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions · plan

> Written by the builder after reading `factory.py`'s supervisor ledger (`read_instructions()`,
> `instruction_state()`, `open_instructions()`, `append_instruction()`, `cmd_instruct*()`,
> `cli_instruct`), core's copies (`factory_records.py`, `sdlc.instructions()`,
> `instruction_line()`), the board's band, the prompt tests and core's hook test.

## Files to change

- `plugins/factory/scripts/factory.py`: the ledger reader takes `rank`, `check` and `set` rows
  (`read_instructions()`, a new `_rank_ok()`); `instruction_state()` applies `set` rows (latest
  wins per field, an orphan ignored) and sorts ranked first (`_instruction_order()`), both new
  helpers copied and named in `test_modules.py`'s `RECORD_NAMES`; `open_instructions()`
  returns `rank` and `check`; `cmd_instruct(root, names, rank)` rewritten (no one-line limit,
  optional names, optional check file, no `--until`/`--points`); new `cmd_instruct_set()` and
  `cmd_instruct_hook()`; `cli_instruct` flags `--close --hook --list --set` (exclusive, not
  required) and `--names --rank`; `INSTRUCTION_CHECK_FILE`, `SESSION_PROMPTS` added;
  `POINT_RE` and `_point_refusal()` removed. `INSTRUCTION_UNTIL_RE` stays (old `lands:` rows).
- `scripts/factory_records.py`: the same reader and state changes, copied.
- `scripts/sdlc.py`: `instructions()` returns `rank` and `check`; `instruction_line()` prints R10's
  shape (several lines for a multi-line instruction).
- `scripts/board.html`: `instructionsBand()` built of `h()` spans, `#<rank>`, the words, each part
  only when present; a `white-space: pre-line` class for the words. `scripts/board.py`: docstring
  only (it already passes `sdlc.instructions()` through).
- `plugins/factory/hooks/hooks.json` (new): one `SessionStart` hook, matcher `compact`, running
  `factory.py instruct --hook`.
- `plugins/factory/prompts/orienting.md` (new): the prose R16–R28 name.
- `plugins/factory/skills/build/SKILL.md`: the queue paragraph names `prompts/orienting.md`;
  *Words about the queue* rewritten for the new `instruct` (words file, check file, `--rank`,
  `--set`, `--close`, `--list`).
- `plugins/factory/skills/land/SKILL.md`: Step 0's note names `rank` and `check`, drops `until` and
  `points`, and names `prompts/orienting.md` for the update after the train ends.
- `.sdlc/work/485-…/checks.md` (new): one section per R16–R29.
- Docs: `plugins/factory/README.md` (*Your instructions about the queue*, the prompts paragraph),
  `docs/REFERENCE.md` (*Your instructions*, the factory's *Instructions about the queue*),
  `docs/FEATURES.md` (the `instruct` entry), `AGENTS.md` (the factory paragraph's `instruct`
  clause, with the `compact` hook and `instruct --hook`).
- Tests: `tests/test_supervisor.py` (rewritten helpers; new R1–R5, R7, R8, R12 tests; pointer tests
  removed), `tests/test_modules.py` (`INSTRUCTION_TEXTS` extended), `tests/test_status.py` (R8,
  R10), `tests/test_board.py` (R8, R11), `tests/test_prompts.py` (R14), `tests/test_skills.py`
  (R13).

## Work order

1. **The ledger's reading** (R2's types, R7, R8, R9): `read_instructions()` and
   `instruction_state()` in `factory.py`, then the copy in `factory_records.py`;
   `INSTRUCTION_TEXTS` extended first so the pin fails red, then `test_an_old_ledger_reads_unranked`
   and `test_list_puts_ranked_lines_first` (the latter via direct rows until slice 2).
2. **Writing a line** (R1–R4, R6, R15): `cmd_instruct()` and `cli_instruct`, the test helpers moved
   to the new signature; the tests that used `--until`/`--points` to write old rows now write
   those rows directly, their assertions unchanged.
3. **`--set`** (R5): `cmd_instruct_set()`. As `--close` does, the agent's-session refusal is
   decided before the lock; so are a bad rank and nothing to set, which don't depend on the
   ledger; a line that isn't there or is closed is decided under the lock, through `refuse`.
   Each writes nothing.
4. **`--hook` and its hooks file** (R12, R13): `cmd_instruct_hook()`, `plugins/factory/hooks/
   hooks.json`, the test of each.
5. **Status and the board** (R8, R10, R11): `sdlc.instructions()`, `instruction_line()`,
   `instructionsBand()`.
6. **The prompt** (R14, R16–R28, R30, added by D2): `SESSION_PROMPTS`, the prompts test, `orienting.md`, then
   `checks.md`.
7. **Skills and docs** (R29): the two skills, README, REFERENCE, FEATURES, AGENTS.md, then the
   *docs* check.

## Tests

- R1: `test_supervisor.py::test_instruct_takes_words_of_any_length_with_no_names`.
- R2: `test_a_new_line_reads_under_the_old_keys`.
- R3: `test_instruct_refuses_and_writes_nothing` (no file, empty, bad rank ×n, bad name, agent).
- R4: `test_instruct_keeps_the_how_to_check_words_as_given`.
- R5: `test_set_reranks_and_never_rewrites`.
- R6: `test_no_flag_takes_the_persons_words`.
- R7: `test_a_line_closes_when_its_change_lands` (its old rows now written directly),
  `test_an_old_ledger_reads_unranked`, `tests/test_status.py` unchanged tests.
- R8: `test_list_puts_ranked_lines_first`, `test_status.py::test_status_lists_ranked_lines_first`,
  `test_board.py::test_the_state_lists_ranked_instructions_first`.
- R9: `test_modules.py::test_the_instruction_readers_are_the_factorys` with the extended texts.
- R10: `test_status.py::test_status_prints_rank_words_and_check`.
- R11: `test_board.py::test_the_state_lists_ranked_instructions_first` (band source).
- R12: `test_the_hook_points_back_and_is_silent_in_an_agents_session` (in-process `main()`, inside
  a repo with no ledger, with open lines and a garbled row, with the ledger a folder, outside git,
  and in an agent's session; the git common dir's files compared before and after).
- R9 for `factory.py` alone, beside the pin: `test_set_rows_apply_and_bad_ones_are_problems`.
- `cli_instruct` refuses `--names`/`--rank` with `--close`, `--list` or `--hook`, and `--names`
  with `--set`, as the spec's Design says.
- R13: `test_skills.py::test_the_factory_has_one_hook_after_a_summary`; `claude plugin validate
  --strict plugins/factory` in `./check.sh`.
- R14: `test_prompts.py::test_every_prompt_part_is_rendered`'s stems assertion.
- R15: `test_a_line_changes_nothing_start_decides` (extended), `test_start_names_the_lines_…`.
- R16–R30: `checks.md`, one section each, `test -f` and `grep` only; R30's is *One change or
  several*, its section placed just before *Landing now or waiting*.

## Rollback

`git revert` undoes the code, the prompt and the hook. It does not undo rows written to the
supervisor ledger (`sdlc-factory-supervisor.jsonl` in the git common dir) after it lands: `set`
rows and lines carrying `rank`/`check` are read by the old reader as one problem a `set` row and
as plain lines otherwise, so nothing breaks; to clear the problems, delete the `set` rows from that
file by hand (`grep -v '"kind": "set"'` into a copy, then move it back). A multi-line line written
by the new `instruct` still reads under the old reader (it never checked for newlines).
