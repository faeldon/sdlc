---
id: 370
slug: gates-share-the-turn
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 370 — Let gates admitted by measured fit share or skip the gate turn · plan

> Written by the builder after reading `machine_slots()`, `slot_pick()`, `take_plan()`,
> `read_ticket()` and `_take_ticket()` in `factory.py`, their copies in `factory_records.py`, the
> hand gate's `_take_ticket()`/`_hand_slot()` in `sdlc.py`, `machine_use()`, and the 355/366
> tests in `tests/test_machine.py`.

## Files to change

- `plugins/factory/scripts/factory.py`: `read_ticket()` returns `turn`; `slot_pick()` takes
  `turn=True`; `take_plan()` passes each ticket's `turn`; `_take_ticket()` takes and writes
  `turn`; `machine_slots()` decides `turn` once as it enters (`cores is not None and held == 0`),
  passes it to `_take_ticket()` and to its own `slot_pick()` call, and on the R8 fallback rewrites
  the ticket with `turn=True`; docstrings of `gate_turns()`, `slot_pick()`, `machine_slots()`;
  `_gate_jobs_warning()`'s wording (R11).
- `scripts/factory_records.py`: the same in its copies of `read_ticket()`, `slot_pick()`,
  `take_plan()`, and `gate_turns()`'s docstring.
- `scripts/sdlc.py`: no change. Its hand-gate ticket carries no `turn` and its `slot_pick("gate",
  …)` call keeps the default (R9).
- `tests/test_machine.py`: the new R2–R8 and R10 tests; `test_the_weight_copies_are_the_factorys`
  compares `slot_pick` for both `turn` values; `test_a_ticket_without_a_weight_reads_as_one_gate_slot`
  gains `turn: True` in its expected dict. Two 366 tests assert a fit gate's first slot is 0
  (`test_a_step_starts_when_its_cores_fit`, `test_a_step_waits_while_its_cores_dont_fit`): under
  R2 a fit gate takes the slots past the turn first, so those assertions move to slot 1.
- `tests/test_gate_queue.py`: R1's `turn` texts in `test_the_queue_copies_are_the_factorys`, and
  the new `test_a_ticket_needs_a_turn_unless_it_says_false`.
- `tests/test_hand_gate.py`: R9's `turn: True` assertion in `test_the_hand_gate_waits_its_turn`.
- `plugins/factory/README.md`: *One machine budget* and the `gate_jobs` config comment (R11).
- `docs/REFERENCE.md`: the measured-fit paragraph (R11).
- `.sdlc/work/370-gates-share-the-turn/checks.md` (new): R11's acceptance check.

## Work order

1. **The ticket carries `turn` (R1).** `read_ticket()` in both modules, `_take_ticket()`'s
   parameter. Tests: the copies test and the new four-value test, red first.
2. **A gate with no turn picks like an accept (R2, R7).** `slot_pick(turn=)` and `take_plan()` in
   both modules. Tests: the pure `take_plan`/`slot_pick` tests on both modules, and the copies
   test for both `turn` values.
3. **`machine_slots()` decides it (R3, R5, R6, R8).** `turn` from `cores is not None and held ==
   0`, passed to `_take_ticket()` and the local `slot_pick()`, flipped on the fallback. Tests: two
   fit gates at once; a fit gate that falls back; a check inside an agent keeping its turn; a fit
   gate on a full pool gives up. Then the fixed-weight test (R4), the hand gate (R9) and the
   machine line (R10), which pass on the code as built but pin what must not change.
4. **Docs (R11)** and `checks.md`.
5. **D1, decided after round 1: a fit gate waiting for cores keeps a free turn from those behind
   it.** In `take_plan()` (both modules), a gate ticket ahead with `turn` false and `cause` `cpu`,
   once it has claimed its slots, also removes the lowest free turn from what the tickets behind
   it may take, at the same point it claims (so under `strict` only when its whole weight fits).
   That is the turn it would have claimed before this change, so a fixed gate behind a landing's
   fit gate waiting on cores waits, as it did. Tests:
   `test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind` (both modules) and
   `test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores`; README's measured-fit
   paragraph says it.

## Tests

- R1: `test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false`, and the copies test's
  new texts.
- R2: `test_machine.py::test_a_gate_with_no_turn_takes_slots_past_the_turns` (both modules), and
  `test_the_weight_copies_are_the_factorys` for both `turn` values.
- R3: `test_machine.py::test_two_gates_admitted_by_fit_run_at_once`.
- R4: `test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn`: in a pool of 10
  under `gate_jobs = 2` (fixed weight 3, turns 0 and 1), a fixed gate, a fit gate and a second
  fixed gate all start (the fit gate took no turn), and a third fixed gate waits for its turn
  though four slots are free. Under `gate_jobs = 1` a fixed gate weighs three quarters of the
  pool, so a fixed gate behind a fit gate that holds no turn would start, and one behind a held
  turn waits on the count as much as on the turn: two turns are what make the turn the only
  reason. Plus the unchanged `test_gate_jobs_gates_fit_and_one_more_waits` and
  `test_gate_jobs_still_bounds_the_gates_at_once`.
- R5: `test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again`.
- R6: `test_machine.py::test_a_check_inside_an_agent_keeps_its_turn` (its first slot is the turn,
  slot 0, and its ticket was written with `turn: true`); `test_the_slot_ranges_keep_room_for_a_check`
  unchanged.
- R7: `test_machine.py::test_a_fit_gate_never_takes_what_a_ticket_ahead_claims` (both modules);
  `test_gate_queue.py`'s ordering tests unchanged.
- R8: `test_machine.py::test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait`.
- R9: `test_hand_gate.py::test_the_hand_gate_waits_its_turn` (its ticket reads `turn: True`) and
  `test_a_hand_gate_with_no_turn_free_never_reads_memory`, unchanged.
- R10: `test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line`.
- R11: `checks.md`, "A fit gate takes no turn: the docs say so".

## Rollback

`git revert` undoes it all. The one thing outside the repo is the ticket field `turn` in the git
common dir's gate tickets, which live only while a step waits; an older `factory.py` ignores it
and reads every ticket as needing a turn, so nothing needs undoing by hand.
