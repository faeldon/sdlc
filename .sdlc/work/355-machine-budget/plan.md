---
id: 355
slug: machine-budget
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 355 — One machine budget for the factory instead of separate contention knobs · plan

> Written by the builder after reading the code: what changes, in which order, and which test
> proves each requirement.

## Files to change

- `plugins/factory/scripts/factory.py`: `DEFAULTS["machine"]`; `usable_cores()` (out of
  `cpu_share()`), `machine_of()`, `_machine()` (base branch's `[machine]` and `gate_jobs`, with the
  warnings), `step_weight()`, `slot_range()`, `take_plan()` (pure: which free slots a ticket takes,
  given the queue); `read_ticket()` and `_take_ticket()` gain `kind` and `weight`; `gate_slot()`
  becomes `machine_slots(root, machine, change, kind, level, held)`; `cpu_share()` becomes
  `machine_share(weight, slots)`; `child_env(cpus)` strips `SDLC_MACHINE_HELD`; call sites in
  `cmd_check()` (reads `SDLC_MACHINE_HELD`), `_gate_step()`, `cmd_accept()`, `cmd_agent()`,
  `cmd_autopilot_agent()`, `cmd_seed_spec()`; `_claude()` takes the weight held; `_sdlc()` takes
  `cpus`; `_accept_attempt()` passes the share.
- `plugins/factory/scripts/landing.py`: `cmd_precheck()` holds an `accept` weight around its run,
  `since` stamped after the hold.
- `scripts/factory_records.py`: copies of `read_ticket()` (kind, weight), `step_weight()`,
  `slot_range()`, `take_plan()`, `MACHINE_HELD`.
- `scripts/sdlc.py`: `_gate_jobs_at()` → `_machine_at()`; `cpu_share()` → `usable_cores()` and
  `machine_share()`; `_take_ticket()` writes kind and weight; `_take_place()` → the plan through
  `factory_records.take_plan()`; `_hand_slot()` takes a gate's weight; `gate_queue()` adds
  `kind`, `weight`; `status`'s `Gate queue` rows name the kind.
- `scripts/board.html`: `gateQueue()` shows each row's kind.
- `plugins/factory/agents/*.md` with `Bash`: one plain-words line on `SDLC_CPUS` and `check`.
- `plugins/factory/README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`: the docs.
- `.sdlc/factory.toml`: drop `gate_jobs = 1`, comment updated. `.sdlc/deprecations.toml`: the
  `gate-jobs` shim, `remove_in = "1.16.0"` (round 4, D4's answer "a later minor": this change
  ships in 1.15.0, so 1.16.0 is the first minor after a release that warns).
- Tests: `tests/test_machine.py` (new) for R1–R11 and R13's new behaviour;
  `tests/test_gate_queue.py`, `tests/test_hand_gate.py`, `tests/test_factory_gate.py`,
  `tests/test_factory_park.py`, `tests/test_factory_agent.py`, `tests/test_autopilot.py`,
  `tests/test_modules.py`, `tests/test_train.py`, `tests/test_board.py` move to the new names.
- `.sdlc/work/355-machine-budget/checks.md` (new): *The docs name the machine budget* (R16).

## Work order

1. **Config and weights** (R1, R2 config half, R3). `usable_cores()`, `machine_of()`,
   `_machine()`, `step_weight()`, `slot_range()`; `load_config()` puts `cfg["machine"]` beside
   `cfg["gate_jobs"]`; the deprecation warning and shim entry.
