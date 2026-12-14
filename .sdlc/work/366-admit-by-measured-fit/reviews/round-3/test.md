VERDICT: PASS

The change kept last round was made. A step alone in the pool now waits when a step ahead of it in line is waiting for cores, and `test_a_lone_step_never_overtakes_a_head_waiting_for_cores` covers it. That test declares no live hold, so without the fix the agent would start at once and the test would fail. It is a separate test rather than a case inside the existing one, which does the same job.

## Notes

- NIT: tests/test_machine.py:2593: the `agent` case of R10 can't tell a fit share from a fixed one, since both weights are 1; only the `gate` case proves it {tests S low}
- NIT: plugins/factory/scripts/factory.py:5665: the `; CPU is stalled` ending on the waiting line has no test; the stall test's first wait is on load, so it never prints it {tests S low}

**The other round-2 nit is fixed.** `test_a_step_never_counts_the_cores_a_step_behind_it_waits_for` puts a `cpu`-waiting ticket behind the step, with a live hold and without one.

**README rework:** it states the new rule, that a lone step waits only behind a step waiting for cores.

**Spec wording:** R7 in `spec.md` still says a lone step never waits on CPU. The build follows `decision-1.md` instead, and the builder raised that as a `[default]` decision. It doesn't affect the tests: `test_a_lone_step_never_waits_on_cpu` still covers the case with nothing waiting ahead.

**`checks.md`** (read, not run): the four sections only read files. I expect each to fail without the change and pass with it. The phrases the README check greps for are still in the reworked README.

**The run:**
- **Gate:** `build/round-3.gate.md` (`Scope: round`, `./round-check.sh`) has one attempt, with `Verdict: PASS`, `Exit: 0` and `Tree: unchanged`. A search of the record found no test count.
- **My run:** `uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_machine.py -k "overtakes or behind_it or lone or cpu or cores or fit or queue_order or past_its_limit or fixed_share or mid_wait or declared or inside_an_agent or waiting_for"` gave `49 passed`.

I ran no mutations; the two nits come from reading the code and tests.
