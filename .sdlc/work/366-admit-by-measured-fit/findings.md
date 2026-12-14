# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

## F1. [important] [correctness] a nested check (`held > 0`) can wait on CPU behind sessions that are waiting on it.

plugins/factory/scripts/factory.py:5647: a nested check (`held > 0`) can wait on CPU behind sessions that are waiting on it. `_cpu_busy()` leaves out only the step's own change's holds. With two parallel builders, A's check counts B's agent hold and B's check counts A's. If the check's measured cores plus the other session's declared cores exceed `usable_cores()` (say 8 + 3 on 10), both wait although neither check is running. Both sessions are blocked on their check, so neither hold ends until `SLOT_WAIT` (60 min) fails them. This breaks R7's promise that a CPU wait ends when the holds it waits behind end, and today's guarantee that a check inside an agent finds room. Skip the CPU wait when `held > 0` (the slot reservation already bounds it), or count only holds that can't be waiting on a nested check (kind `gate` or `accept`). Add a test with two changes' agent holds and a nested check for each.

Evidence: plugins/factory/scripts/factory.py:5647
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] the queue head can be starved on CPU.

plugins/factory/scripts/factory.py:5648: the queue head can be starved on CPU. A head whose cores don't fit lets its slots go and claims no cores. `take_plan()` still leaves the top slots to agents behind it (a gate claims at most 7 of 10), and a small agent step fits the cores test where the large gate doesn't. So new agents keep starting ahead of a waiting landing or gate, the machine never drains, and the gate hits `SLOT_WAIT`, which parks the round or stops the train. Today the gate and those agents run side by side. This also defeats the intent's "waits otherwise, in the gate queue's order". A step behind a ticket whose cause is `cpu` should not start on CPU ahead of it: hold it back, or count the waiting head's cores (written into its ticket) in `busy`. Keep nested checks exempt, and add a test where a later agent does not overtake a head waiting for cores.

Evidence: plugins/factory/scripts/factory.py:5648
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the copied docstring says "`factory_records.py` keeps the same source" inside `factory_records.py` itself.

scripts/factory_records.py:1970: the copied docstring says "`factory_records.py` keeps the same source" inside `factory_records.py` itself. Word it so it reads right in both copies, such as "both scripts keep the same source"

Evidence: scripts/factory_records.py:1970
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] a block that barely ran (a gate that "didn't run", an instant failure) adds a near-zero cores row to the history.

plugins/factory/scripts/factory.py:5270: a block that barely ran (a gate that "didn't run", an instant failure) adds a near-zero cores row to the history. Several in a row would pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time

Evidence: plugins/factory/scripts/factory.py:5270
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R3's Linux branch has no test.

tests/test_machine.py:2285: R3's Linux branch has no test. If `cpu_reading()` never read `/proc/pressure/cpu`, or always returned `stalled: False` (plugins/factory/scripts/factory.py:5983), every test would pass: `cpu_of()` is tested alone, the reading test sets `darwin`, and the `real_cpu` test only checks that `stalled` is a bool. Add a test that sets `sys.platform` to `linux`, stands in the PSI file's text at 50.0 and at 49.99, and asserts `stalled` is True and then False. A third case, an unreadable file, should give `stalled: False`.

Evidence: tests/test_machine.py:2285
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R6's `max(load, Σ live holds' cores) + cores ≤ usable_cores()` is not proved for declared cores.

tests/test_machine.py:2478: R6's `max(load, Σ live holds' cores) + cores ≤ usable_cores()` is not proved for declared cores. In every `machine_slots()` test the wait is driven by the load or `stalled`. The only holds-over-load assertion uses one old hold, estimated from its weight. So ignoring a hold's own `cores`, or using `total =` in place of `total +=` (factory.py:5728), passes. Add a test with two live holds declaring `cores` of 5 and 4, above their weight estimates, and a load of 0:

Evidence: tests/test_machine.py:2478
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] no test runs fit admission with `held > 0`, a check inside an agent's session.

tests/test_machine.py:2462: no test runs fit admission with `held > 0`, a check inside an agent's session. Passing `None` in place of `change if held > 0 else None` (factory.py:5647), which is decision D1's whole behaviour, passes the suite. So does dropping `- held` from the fit need (factory.py:5568), which R6 requires. Add a test where the step's own change holds an agent slot, another measured step is called with `held=1`, and the reading is over the cores. It should start at once, take `fit_weight() - 1` slots, and say nothing about cores. A second case, where another change also holds, should wait.

