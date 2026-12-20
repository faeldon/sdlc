---
id: 491
slug: machine-module
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 491 — Move the factory's machine slot and admission code into its own module · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. The machine code lives in `plugins/factory/scripts/machine_pool.py`.** Every function in `MACHINE_NAMES` is defined there and not in `factory.py`. `MACHINE_NAMES` is a new set in `tests/test_modules.py` holding the 55 functions listed under Design, *What moves*. `test_the_named_code_lives_in_its_module[machine_pool]` and `test_the_machine_pool_lives_in_machine_pool` fail if one is missing from the module or still in the script.
2. **R2. The neighbours that serve more than the pool stay in `factory.py`.** These stay defined there and are not defined in the module: `_slot_dir`, `_try_lock`, `_unlock`, `_write_atomic`, `_record_write`, `_ticket_alive`, `_busy`, `SlotWaitExpired`, `MemoryWaitExpired`, `agent_hold`, `command_hold`, `command_slots`, `_agent_reading`, `accept_share`, `cmd_urgent`, `child_env`, `_run_check` and `autopilot_running`. They are a new set, `MACHINE_STAYS`. `test_the_machine_pools_neighbours_stay_in_factory` fails if one moves. `gate_dependents` leaves `HOLD_STAYS` for `MACHINE_NAMES`, and `test_the_hold_command_stays_a_factory_command` still fails if `holding.py` defines it.
3. **R3. The module keeps no constant and no name of the script's.** Its one top-level assignment is `factory = None`; `test_machine_pool_defines_no_constant` fails on any other. No top-level name is defined in both `factory.py` and the module; `test_no_name_is_defined_in_factory_and_machine_pool` fails on a leftover copy, which a test's stand-in would reach while the real callers kept using the other.
4. **R4. The line holds both ways.** A function moves when it is in `MACHINE_NAMES` or only the module calls it. `PAIRS` gets a `machine_pool` row, and every other factory row's sibling list names `machine_pool.py`. `test_the_line_between_script_and_module_holds[machine_pool]` fails on either of these:
   - `factory.py` calls one of the module's functions that `MACHINE_NAMES` doesn't name.
   - `factory.py` keeps a function that only the module calls.
5. **R5. Loaded by path, bound live, inert while loading.** `factory.py` loads the module once with `spec_from_file_location` and binds `machine_pool.factory` to `_Names(globals())`. Nothing the module evaluates at load reads `factory`. The `[machine_pool]` cases of these tests fail otherwise: `test_the_modules_are_loaded_by_path`, `test_the_modules_are_bound_live` and `test_the_modules_read_nothing_while_loading`.
6. **R6. Every copy core keeps stays pinned.**
   - **Constant names.** `test_the_machine_records_names_stay_pinned` fails if any of these drops out of the names `test_every_shared_name_is_the_factorys` compares (`factory_records.py`'s and `factory.py`'s shared globals): `BUSY_NAME`, `BUSY_GLOB`, `TICKET_NAME`, `TICKET_LOCK`, `TICKET_GLOB`, `URGENT_FILE`, `URGENT_AFTER`, `QUEUE_LEVELS`, `TICKET_KINDS`, `TICKET_CAUSES`, `GATE_SHARE`, `STEP_KINDS`, `HOLD_NAME`, `HOLD_LOCK`, `HOLD_GLOB`, `MACHINE_READING`, `MACHINE_WAITS`, `MACHINE_USE`, `ADMISSIONS`.
   - **Function copies.** The pins compare core's copy with `factory.machine_pool.<name>`, and still pass. They are `test_the_machine_copies_are_the_factorys`, `test_the_memory_copies_are_the_factorys`, `test_the_share_copies_are_the_factorys` and `test_the_hold_copies_are_the_factorys` (`tests/test_hand_gate.py`), `test_the_queue_copies_are_the_factorys` (`tests/test_gate_queue.py`), and `test_the_weight_copies_are_the_factorys` and `test_no_slot_function_takes_gate_jobs` (`tests/test_machine.py`).
