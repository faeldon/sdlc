---
id: 560
slug: read-only-commands-hold-no-slot
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 560 — A read-only command an agent runs takes no machine slot · plan

> Written by the builder after reading the code the spec names.

## Files to change

- `plugins/factory/scripts/factory.py`, beside `command_hold()`:
  - `tool_command(script)` (new): the one command a Bash tool script `eval`s, or None.
  - `slot_free(script, root, cwd)` (new): whether that command is a slot-free read, with
    `SED_LINES_RE` (new) for `sed -n`'s script. Reuses `landing.read_only_command()`,
    `landing._simple_commands()` and `landing._path_refusal()`, copying none of them.
  - `cmd_command_run()`: after the log line, a slot-free read goes to `_run_unheld()`.
  - `command_audit()`: the note's words. Comments and docstrings the change makes false.
- `plugins/factory/scripts/machine_pool.py`, `scripts/run_records.py`: one docstring clause each
  that says every command takes a slot. No code.
- `tests/test_machine.py`: the new tests, and the audit note's words.
- `tests/test_train.py`: `ls src` among `READ_ONLY_REFUSALS`.
- `tests/test_modules.py`: `LANDING_NAMES` gains the three `landing.py` functions `slot_free()`
  calls. Its rule is that whatever `factory.py` calls lives there unless named, and the spec keeps
  the list in `landing.py`, unedited.
- Docs: `plugins/factory/README.md`, `plugins/factory/MACHINE.md`, `docs/REFERENCE.md`,
  `docs/FEATURES.md`.
- `.sdlc/work/560-…/checks.md` (new): R10.

`plugins/factory/scripts/landing.py` isn't touched.

## Work order

1. **The list's own reads run unheld** (R1, R2, R5, R6, R7): `tool_command()`, `slot_free()` over
   `read_only_command()` alone, the step in `cmd_command_run()`, the audit's note.
2. **Paths** (R4): the working directory inside the checkout, absolute paths inside it.
3. **`sed -n` and `ls`** (R3), and the guard that the acceptance list refuses both (R9).
4. **Docs and `checks.md`** (R10).

## Tests

In `tests/test_machine.py` unless named.

- R1: `test_a_slot_free_read_never_enters_the_pool` (a `machine_slots()` that raises),
  `test_a_slot_free_read_runs_with_the_agents_room_full` (slots held for real, memory short; no
  hold, ticket, row or history).
- R2: `test_a_listed_read_is_slot_free`, `test_a_call_off_the_list_holds_its_slot`.
- R3: `test_sed_by_line_number_and_ls_are_slot_free`, `test_any_other_sed_or_ls_holds_its_slot`.
- R4: `test_paths_are_judged_from_where_the_command_runs`,
  `test_a_read_from_outside_the_checkout_holds_its_slot`.
- R5: `test_a_script_that_cant_be_read_for_certain_holds_its_slot`,
  `test_a_comment_holds_its_slot`, `test_an_error_while_judging_holds_the_slot`, and the existing
  `test_the_captured_prefix_scripts_are_held`.
- R6: `test_a_slot_free_read_comes_through_as_the_bare_command`,
  `test_a_slot_free_reads_environment`.
- R7: `test_the_audit_counts_a_slot_free_read`, `test_an_unheld_command_turns_command_slots_off`.
- R8: the existing `command-run` tests, unchanged: each runs from outside its checkout or runs a
  command off the list.
- R9: `test_read_only_command` in `tests/test_train.py`.
- R10: `checks.md`.

## Rollback

`git revert` covers all of it. Nothing is written that outlives it: a `Close` commit made meanwhile
carries an `Sdlc-Use: command` line without the slot-free reads, which stays as it is.
