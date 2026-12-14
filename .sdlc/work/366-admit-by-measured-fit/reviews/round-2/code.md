Re-review of round 2 is nearly done. I reproduced one remaining gap: a later step still starts ahead of a head waiting for cores when no hold is live. I'm writing up the verdict now.

VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:5655: the queue head can still be overtaken on CPU whenever the pool has no live hold. `_cpu_busy()` then returns None, so `_waiting_cores()` is never added and a later step starts as a "lone" step. I reproduced it: with a landing gate ahead in line, its ticket saying `cpu` with 9 cores, a later agent started at once. When the last hold ends, whichever waiter polls first wins. With several agents queued, one usually beats the head, which then waits behind that whole session and can reach `SLOT_WAIT`, so the round parks or the train stops. Fix: give the lone-step exemption only to a step with no cpu-waiting ticket ahead of it. When `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first such head has none ahead, so it starts and every CPU wait still ends. Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`, where today it asserts only the case with a live hold.

## Notes

- NIT: plugins/factory/scripts/factory.py:5270: a block that barely ran (a gate that "didn't run", an instant failure) adds a near-zero cores row to the history. Several in a row would pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time {robustness S low}
- NIT: plugins/factory/README.md:346: "a light step never overtakes a heavy one on CPU" is too broad, because steps admitted by fixed weight and checks inside an agent's session read no cores and can start beside a waiting head. Say "a step admitted by fit" and name those exceptions {docs S low}

**Round 1 findings:**
- The nested-check deadlock is fixed by the `held == 0` exemption, which D3 records as an open default. `test_a_check_inside_an_agent_never_waits_on_cpu` covers it with and without another change's session.
- The starved head is only partly fixed, as in the finding above.
- The `read_hold()` docstring nit is fixed. The near-zero history row nit still holds, since only `wall == 0` is skipped, so I raised it again.

**Done well:** the new tests cover the hard cases directly: declared cores above the load, the exact-fit boundary, a dead hold, and Linux CPU pressure at 50.00 and 49.99. The doc edits match the code apart from the sentence above.

**What I ran:**
- I read `build/round-2.gate.md`. Attempt 2 is `PASS` with `Scope: round`, and the excerpt I saw shows no test count.
- I ran one inline reproduction through `uv run --group dev python -`, against a temporary repo, with stand-in cores, CPU and memory readings. It printed `later step started ahead of the cpu-waiting head: slot 9 waited 0.0`.
- I ran no named tests and not the gate.