7. **R7. The Windows checks read the module.** `tests/test_windows.py`'s `SCRIPTS` names `machine_pool.py`. A new `test_every_factory_script_is_checked_for_windows` fails while any `plugins/factory/scripts/*.py` is missing from `SCRIPTS`, so the encoding and top-level-import checks can't skip a split-out file without a word.
8. **R8. The retrospective's heat indicator reads the module.** `.sdlc/function-heat.py`'s `FILES` names `machine_pool.py`. `test_heat_reads_every_factory_module` fails without it. `test_this_repos_rows_stay_under_the_evidence_limit` still passes; Design covers what happens if it doesn't.
9. **R9. The suite's other lists of factory files classify it.**
   - `tests/round_gate.py`'s `UNTRIGGERED` names `plugins/factory/scripts/machine_pool.py` ("tested by test_machine.py and test_gate_queue.py"). `test_round_gate.py`'s load scan fails on a load in neither list, whether or not `test_land.py` and `test_train.py` reach the module.
   - `tests/test_git_reads.py`'s `NO_REF_MOVES` keys `memory_pressure`, `memory_figures` and `process_list` under `machine_pool.py`. Its process-starter test fails on a function that starts a process and isn't classified.
10. **R10. The module's docstring states the machine's rules.** `test_the_machine_pool_docstring_holds_the_rules` fails while the docstring lacks any of these: `[machine] slots`, `step_weight()`, `fit_weight()`, `MACHINE_HISTORY`, `queue_order()`, `take_plan()`, `URGENT_AFTER`, `HOLD_NAME`, `MACHINE_READING`, `memory_pressure()`, `cpu_reading()`, `outside_pressure()`, `SDLC_CPUS`, `factory_records.py`, `tests/test_modules.py`, `live view`.
11. **R11. The docs point to the module and leave its rules there.** `AGENTS.md` and `plugins/factory/README.md` each name `machine_pool.py`. Of the functions it defines, they name only the eight they name today: `machine_slots()`, `step_weight()`, `measured_cores()`, `queue_order()`, `take_plan()`, `outside_pressure()`, `_note_cause()` and `_take_hold()` (the last two are `AGENTS.md`'s names for core's copies). `test_the_docs_point_to_the_machine_pool_module` fails otherwise.
12. **R12. No doc still says the code is in `factory.py`.**
   - `plugins/factory/MACHINE.md` names `plugins/factory/scripts/machine_pool.py` where it says where `machine_slots()` lives, and no longer says `plugins/factory/scripts/factory.py`.
   - No docstring in `scripts/sdlc.py` or `scripts/factory_records.py` calls a function the module defines "`factory.py`'s".
   - Check: `checks.md`, *The docs name where the machine code lives*, two greps that exit 0 while both hold.