2. **The pool** (R5, R6, R10, R13, R2's bound, R4 and R8 for `gate`/`check`, R11 for them).
   Ticket fields; `take_plan()`; `machine_slots()` replacing `gate_slot()`; `_gate_step()` and
   `cmd_check()` move to it; `machine_share()`; `child_env(cpus)`.
3. **Agents** (R4, R7, R8, R9, R11 for agents). Hold in `cmd_agent()` before `shots()` and
   `record_closes()` (the resume refusal moved ahead of the shots), released when the session
   ends; `_claude()` gives `SDLC_MACHINE_HELD`; `cmd_check()` subtracts it. Autopilot's and the
   seed's spec sessions hold the same way.
4. **Accept and precheck** (R4, R8, R9, R11). Hold at `land` in `cmd_accept()` before
   `_record_land()`; at `normal` in `cmd_precheck()` before `since`; share through `_sdlc()`.
5. **Core** (R13 copies, R14, R15). `sdlc.py`'s copies, hand gate, `gate_queue()`, status,
   board.
6. **Agents' words and docs** (R12, R16).

How slots are taken: a pool of `slots` lock files (the same names). A gate holds one of the first
`gate_jobs` slots, its turn, and the rest of its weight from any slot, so `gate_jobs` gates fit and
one more never does (R2); an accept any slot; an agent only the top `slots − gate_weight + 1` (R6). Each poll the waiter locks every
free slot, `take_plan()` walks the live tickets ahead in `queue_order()`, each claiming from the
free slots it may take up to its weight (one that may take none claims nothing: R5's "one that
couldn't start"), then takes its own weight from what is left, by preference (gates and accepts
low slots first, agents high), and lets the rest go. A nested check (`held > 0`) counts only the
tickets ahead whose whole weight fits now, so it never deadlocks behind a gate waiting for the
agent that runs it (raised as a default below).

As built, where it departs from the above:

- `_claude()` keeps its `(argv, cwd)` signature, which three dozen test stand-ins share: the weight
  an agent session holds is set by `agent_hold()` in `AGENT_HOLD` for the hold's block, and
  `_claude()` reads it for `SDLC_CPUS` and `SDLC_MACHINE_HELD`.
- `cpu_share()` is gone, replaced by `usable_cores()` and `machine_share()`; `child_env()` takes
  the share itself (`cpus`), not `jobs`.
- In `cmd_agent()` the resume refusal moved ahead of the hold, and the UI check of `[ui]` stays
  ahead of it, so only the screenshots and what follows run under the hold.
- Round 1: a gate no longer locks only `[0, gate_jobs × gate_weight)`, which let one agent left on
  the lowest slot of its room hold a gate back with the pool nearly free. Each gate holds one of the
  first `gate_jobs` slots, its turn (`gate_turns()`), and takes the rest of its weight from any
  slot, non-turn slots first (`slot_pick()`), so `gate_jobs` still bounds the gates at once and a
  gate or an accept may lock any slot, as the spec's Design says. A gate with no turn free claims
  nothing ahead of others. An agent's waiting line names its own room's use before the pool's.
  New tests: `test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back`,
  `test_gate_jobs_gates_fit_and_one_more_waits`; for the review's test gaps,
  `test_sessions_outside_a_change_wait_for_their_weight` and `..._are_told_their_share` (autopilot's
  planner, a seed's spec-writer), `test_a_ui_review_holds_two_slots_before_its_screenshots`,
  `test_an_agent_past_the_wait_leaves_the_folder_as_it_was` over build, land-review and mend,
  `test_an_agent_past_a_memory_wait_names_the_memory`,
  `test_a_check_inside_an_agent_starts_past_a_gate_that_cannot`,
  `test_the_acceptance_checks_are_told_their_share`, `test_each_heavy_step_asks_its_level`; and an
  autouse `no_machine_hold` fixture in `tests/conftest.py`.
- Round 2: a step behind the head reads memory only while `slot_pick()` gives it something of
  what is free, not while any slot of its range is free: with the whole pool a gate's range, a
  second gate with no turn free would otherwise wait, and park, on memory. The same in the hand
  gate's `_hand_slot()`. Tests: `test_a_gate_with_no_turn_free_never_reads_memory` (both copies),
  and a turnless gate ahead letting an agent and an accept start.
- `tests/test_round_tests.py`'s `_resolve_trunk` cap rose from 38 to 39: the selector picks
  `tests/test_machine.py` because it calls `factory.cmd_gate`/`cmd_accept`, names `sdlc.py`
  defines too. `tests/test_train.py`'s together-test now sets a pool of 24, since five landing
  reviewers no longer fit a 10-core machine's default agents' room of 4.

## Tests

- R1: `test_machine_slots_default_to_the_usable_cores`, `test_machine_slots_are_read_from_the_base_branch`, `test_a_bad_machine_slots_warns_and_keeps_the_default` (test_machine.py).
- R2: `test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_has_a_deprecation_entry` (which also pins D4: `remove_in` a minor of the current major, past the current version).
- R3: `test_step_weights_are_the_plugins`.
- R4: `test_each_kind_of_step_waits_for_its_weight` (parametrized: gate, check, accept, precheck, agent).
- R5: `test_a_heavy_step_is_not_starved_by_light_ones`, `test_a_step_does_not_wait_behind_one_that_cannot_start`; `test_a_freed_slot_goes_to_the_landing_first` still passes.
- R6: `test_agents_never_fill_the_room_a_check_needs`.
- R7: `test_a_check_inside_an_agent_counts_the_agents_hold`, `test_no_host_command_sees_the_agents_hold`.
- R8: `test_an_agent_past_the_wait_leaves_the_folder_as_it_was`, `test_an_accept_past_the_wait_records_nothing`; the park tests still pass.
- R9: `test_an_agents_wait_is_not_in_its_time`, `test_a_prechecks_wait_is_not_in_its_ready_wait`.
- R10: `test_memory_pressure_holds_every_kind` (parametrized).
- R11: `test_each_step_is_told_its_share`, `test_the_share_copies_are_the_factorys`.
- R12: `test_agents_that_run_commands_are_asked_to_keep_their_share`.
- R13: `test_a_ticket_without_a_weight_reads_as_one_gate_slot`, `test_a_ticket_with_a_bad_weight_is_refused`, `test_the_queue_copies_are_the_factorys` (extended).
- R14: `test_the_hand_gate_takes_a_gates_weight`, `test_the_hand_gate_reads_the_machine_as_the_factory_does`, `test_the_machine_copies_are_the_factorys`.
- R15: `test_status_shows_each_kind_waiting`, `test_the_board_strip_names_each_kind`.
- R16: `checks.md`, *The docs name the machine budget*.

## Rollback

`git revert` undoes it all. Nothing is written outside the repo but the existing slot and ticket
files in the git common dir, whose names are unchanged; a ticket's two new keys are ignored by the
older reader. A host that removed `gate_jobs` on this change's advice gets the old default of one
gate at a time back, which is what it had.
