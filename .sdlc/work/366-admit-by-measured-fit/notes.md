# Notes

- Round 1 left out only a nested check's own change's holds (D1). The code review showed the
  cross-session case: two builders' checks could each wait on the other's session until
  `SLOT_WAIT`. Round 2 instead exempts a check inside an agent's session (`held > 0`) from the
  CPU wait altogether, superseding D1. The slots its session holds already bound it.
- Round 2: a fit step counts the cores that tickets ahead of it in line wait for on CPU
  (`_waiting_cores()`, from the `cores` a step writes into its ticket as it begins to wait). So a
  light agent never overtakes a gate waiting for cores. A step admitted by fixed weight reads no
  CPU (R5) and can still start beside such a head, as it can today.
- R16 names a suite test (`test_the_docs_name_admission_by_fit`). The docs' wording is something
  only a deliberate revert could break, so `checks.md` proves it instead, as the process doc's
  *Acceptance* asks.
- `tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind` compares a whole
  `machine_use()` dict, so it now names `by_admission`. That is the one existing test edited.
- [x] The gate turn (D2, decided "land as built and file the gate turn"). With the default → seed: 2026-12-14-16
  `gate_jobs = 1`, two gates still can't run at once under measured fit, because every gate needs
  one of the first `gate_jobs` slots (`gate_turns()`, `slot_pick()`). A follow-up should let gates
  admitted by fit share or skip the turn, with `slot_range()`'s room for a nested check kept. The
  spec's Verification step 2 ("Gates sometimes run two at once") can't hold until it lands.
- [x] A block that barely ran (a gate that never started its command, an instant failure) adds a → seed: 2026-12-14-17
  near-zero cores row to the history, and several in a row pull that step's fit weight down to 1.
  Consider skipping rows under a minimum wall time (code review's nit).
- [x] A reading that fails mid-wait switches to the fixed weight without announcing the new slot → seed: 2026-12-14-18
  count (UX review's nit 2).
- [x] `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. → seed: 2026-12-14-19
  `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3).

- [x] code: [correctness] plugins/factory/scripts/factory.py:5655: the queue head can still be overtaken on CPU whenever the pool has no live hold. `_cpu_busy()` then returns None, so `_waiting_cores()` is never added and a later step starts as a "lone" step. I reproduced it: with a landing gate ahead in line, its ticket saying `cpu` with 9 cores, a later agent started at once. When the last hold ends, whichever waiter polls first wins. With several agents queued, one usually beats the head, which then waits behind that whole session and can reach `SLOT_WAIT`, so the round parks or the train stops. Fix: give the lone-step exemption only to a step with no cpu-waiting ticket ahead of it. When `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first such head has none ahead, so it starts and every CPU wait still ends. Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`, where today it asserts only the case with a live hold. → dropped: fixed in round 3 and tested by `test_a_lone_step_never_overtakes_a_head_waiting_for_cores`