Evidence: tests/test_machine.py:2462
Class: test review, round 1
Disposition: fixed
By: test

## F8. [nit] [correctness] `if _use_rows(record):` skips the `admitted` assertion whenever no rows are written, including by a bug; condition it on `factory._children_usage() is not None` instead

tests/test_machine.py:2623: `if _use_rows(record):` skips the `admitted` assertion whenever no rows are written, including by a bug; condition it on `factory._children_usage() is not None` instead

Evidence: tests/test_machine.py:2623
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F9. [nit] [correctness] the `agent` case of R10 can't tell a fit share from a fixed one, since both weights are 1; only the `gate` case proves it

tests/test_machine.py:2593: the `agent` case of R10 can't tell a fit share from a fixed one, since both weights are 1; only the `gate` case proves it

Evidence: tests/test_machine.py:2593
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [important] [context] it says "So the steps holding the pool fill the machine once, not once each." That no longer holds under measured fit.

docs/REFERENCE.md:347: it says "So the steps holding the pool fill the machine once, not once each." That no longer holds under measured fit. A step can hold fewer slots than its fixed weight while `SDLC_CPUS` still comes from the fixed weight, so the shares of the steps running together can add up to more than the cores. For example, a gate and an acceptance run on a pool of 10 can each hold 3 slots and each be told 7 cores. Edit to: "So steps admitted by fixed weight fill the machine once, not once each; steps admitted by measured fit may be told more cores between them than the machine has, and the cores check on what they measured is what holds them back." At lines 328-329, also change "the step's weight over the pool" to "the step's fixed weight over the pool".

Evidence: docs/REFERENCE.md:347
Class: docs review, round 1
Disposition: fixed
By: docs

## F11. [important] [context] it lists why a step waits as `slots full`, `memory pressure` or `cause unknown`.

docs/REFERENCE.md:1072-1074: it lists why a step waits as `slots full`, `memory pressure` or `cause unknown`. `status` and the board's card can now also say `cores busy`. `status` also now prints a `Machine` line while any step holds slots. Edit to: "(`slots full`, `memory pressure`, `cores busy`, or `cause unknown` …)", and add: "While any step holds slots, `status` also prints `Machine: <used> of <slots> slots in use (…); by measured fit <n>, by fixed weight <n>`."

Evidence: docs/REFERENCE.md:1072-1074
Class: docs review, round 1
Disposition: fixed
By: docs

## F12. [important] [context] it gives the board's strip as `8 of 10 slots in use (gate 7, agent 1) · memory: no pressure at <time>`.

docs/REFERENCE.md:1075-1076: it gives the board's strip as `8 of 10 slots in use (gate 7, agent 1) · memory: no pressure at <time>`. While slots are in use, `machineLine()` now puts the admission split between the two. Edit the example to `8 of 10 slots in use (gate 7, agent 1); by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`.

Evidence: docs/REFERENCE.md:1075-1076
Class: docs review, round 1
Disposition: fixed
By: docs

## F13. [important] [context] docs/REFERENCE.md:2160-2161 (and 2175-2176): it defines `wait_pool` and `idle_pool` as a step waiting for the machine's slots.

docs/REFERENCE.md:2160-2161 (and 2175-2176): it defines `wait_pool` and `idle_pool` as a step waiting for the machine's slots. The wait row's `pool` seconds now include the wait for cores (`spent["slots"] + spent["cpu"]`), so both figures do too. Edit both to "waiting for the machine's slots, or for cores when admitted by measured fit, or for memory".

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [important] [context] it says `runs/machine-waits.jsonl` holds the seconds waiting for "slots (`pool`) and for memory (`memory`)".

plugins/factory/README.md:404-405: it says `runs/machine-waits.jsonl` holds the seconds waiting for "slots (`pool`) and for memory (`memory`)". `pool` now counts the wait for cores too. Edit to "its seconds waiting for slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory (`memory`)".

Evidence: plugins/factory/README.md:404-405
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [nit] [context] it says core reads the holds "for the board's strip (`machine_use()`, 359)", but `status` now reads them through `machine_use()` too; make it "for the board's strip and `status`'s `Machine` line"

AGENTS.md:318-319: it says core reads the holds "for the board's strip (`machine_use()`, 359)", but `status` now reads them through `machine_use()` too; make it "for the board's strip and `status`'s `Machine` line"

