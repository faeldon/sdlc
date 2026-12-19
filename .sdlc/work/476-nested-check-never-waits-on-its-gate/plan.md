---
id: 476
slug: nested-check-never-waits-on-its-gate
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 476 — A check inside an agent's session never waits on a gate that waits on that session · plan

> The builder's plan for this Tier 1 change, written after reading the code: what changes, in what
> order, what proves it, and what a revert leaves behind.

## Files to change

- `plugins/factory/scripts/factory.py`: `take_plan()`. Under `strict` (a check inside an agent's
  session), a ticket ahead whose `cause` is `cpu` claims nothing: neither its slots nor the 370 D1
  turn. It is waiting on cores, and the session that waits on the check holds some of them, so it
  can't start before the check does. Without `strict`, nothing changes. The docstring says so.
- `scripts/factory_records.py`: the pinned copy of `take_plan()`, changed the same way.
- `plugins/factory/README.md`: the machine-slots paragraph that states 370 D1's turn gets one
  sentence for the exception.
- `tests/test_machine.py`: the pure tests (both copies), and one test that rebuilds the
  2026-12-19 deadlock through `machine_slots()`.

The rule as built is about any ticket ahead whose `cause` is `cpu`, not only a fit gate. The only
other ticket that waits on cores is an agent command admitted by fit, and the same reasoning
holds for it: it can't start before cores free up. Without `strict`, nothing changes.

Not changed, after reading the code: the cores half of the Approach. `machine_slots()` already
skips the whole CPU check for a check inside an agent's session (`cores is not None and held ==
0`, since 366). A nested check never reads `_cpu_busy()` or `_waiting_cores()`, so the hold of its
own session's command never counts against it, and the intent's open question (how a check finds
its own command's hold) needs no answer. A test pins that this still holds. The deadlock was in
the slot plan alone. Take the incident's numbers (pool 10, `gate_jobs` 1, gate weight 7):

- 471's fit gate (6 slots, no turn, `cause` `cpu`) fit on the 9 free slots. Under `strict` it
  claimed slots 1 to 6 and then turn 0.
- That left 470's nested check (need 6, needing turn 0) with only slots 7 and 8.
- Skipping only the turn, as the Approach worded it, would still leave the check 3 slots. The
  gate must claim nothing, which is what the intent's Outcome asks ("as a ticket ahead that
  couldn't start claims nothing").

## Work order

1. Pure slice: a test on both copies of `take_plan()` that a nested check behind a fit gate that
   waits on `cpu` takes its slots and the turn, and that a step behind the same gate without
   `strict` still waits (370 D1). Run it red, then change `factory.py` and the
   `factory_records.py` copy.
2. Rebuild slice: a test through `machine_slots()` with real tickets and holds. One agent command
   holds a slot and declares 5.8 cores. A fit gate is queued ahead and waits on `cpu` (in a
   thread). Behind it, a nested check (`held` 1). The check is admitted at once. Once the
   command ends, the gate starts. Red before step 1's fix, green after.
3. Pin: a test that a nested check admitted by fit starts while another live hold's declared
   cores plus its own exceed the machine. Already true; this pins it.

## Tests

- Outcome 1 (the nested check takes the turn) and Outcome 2's "a step that isn't nested is
  admitted exactly as today": `test_a_nested_check_passes_a_gate_waiting_on_cores` (pure, both
  copies).
- Outcome 2 (its fit leaves out its session's hold): `test_a_nested_check_never_waits_on_cores`.
- Outcome 3 (the 2026-12-19 case): `test_the_nested_check_deadlock_of_2026_12_19_clears`.
- Outcome 4 (the pinned copy matches): the parametrised pure test runs on both copies, as the
  file's other `take_plan()` tests do.
- The existing 370 D1 tests (`test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind`,
  `test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores`) keep passing unchanged.

## Rollback

`git revert` covers it all. Nothing is written outside the repo, and no record changes shape.
