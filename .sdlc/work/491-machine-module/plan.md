---
id: 491
slug: machine-module
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 491 — Move the factory's machine slot and admission code into its own module · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/machine_pool.py` (new): the 55 functions of the spec's *What moves*,
  in their order in `factory.py`, each with the comment lines directly above it; its own stdlib
  imports (`json`, `os`, `re`, `subprocess`, `sys`, `time`, `contextmanager`, `suppress`, `Path`)
  and `factory = None`; a docstring stating the machine's rules (R10).
- `plugins/factory/scripts/factory.py`: the 55 functions removed; each call from code that stays
  (`_load_config`, `cmd_check`, `_gate_step`, `_claude`, `agent_hold`, `_agent_reading`,
  `command_hold`, `cmd_command_run`, `cmd_agent`, `cmd_accept`, `accept_share`) reads
  `machine_pool.<name>`; `_load_machine_pool()` and `machine_pool = …` beside `_load_holding()`;
  the machine section's header and `_Names`' docstring name the module. Constants stay.
- `plugins/factory/scripts/landing.py`: `cmd_precheck`'s one call, `factory.machine_pool.machine_slots(`.
- `tests/test_modules.py`: `MACHINE_PY`, `MACHINE_NAMES`, `MACHINE_STAYS`, the `PAIRS` row and
  sibling lists, the parametrized cases, `gate_dependents` out of `HOLD_STAYS`, the new tests R1–R3,
  R6, R10, R11 name; the `read_hold`/`_whole` source pin reads `MACHINE_PY`.
- `tests/test_windows.py` (R7), `tests/round_gate.py` (R9), `tests/test_git_reads.py` (R9) and
  `.sdlc/function-heat.py` (R8; `test_heat_reads_every_factory_module` already existed).
- Every other test reaching a moved name: `factory.<moved>` → `factory.machine_pool.<moved>`,
  `setattr(factory, "<moved>"` → `setattr(factory.machine_pool, "<moved>"`, and a `mod`
  parametrized over `factory` where it calls moved names (`test_machine.py`, `test_gate_queue.py`,
  `test_hand_gate.py`, `test_factory_gate.py`, `test_factory_park.py`, `test_unrun.py`, `conftest.py`
  and the rest the run finds).
- Docs: `AGENTS.md`'s factory paragraph and `plugins/factory/README.md` name `machine_pool.py`
  (R11); `plugins/factory/MACHINE.md` names the module's path (R12); docstrings in `scripts/sdlc.py`
  and `scripts/factory_records.py` that call a moved function "`factory.py`'s" (R12).
- `.sdlc/work/491-machine-module/checks.md` (new) and its scripts `move_check.py`,
  `reach_check.py` (new): R12, R13 and R14's acceptance checks.

Reused rather than re-derived: `_load_holding()`'s shape and `_memo_commands()` for the loader;
`test_modules.py`'s `_tree`, `_defined`, `_functions`, `_reached`, `_load`, `_source_of`; the
landed-tip pin's `.replace("factory.", "")` for a pin of a function that now reads `factory.<name>`.

## Work order

1. **The module's line, red.** Add `MACHINE_PY`, `MACHINE_NAMES`, `MACHINE_STAYS`, the PAIRS row and
   the new tests to `tests/test_modules.py`; run them by name: they fail on the missing module.
2. **The move.** A throwaway script (outside the repo) cuts each of the 55 functions with the
   comment lines just above it, rewrites in its text every bare name that symtable resolves to a
   global of `factory.py` (not a moved function, a builtin or a stdlib import) as `factory.<name>`,
   writes them to the module in order, and in `factory.py` prefixes each staying reference to a
   moved name with `machine_pool.` (checked first: no moved function has a name both local and
   global, and no staying function has a local named as a moved one). Then the loader, the header
   and docstring edits by hand, `landing.py`'s call, `ruff format`. Run step 1's tests green.
3. **The tests' reach.** Rewrite each test's reach to moved names; run `test_machine.py`,
   `test_gate_queue.py`, `test_hand_gate.py` and the other files touched by name, fixing each
   reach the run shows.
4. **The lists.** R7, R8, R9: `SCRIPTS`, `FILES` (and `TOP` if the limit test fails), `UNTRIGGERED`,
   `NO_REF_MOVES`, each with its test first.
5. **The docs.** R10's docstring, R11, R12, with their tests and `checks.md`.
6. **The acceptance checks.** R13 and R14's scripts in the change folder, run against `HEAD`.

### As built

- `read_hold()` and `memory_pressure()` now read `factory.<name>` in the module, so the two pins
  comparing their source with core's copies compare it with that reach dropped
  (`test_modules.py`'s `_unbound()`, as `landed_tip()`'s pin already does; `test_hand_gate.py`'s
  memory pin also ignores line breaks, since one line of it had to be rewrapped). `read_hold()`'s
  docstring names `machine_pool.py` in both copies, so they still match.
- Five top-level definitions outside R14's six files reach the moved code in a way no rewrite of
  `factory.machine_pool` can show: `conftest.py`'s `no_memory_reading` (the module found at run
  time), `test_hand_gate.py`'s memory pin and its `WAIT_TURN` child (`mod.machine_pool`), and
  `test_gate_queue.py`'s `test_a_long_wait_counts_as_urgent` (`URGENT_AFTER` stays the
  script's) and `test_the_machine_doc_quotes_what_the_code_prints` (the message is in the
  module's file). `reach_check.py` names each in `EXEMPT`; the builder's decision raises it.
- `TOP` in `.sdlc/function-heat.py` dropped from 11 to 10: with a tenth file, 11 put the rows over
  `EVIDENCE_LIMIT`.
- Child scripts held in test strings that now run past 100 columns carry `# noqa: E501` after
  the string, so their text still normalises to the base's.

## Tests

- R1, R2, R3, R4, R5: `tests/test_modules.py`'s `[machine_pool]` cases and
  `test_the_machine_pool_lives_in_machine_pool`, `test_the_machine_pools_neighbours_stay_in_factory`,
  `test_machine_pool_defines_no_constant`, `test_no_name_is_defined_in_factory_and_machine_pool`,
  `test_the_hold_command_stays_a_factory_command`.
- R6: `test_the_machine_records_names_stay_pinned` (extended with the full list) and the copy pins
  in `test_hand_gate.py`, `test_gate_queue.py`, `test_machine.py`, now against `factory.machine_pool`.
- R7: `test_every_factory_script_is_checked_for_windows` and the `[machine_pool.py]` cases.
- R8: `test_heat_reads_every_factory_module`, `test_this_repos_rows_stay_under_the_evidence_limit`.
- R9: `test_round_gate.py`'s load scan, `test_git_reads.py`'s process-starter test.
- R10: `test_the_machine_pool_docstring_holds_the_rules`.
- R11: `test_the_docs_point_to_the_machine_pool_module`.
- R12, R13, R14: `checks.md`'s three sections (acceptance checks, not suite tests).
- R15: the gate (`./check.sh`), run by the factory.

## Rollback

`git revert` undoes all of it: the change writes no data, publishes nothing and renames nothing
outside the repo. A host runs the plugin's scripts from the installed version, so a revert reaches
it with the next release.