Evidence: AGENTS.md:318-319
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F16. [nit] [context] it covers the suite's memory switch but not the new CPU one (`SDLC_NO_CPU_READING=1`, marker `real_cpu`); the `conftest.py` docstring does say it, so one clause would do

docs/CONTRIBUTING.md:91: it covers the suite's memory switch but not the new CPU one (`SDLC_NO_CPU_READING=1`, marker `real_cpu`); the `conftest.py` docstring does say it, so one clause would do

Evidence: docs/CONTRIBUTING.md:91
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F17. [nit] [context] the list of fields in a `runs/machine-use.jsonl` row leaves out the new `admitted`

docs/REFERENCE.md:2204: the list of fields in a `runs/machine-use.jsonl` row leaves out the new `admitted`

Evidence: docs/REFERENCE.md:2204
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F18. [important] [correctness] the queue head can still be overtaken on CPU whenever the pool has no live hold.

plugins/factory/scripts/factory.py:5655: the queue head can still be overtaken on CPU whenever the pool has no live hold. `_cpu_busy()` then returns None, so `_waiting_cores()` is never added and a later step starts as a "lone" step. I reproduced it: with a landing gate ahead in line, its ticket saying `cpu` with 9 cores, a later agent started at once. When the last hold ends, whichever waiter polls first wins. With several agents queued, one usually beats the head, which then waits behind that whole session and can reach `SLOT_WAIT`, so the round parks or the train stops. Fix: give the lone-step exemption only to a step with no cpu-waiting ticket ahead of it. When `busy` is None and `_waiting_cores(where, queue[:place]) > 0`, wait. The first such head has none ahead, so it starts and every CPU wait still ends. Add the no-live-hold case to `test_a_later_step_never_overtakes_a_head_waiting_for_cores`, where today it asserts only the case with a live hold.

Evidence: plugins/factory/scripts/factory.py:5655
Class: code review, round 2
Disposition: fixed
By: code

## F19. [nit] [correctness] "a light step never overtakes a heavy one on CPU" is too broad, because steps admitted by fixed weight and checks inside an agent's session read no cores and can start beside a waiting head.

plugins/factory/README.md:346: "a light step never overtakes a heavy one on CPU" is too broad, because steps admitted by fixed weight and checks inside an agent's session read no cores and can start beside a waiting head. Say "a step admitted by fit" and name those exceptions

Evidence: plugins/factory/README.md:346
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F20. [nit] [correctness] no test fails if `queue[:place]` becomes `queue`, so a step would count the cores of steps behind it (or its own) and two waiting steps could hold each other back; add a case with a `cpu`-waiting ticket behind the step and assert it still starts

plugins/factory/scripts/factory.py:5658: no test fails if `queue[:place]` becomes `queue`, so a step would count the cores of steps behind it (or its own) and two waiting steps could hold each other back; add a case with a `cpu`-waiting ticket behind the step and assert it still starts

Evidence: plugins/factory/scripts/factory.py:5658
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F21. [nit] [correctness] the `; CPU is stalled` ending on the waiting line has no test; the stall test's first wait is on load, so it never prints it

plugins/factory/scripts/factory.py:5665: the `; CPU is stalled` ending on the waiting line has no test; the stall test's first wait is on load, so it never prints it

Evidence: plugins/factory/scripts/factory.py:5665
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F22. [nit] [context] "That variable is the suite's own switch" now follows the sentence about `SDLC_NO_CPU_READING` but was written about `SDLC_NO_MEMORY_READING`, so it reads as covering only the CPU one; say "Both variables are the suite's own switches"

docs/CONTRIBUTING.md:96: "That variable is the suite's own switch" now follows the sentence about `SDLC_NO_CPU_READING` but was written about `SDLC_NO_MEMORY_READING`, so it reads as covering only the CPU one; say "Both variables are the suite's own switches"

Evidence: docs/CONTRIBUTING.md:96
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F23. [nit] [context] "starts once those cores fit under the usable cores" leaves out that a step alone in the pool, and a check inside an agent's session, never wait on cores; the factory README says both, so a few words or a pointer to it would do

docs/REFERENCE.md:318: "starts once those cores fit under the usable cores" leaves out that a step alone in the pool, and a check inside an agent's session, never wait on cores; the factory README says both, so a few words or a pointer to it would do

Evidence: docs/REFERENCE.md:318
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