13. **R13. The move is a move.** The base is `HEAD` while `factory.py` has uncommitted edits, and `HEAD~1` (the commit before the change's own) once it is committed. Docstrings are dropped on both sides, and three rewrites normalise the new side:
   - `machine_pool.X` becomes `X` in `factory.py`.
   - `factory.X` becomes `X` in the module.
   - `factory.machine_pool` becomes `factory` in `landing.py`.

   Then each top-level function and class of the new `factory.py` and the module together parses to the same AST as in the base `factory.py`, `_load_machine_pool()` alone excepted. The new `factory.py`'s other top-level statements equal the base's, but for `machine_pool = _load_machine_pool()`. `landing.py` equals the base's, and `autopilot.py` is unchanged byte for byte. Check: `checks.md`, *The move changes no code*.
14. **R14. The tests changed only how they reach a moved name.** Every `tests/*.py` but the six files that hold the module's line parses to the same AST as its base once two things are done: every `factory.machine_pool` is rewritten to `factory`, and docstrings are dropped. The six are `test_modules.py`, `test_windows.py`, `test_git_reads.py`, `round_gate.py`, `test_round_gate.py` and `test_function_heat.py`, named in the section itself. Check: `checks.md`, *The tests changed only their reach*.
15. **R15. Nothing behaves differently.** `./check.sh` passes, and no test is deleted or skipped beyond those R14 lets change.

## Design

### Assumptions, checked in the code

- `machine_slots()` (`factory.py:7226`) is the one admission path. It is reached from `factory.py` by `cmd_check` (8179), `_gate_step` (8307), `agent_hold` (11160), `command_hold` (11210), `agent` (12370) and `cmd_accept` (13186), and from `landing.py` by `cmd_precheck` (2116). `autopilot.py`, `parking.py`, `holding.py`, `run_state.py` and `evidence.py` call no machine function. They reach only `_slot_dir`, `_try_lock`, `_unlock` and `_write_atomic`, which stay.
- **Why not `machine.py`.** The word `machine` is already a local or parameter (the budget dict) in about 20 places in `factory.py`, including `agent_hold(root, machine: dict, …)` (11144), `accept_share(machine)` (13208) and `cmd_command_run` (11248). A module bound as `machine` would be shadowed in exactly the functions that call it: `machine.step_weight(...)` would be a dict's attribute.
- **Why the binding must match the file name.** `test_round_gate.py`'s `loads()` maps `factory.<attr>` to `<attr>.py`. A binding that differs from the file's name would hide its loads from that scan without a word. Hence `machine_pool.py`, bound as `machine_pool` (see the questions).
- **The tests' stand-ins fail loudly.** The 146 `monkeypatch.setattr(factory, "...")` calls in `tests/test_machine.py`, and those in the other files, all use the default `raising=True`. A stand-in still aimed at `factory.<moved name>` raises `AttributeError` rather than missing its target without a word.
- **ruff catches a bare name the move leaves undefined.** Ruff's `F` rules are selected (`pyproject.toml`), so F821 fails the gate on any bare name in the module that resolves to nothing. That includes a branch no test runs, such as the `win32` reading.

### What moves

These 55 functions, as they are, into `machine_pool.py`:

- **The budget and weights.** `_machine`, `machine_of`, `step_weight`.
- **The queue and slots.** `read_ticket`, `read_urgent`, `queue_order`, `gate_turns`, `slot_range`, `slot_pick`, `take_plan`, `gate_dependents`, `_take_ticket`, `_drop_ticket`, `_drop_pair`, `_live_tickets`, `gate_queue_at`, `_take_place`, `_slots_text`, `_use_text`, `_place_line`, `machine_slots`.
- **The holds and records.** `_whole`, `read_hold`, `_note_cause`, `_note_ticket`, `_take_hold`, `_clear_dead_holds`, `_append_wait`, `_children_usage`, `_use_start`, `_use_end`, `_append_history`, `_history_rows`.
- **The fit.** `usable_cores`, `machine_share`, `held_weight`, `_row_cores`, `measured_cores`, `fit_weight`, `_read_cpu`, `_cpu_busy`, `_waiting_cores`.
- **The readings.** `_read_memory`, `_short_of_memory`, `pressure_of`, `memory_pressure`, `figures_of`, `memory_figures`, `processes_of`, `memory_split`, `outside_pressure`, `process_list`, `_factory_roots`, `cpu_of`, `cpu_reading`.

### How the module is shaped

The module follows `holding.py`'s pattern:

- It starts with `from __future__ import annotations`, its own standard-library imports and `factory = None`.
- Every name it shares with the script is read as `factory.<name>` when it runs. That covers the constants, `_READING`, `_LAST_READING`, `_COMMON_DIRS`, the two exception classes, `_utc_now`, `_git_forget`, `depends_ids`, `factory.holding.held` and the rest. So `monkeypatch.setattr(factory, "SLOT_WAIT", …)` and `setattr(factory, "_record_write", …)` reach it as they do today.
- Its own functions call each other by bare name, so a stand-in set on `factory.machine_pool` reaches them.
- Platform modules (`resource`, `ctypes`) stay imported inside the functions that use them.

In `factory.py`:

- **The loader.** `_load_machine_pool()` sits beside `_load_parking()` and `_load_holding()` and is built the same way, `_memo_commands` included.
- **Call sites.** Each call from code that stays reads `machine_pool.<name>`. For example, `_load_config`'s `machine_pool._machine(root)`, and `agent_hold`'s `machine_pool.step_weight` and `machine_pool.machine_slots`.
- **Section header.** The machine section keeps every constant and its comment where it is. Its header says: "The code is `machine_pool.py`'s, its docstring the rules; its constants stay here, for the pins."
- **`_Names` docstring.** It names the new module.
- **The autopilot block.** The run lock and loop-marker block that sits inside the machine section (7083–7150) is not machine code and stays where it is.

### What stays, and why

This answers the intent's open questions from the code.

- **The git common dir's lock and write primitives.** These are `_slot_dir`, `_try_lock`, `_unlock`, `_write_atomic`, `_record_write` and `_ticket_alive`.
  - The records ledger, the supervisor ledger (9013, 9032), `CLAUDE_SEEN` (10731, 10990), the busy locks (7054, 12693), and `autopilot.py`'s and `landing.py`'s run locks all use them.
- **The busy locks.** `_busy()` and `BUSY_*` stay. They are the stall reading (435) that `run_command` (15601) and `status` share, not admission. `_factory_roots()` moves and reads `factory.BUSY_GLOB`.
- **`SlotWaitExpired` and `MemoryWaitExpired`.** `landing.py:2122` catches `factory.SlotWaitExpired`, and so do `gate`, `check`, `agent`, `command-run` and `accept`.
- **`command_slots()` and the rest of the per-command code.** This covers `command_hold`, `agent_hold`, `command-run`, `command-timeout`, the prefix and the Bash-rule checks. They decide how an agent's session is set up: the mode, the `claude` version, the settings files and their Bash rules. They reach the pool only through `machine_slots()`.
- **`child_env()` and `_run_check()`.** These are the one place host commands get their environment and the one place a check runs.
- **`cmd_urgent`, `accept_share` and `_agent_reading`.** They are a command and its callers' helpers.
- **One module, not two.** The memory and CPU readings go in the same module as the slots. `machine_slots()` reads them inside its wait loop (`_read_memory`, `_short_of_memory`, `_read_cpu`, `_cpu_busy`). Two modules would each have to call into the other, through two bindings.

### `landing.py`'s one edit

`cmd_precheck`'s `factory.machine_slots(` becomes `factory.machine_pool.machine_slots(`. That is the only edit to a `[review] sensitive` path, so the change gets the full review. `autopilot.py` is not edited.

### The tests

Wherever a test reaches a moved name, `factory.<name>` becomes `factory.machine_pool.<name>`, `monkeypatch.setattr(factory, "<moved>")` included. That covers `tests/test_machine.py`, `test_gate_queue.py`, `test_hand_gate.py`, `test_factory_gate.py`, `test_factory_park.py`, `test_unrun.py`, the helpers and the rest. No assertion changes (R14). `tests/test_modules.py` gets:

- `MACHINE_PY`, `MACHINE_NAMES` and `MACHINE_STAYS`;
- the `PAIRS` row and the sibling lists;
- the parametrized cases;
- the new tests R1–R3, R6, R10 and R11 name.

### The heat indicator's limit

`.sdlc/function-heat.py` prints `TOP` = 11 functions per file. If `test_this_repos_rows_stay_under_the_evidence_limit` fails once the module is a tenth file, `TOP` drops to the largest value that passes. The build's report says so, since the retrospective's rows then compare a shorter top.

### Boundaries

- **Always:** move each function's body as it is, and read every shared name as `factory.<name>` when it runs.
- **Ask first:**
  - any edit to `landing.py` beyond the one call;
  - any edit to `autopilot.py`;
  - moving a constant;
  - changing a test's assertion;
  - porting another open change's edit to the moved code.
- **Never:**
  - change a weight, an order, a message or a record;
  - rename a function;
  - edit `scripts/sdlc.py`'s or `scripts/factory_records.py`'s code (only the docstrings R12 names);
  - add a feature the intent didn't ask for.

## Contracts touched

- **Modules loaded by path, never imported (`AGENTS.md`).** The module is loaded with `spec_from_file_location` and bound to a live view of `factory.py`'s globals, with no `__file__`, script block or `__main__` (R5). The factory still never imports `sdlc.py`, and neither does the module.
- **The line between a script and its module (`tests/test_modules.py`).** It is extended, not changed (R1–R4). `HOLD_STAYS` loses `gate_dependents`, which has moved to the machine's side of the line, not into `holding.py`, which still may not take it.
- **Core's copies pinned by tests.** Every constant stays in `factory.py`, so the `vars()`-based pin still compares each one, and a new test fails if one drops out (R6). Function pins now compare against `factory.machine_pool`.
- **The scripts run on Windows.** Platform modules stay imported inside functions. Every `subprocess.run` keeps `encoding="utf-8"` and `errors="replace"`, and the Windows checks now read the module (R7).
- **`[review] sensitive`.** `landing.py` gets one edit (Design), so the change takes the deep review. `autopilot.py` is untouched.
- **The map in `AGENTS.md`.** It changes only where it would stop being true. The factory paragraph names `machine_pool.py` beside `parking.py` and `holding.py`, and leaves the rules to its docstring (R11).
- **Nothing about a project or a workspace.** The module's docstring and the new tests use neutral words. `tests/test_nothing_local.py` covers them.

No invariant needs to change.

## Alternatives rejected

- **Name the module `machine.py`, bound as `machine`.** The budget's local and parameter name `machine` would shadow it in the very functions that call it. Renaming about 20 locals isn't a move.
- **Keep `machine.py` but bind it under another name.** `test_round_gate.py` finds a module by the attribute's name, so its loads would go unseen.
- **Move the constants with the code.** They would drop silently out of `test_every_shared_name_is_the_factorys`, which compares `factory.py`'s globals. About 60 stand-ins of `SLOT_WAIT`, `MEMORY_POLL` and `CPU_POLL` would need moving too, as would `sdlc.py`'s hand-gate pins. `parking.py`, `holding.py` and `run_state.py` all keep their constants in the script for this reason.
- **Two modules, slots and readings.** The wait loop reads both, so each module would call into the other through two bindings, for about 350 lines.
- **Move `command_slots()` and the per-command code.** It is the agent's session setup and only uses the pool. It would drag the settings and Bash-rule code into the module.
- **Move the lock primitives, `_busy()` or the exception classes.** They serve the ledgers, the run locks, the stall reading and `landing.py`. Moving them means edits to sensitive paths, or names reached across two modules.
- **Keep a forwarding `machine_slots` in `factory.py` to spare `landing.py`'s edit.** A name defined twice lets a stand-in reach one copy while the callers use the other, which R3 exists to stop.
- **The subtraction: remove or simplify code instead.** Every part is in use: the gate queue, the board's machine strip, `status`'s `Machine` line, the per-command slots and the fit admission. Simplifying any rule (the fit, the memory and CPU distinction) is a behaviour change, out of this change's scope.

## Verification

- `./check.sh`: ruff and the format check are clean, pytest passes with no failures, and `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q tests/test_modules.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -n auto --dist worksteal`: all pass. The `[machine_pool]` cases show in `-v`.
- `uv run --group dev pytest -q -m portable`: what CI's Windows job runs, all pass.
- `uv run --group dev pytest --collect-only -q | tail -1`: the base's count plus the new tests. Lower means a test was lost.
- `wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py`: `factory.py` about 1,200 lines shorter (near 14,400) and the module near 1,250.
- `factory.py precheck`, then the landing's `accept`: the `checks.md` sections for R12–R14 each exit 0.
- **The person's:**
  - CI's Windows job is green on the pushed tip.
  - Optionally, with the change landed, watch one real factory gate. `sdlc.py board`'s Machine strip and `status`'s `Machine` line should show its slots and hold as before.

