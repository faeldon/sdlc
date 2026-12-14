DECISION: ESCALATE

**Why**
The rounds ran out with one Important correctness fault still open: a step waiting for cores can still be overtaken when no other hold is live. I confirmed it in `machine_slots()`: `_cpu_busy()` returns None there, so `_waiting_cores()` is never added. The head can then starve until `SLOT_WAIT`, which parks a round or stops a train.

**Open items**
- code (round 2), kept by the arbiter: `plugins/factory/scripts/factory.py:5655`. A later fit step starts ahead of a head waiting for cores when the pool has no live hold, and no test covers that case.

**Decisions to confirm**
- CONFIRM: D3: The build assumed a check inside an agent's session never waits on cores, which narrows R6 so two sessions' checks can't block each other until `SLOT_WAIT`. It replaced D1, `test_a_check_inside_an_agent_never_waits_on_cpu` covers it, and the slots the session holds still bound it, so your yes at the landing is enough.

**Why else this escalates**
- ESCALATED: look: plugins/factory/scripts/factory.py: machine_slots() — the code review's Important finding (F18) is still open. The reviewer reproduced a later agent starting at once ahead of a landing gate waiting for cores, because the lone-step exemption ignores the queue ahead.

## Reconsider the approach
Amend the spec's R7 before another build, so that a lone step starts whatever the reading says only when no step ahead of it in line is waiting for cores.

**What kept coming back.** The faults were all in whether a CPU wait ends and who goes first.
- Round 1 found two: nested checks waiting on each other's sessions, and the queue head starved by lighter steps.
- Round 2 exempted nested checks and counted the head's cores. That closed the first fault but only part of the second.

**What should change.** The spec, more than the code. R6 and R9 put the CPU wait after `take_plan()`, so the queue holds no claim on cores. R7 then says a step with no live hold beside it starts regardless. Together these let a later step pass the head, even though R9 and the intent ask for queue order.

**Next step.**
- Amend R7 as above, and write the nested-check exemption (D3) into R6.
- Run one more build for the reviewer's fix: when `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first waiting head has nothing ahead of it, so every wait still ends.
- Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`.
- Add a test with a `cpu`-waiting ticket behind the step (F20).
- Update the matching sentences in the `machine_slots()` docstring and the factory README.

The rest of the approach holds, and I see no need for a different model.

**For the person at ship**
- Look first at the wait loop in `machine_slots()`, then `_cpu_busy()` and `_waiting_cores()`.
- Published interfaces you already approved in the spec:
  - the `Machine` line in `status` and the board's admission split (R13);
  - the `cores busy` wording and the `cpu` cause (R13, Contracts touched);
  - `admitted` and `cores` on holds, and `admitted` on use rows (R12);
  - `sdlc-factory-machine-history.jsonl` (R4);
  - the changed AGENTS.md policy sentence (Contracts touched).
- Round 2 also added a `cores` field to queue tickets. The spec doesn't name it, though `plan.md` does, and it is internal to the factory.
- Gates still run one at a time with the default `gate_jobs = 1` (D2, your decision), so expect little extra concurrency until the follow-up lands.
- No screenshot shows the new board strip.
- The round gates ran `./round-check.sh`. One `test_retro.py` test failed once on a `git commit` exit 128 and did not recur.

- IMPACT: minor — the factory now admits heavy steps by measured fit, and `status` and the board newly show how each held slot was admitted.

**Undone items**
- UNDONE: The gate turn (D2, decided "land as built and file the gate turn"). With the default `gate_jobs = 1`, two gates still can't run at once under measured fit, because every gate needs one of the first `gate_jobs` slots (`gate_turns()`, `slot_pick()`). A follow-up should let gates admitted by fit share or skip the turn, with `slot_range()`'s room for a nested check kept. The spec's Verification step 2 ("Gates sometimes run two at once") can't hold until it lands. → seed: Let gates admitted by measured fit share or skip the gate turn
- UNDONE: A block that barely ran (a gate that never started its command, an instant failure) adds a near-zero cores row to the history, and several in a row pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time (code review's nit). → seed: Keep barely-run blocks out of the machine history
- UNDONE: A reading that fails mid-wait switches to the fixed weight without announcing the new slot count (UX review's nit 2). → seed: Announce the fallback to fixed weight during a wait
- UNDONE: `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3). → seed: Say the admission split counts slots
- UNDONE: code: [correctness] plugins/factory/scripts/factory.py:5655: the queue head can still be overtaken on CPU whenever the pool has no live hold. `_cpu_busy()` then returns None, so `_waiting_cores()` is never added and a later step starts as a "lone" step. I reproduced it: with a landing gate ahead in line, its ticket saying `cpu` with 9 cores, a later agent started at once. When the last hold ends, whichever waiter polls first wins. With several agents queued, one usually beats the head, which then waits behind that whole session and can reach `SLOT_WAIT`, so the round parks or the train stops. Fix: give the lone-step exemption only to a step with no cpu-waiting ticket ahead of it. When `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first such head has none ahead, so it starts and every CPU wait still ends. Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`, where today it asserts only the case with a live hold. → seed: Stop a lone step overtaking a head waiting for cores (fix before landing if rebuilt)
