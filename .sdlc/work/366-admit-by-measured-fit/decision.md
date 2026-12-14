DECISION: READY

**Why**
All six round 3 reviews pass, and the one Important fault left last time (F18, a lone step overtaking a head waiting for cores) is fixed in `machine_slots()` and tested with and without a live hold. I read the wait loop, `_cpu_busy()` and `_waiting_cores()`, and they match decision-1's rule. The only open default is that `spec.md`'s wording now says less than the code does.

**Open items**
None: no CHANGE is unresolved. The remaining review notes are nits.

**Decisions to confirm**
- CONFIRM: D6: The build follows decision-1's rule (a lone step starts whatever the reading says only when no step ahead in line is waiting for cores) over R7's current text, and leaves R7 and R6 in `spec.md` unamended. R9 and the arbiter support the rule, `plan.md` explains the departure, and the README and docstrings state it, so your yes at the landing is enough.

**For the person at ship**
- Look first at the wait loop in `machine_slots()` (`plugins/factory/scripts/factory.py`, about lines 5639-5685), then `_cpu_busy()` and `_waiting_cores()`.
- `checks.md` has not been run. `precheck` held it because a command uses `<`, which is not on the read-only list, so it is still to run at the landing's `accept`. I searched the README, `AGENTS.md`, `REFERENCE.md` and `factory.py` and found the main phrases, but I ran nothing.
- The round 3 gate passed with `./round-check.sh` only (`Scope: round`).
- Published interfaces you approved in the spec:
  - the `Machine` line in `status` and the board's admission split (R13);
  - the `cpu` cause and its `cores busy` wording (R13, *Contracts touched*);
  - `admitted` and `cores` on holds, and `admitted` on use rows (R12);
  - `sdlc-factory-machine-history.jsonl` (R4);
  - the changed `AGENTS.md` policy sentence (*Contracts touched*).
- Queue tickets also gain a `cores` field. The spec doesn't name it; `plan.md` does, and it is internal to the factory.
- R16's named suite test was replaced by `checks.md`, as `plan.md` and `notes.md` explain.
- Gates still run one at a time with the default `gate_jobs = 1` (D2, your decision), so expect little extra concurrency until the follow-up lands.
- No screenshot shows the new board strip.

- IMPACT: minor — the factory now admits heavy steps by measured fit, and `status` and the board newly show how held slots were admitted.

**Undone items**
- UNDONE: The gate turn (D2, decided "land as built and file the gate turn"). With the default `gate_jobs = 1`, two gates still can't run at once under measured fit, because every gate needs one of the first `gate_jobs` slots (`gate_turns()`, `slot_pick()`). A follow-up should let gates admitted by fit share or skip the turn, with `slot_range()`'s room for a nested check kept. The spec's Verification step 2 ("Gates sometimes run two at once") can't hold until it lands. → seed: Let gates admitted by measured fit share or skip the gate turn
- UNDONE: A block that barely ran (a gate that never started its command, an instant failure) adds a near-zero cores row to the history, and several in a row pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time (code review's nit). → seed: Keep barely-run blocks out of the machine history
- UNDONE: A reading that fails mid-wait switches to the fixed weight without announcing the new slot count (UX review's nit 2). → seed: Announce the fallback to fixed weight during a wait
- UNDONE: `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3). → seed: Say the admission split counts slots
- UNDONE: code: [correctness] plugins/factory/scripts/factory.py:5655: the queue head can still be overtaken on CPU whenever the pool has no live hold. `_cpu_busy()` then returns None, so `_waiting_cores()` is never added and a later step starts as a "lone" step. I reproduced it: with a landing gate ahead in line, its ticket saying `cpu` with 9 cores, a later agent started at once. When the last hold ends, whichever waiter polls first wins. With several agents queued, one usually beats the head, which then waits behind that whole session and can reach `SLOT_WAIT`, so the round parks or the train stops. Fix: give the lone-step exemption only to a step with no cpu-waiting ticket ahead of it. When `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first such head has none ahead, so it starts and every CPU wait still ends. Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`, where today it asserts only the case with a live hold. → dropped: fixed in round 3 and tested by `test_a_lone_step_never_overtakes_a_head_waiting_for_cores`
