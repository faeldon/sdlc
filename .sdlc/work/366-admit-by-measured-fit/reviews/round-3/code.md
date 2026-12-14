VERDICT: PASS

## Notes

**The change kept from round 2 is made.** `machine_slots()` now reads `_waiting_cores(where, queue[:place])` on every CPU check. A step with no live hold in the pool waits while a step ahead of it in line waits for cores. The first waiting step has none ahead of it, so it starts, and I found no new way for a CPU wait to get stuck. Both the live-hold and no-live-hold cases are tested. The test for tickets behind a step covers both cases too.

`spec.md`'s R7 and R6 still read as before. That is already covered by D5 and the open default D6, so I raise nothing new.

Nits from round 2 that are still true:

- NIT: plugins/factory/scripts/factory.py:5270: a block that barely ran (a gate that "didn't run", an instant failure) adds a near-zero cores row to the history. Several in a row would pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time {robustness S low}
- NIT: plugins/factory/README.md:346: "a light step never overtakes a heavy one on CPU" is too broad, because steps admitted by fixed weight and checks inside an agent's session read no cores and can start beside a waiting head. Say "a step admitted by fit" and name those exceptions {docs S low}

**Done well:** the fix is a few lines in the one place that decides. The lone-step "waiting for cores" message no longer says "CPU is stalled" when a stall isn't why the step waits.

**What I ran and read:**
- `pytest tests/test_machine.py -k "overtakes or behind_it or lone or cores or fit"`: 30 passed.
- The round 3 gate record shows PASS with `Scope: round` (`./round-check.sh`). I did not run the gate or the full suite.
