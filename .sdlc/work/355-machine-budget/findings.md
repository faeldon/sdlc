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

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] A gate may lock only slots `0 ..

plugins/factory/scripts/factory.py:4893: A gate may lock only slots `0 .. gate*gate_jobs-1` (0–6 on a pool of 10), and that range includes the agents' lowest slot, 6. If one agent is left on slot 6, `take_plan()` returns None for a gate with 9 of 10 slots free; I ran it to confirm. The gate then waits on that one session, up to `SLOT_WAIT`, and parks, while new agents keep taking the free top slots. The spec's Design says a gate or accept "may lock any slot". Fix: enforce `gate_jobs` without pinning the whole weight to the low range. For example, a gate takes one "turn" slot from `0 .. gate_jobs-1` and the rest of its weight from anywhere; this adds no new lock name. At the least, return `range(slots)` when `gate*(gate_jobs+1) > slots`, though that still fragments with `gate_jobs = 2` on 10. Change the copy at `scripts/factory_records.py:1853` the same way, and add a test with a single agent holding slot `gate-1` and the rest free, where the gate must start.

Evidence: plugins/factory/scripts/factory.py:4893
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] The suite now depends on the caller's `SDLC_MACHINE_HELD`, which the factory sets in every agent session.

tests/conftest.py:43: The suite now depends on the caller's `SDLC_MACHINE_HELD`, which the factory sets in every agent session. With `SDLC_MACHINE_HELD=1`, four tests fail: `test_a_memory_wait_past_its_bound_parks_on_memory`, `test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1`, `test_two_checks_with_one_slot_run_one_after_the_other` and `test_a_check_waits_for_a_gates_slot`. All four pass without it, so a builder or reviewer running them by name would see false failures once this lands. Fix: add an autouse fixture that runs `monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)`. Tests that need the variable already set it themselves.

Evidence: tests/conftest.py:43
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] The new paragraph says the whole check runs through "the `check` command your prompt names".

plugins/factory/agents/reviewer-code.md:50: The new paragraph says the whole check runs through "the `check` command your prompt names". The same file says never to run `factory.py check`, and a reviewer's prompt names no such command. The same applies to the test, docs, security and arbiter agents. Keep the phrase R12 needs, and add that it gives no leave to run the check where the file forbids it.

Evidence: plugins/factory/agents/reviewer-code.md:50
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] The builder's and resolver's prompt still says `check` "waits for a gate slot".

plugins/factory/prompts/common.md:14: The builder's and resolver's prompt still says `check` "waits for a gate slot". It now waits for a gate's weight, less what the session holds.

Evidence: plugins/factory/prompts/common.md:14
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there.

plugins/factory/scripts/factory.py:4893: With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there.

Evidence: plugins/factory/scripts/factory.py:4893
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [contract] the added line says the whole check runs only through the `check` command, but the paragraph just above still says "never run the gate yourself".

plugins/factory/agents/reviewer-security.md:35: the added line says the whole check runs only through the `check` command, but the paragraph just above still says "never run the gate yourself". A security reviewer reads these as two rules that don't agree. Say the `check` command is for a builder, or that a reviewer may run named tests only.

Evidence: plugins/factory/agents/reviewer-security.md:35
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F7. [important] [correctness] R4, R5 and R13 have no test that a waiting step's ticket carries its real `kind` and `weight`.

tests/test_machine.py: R4, R5 and R13 have no test that a waiting step's ticket carries its real `kind` and `weight`. If `machine_slots()` called `_take_ticket()` without `kind, need` (every ticket then `gate`, weight 1), or `_hand_slot()` passed weight 1, the starvation guard would be gone and the tests would still pass, since `take_plan()` is tested only on hand-built queues and the real waits read no ticket weight above 1. Add a test in a pool of several slots that reads the ticket of a waiting gate, accept, agent and hand gate, or shows a light step staying behind a really waiting heavy one.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: wrong
Reason: `take_plan()` takes as many slots as the step's own ticket says, so a ticket left at weight 1 fails 7 tests (I ran that mutation in memory), and `test_the_hand_gate_takes_a_gates_weight` would by its assertions catch the hand gate's
By: test

## F8. [important] [correctness] R4 and R11: no test fails if `cmd_autopilot_agent()` or `cmd_seed_spec()` took no hold, because `STEPS["agent"]` covers only `cmd_agent(..., "build")`.

tests/test_machine.py: R4 and R11: no test fails if `cmd_autopilot_agent()` or `cmd_seed_spec()` took no hold, because `STEPS["agent"]` covers only `cmd_agent(..., "build")`. Add both to the full-pool test (nothing starts or is written, and a `problem` names the machine's slots) and to the share test.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R4 requires a UI role's hold to weigh 2 and start before its screenshots, but `ui-agent` is only tested by calling `agent_hold()` directly.

tests/test_machine.py: R4 requires a UI role's hold to weigh 2 and start before its screenshots, but `ui-agent` is only tested by calling `agent_hold()` directly. Passing `"agent"` in `cmd_agent()`, or running `shots()` before the hold, would pass. Add a `cmd_agent()` UI review with a stand-in `shots()`: with only one slot free it must not shoot, and once free it shoots while the hold is 2.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F10. [important] [correctness] R8 says an agent past the wait leaves no landing step and no mend record, and names slots or memory.

tests/test_machine.py: R8 says an agent past the wait leaves no landing step and no mend record, and names slots or memory. The test runs only task `build`, which records neither, so moving `_record_land()` or `_record_mend()` above the hold would pass, and the memory wording of `_agent_wait_problem()` is never run. Parametrize over a land task and a mend (or reask), and add a memory-pressure case that asserts `problem` names memory.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F11. [important] [correctness] R6 and R7: nothing fails if `machine_slots()` passed `strict=False` instead of `held > 0` to `_take_place()`.

tests/test_machine.py: R6 and R7: nothing fails if `machine_slots()` passed `strict=False` instead of `held > 0` to `_take_place()`. `strict` is tested only on `take_plan()`, and both nested-check tests have no ticket ahead. Add one with the agents' slots held and a live gate ticket ahead that can't fit whole, where a `check` with `SDLC_MACHINE_HELD` set still starts.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F12. [important] [correctness] R11: the acceptance checks' `SDLC_CPUS` is never tested through the real `_sdlc()`.

tests/test_machine.py: R11: the acceptance checks' `SDLC_CPUS` is never tested through the real `_sdlc()`. The tests replace it with a stand-in (`tests/test_machine.py`'s `sdlc`, and `tests/in_process.py`'s copy, which sets the variable itself), so dropping `env[SDLC_CPUS] = str(cpus)` in `factory._sdlc()` would pass. Stub `subprocess.run`, call the real `_sdlc(..., cpus=12)` with `SDLC_CPUS=77` set, and assert the child's environment holds 12.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F13. [important] [correctness] *The docs name the machine budget* greps the two-word phrase `[machine] slots` as one line of two prose files, so a rewrap breaks it while the text is still there.

.sdlc/work/355-machine-budget/checks.md: *The docs name the machine budget* greps the two-word phrase `[machine] slots` as one line of two prose files, so a rewrap breaks it while the text is still there. Join each file's lines and squeeze its spaces before the grep, for example `tr '\n' ' ' < docs/REFERENCE.md | tr -s ' ' | grep -qF '[machine] slots'`, and the same for the README.

Evidence: .sdlc/work/355-machine-budget/checks.md
Class: test review, round 1
Disposition: wrong
Reason: each file names it on more than one line, a rewrap would have to split every one, and the check is run only for this change's landing
By: test

## F14. [nit] [correctness] nothing asserts the level a heavy step queues at for `accept` (`land`), `precheck` (`normal`) or a land-task agent (`land`); `test_each_gate_asks_its_level` covers only gate and check

tests/test_machine.py: nothing asserts the level a heavy step queues at for `accept` (`land`), `precheck` (`normal`) or a land-task agent (`land`); `test_each_gate_asks_its_level` covers only gate and check

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: test

## F15. [nit] [correctness] no test fails if `MACHINE_HELD` left `UNSET_FOR_SDLC`, which would hand an agent's hint to the acceptance checks `sdlc.py accept` runs

tests/test_machine.py: no test fails if `MACHINE_HELD` left `UNSET_FOR_SDLC`, which would hand an agent's hint to the acceptance checks `sdlc.py accept` runs

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F16. [important] [correctness] an agent may lock only the agents' share of the pool (slots 6–9 of 10), but a full share prints `waiting for an agent slot (4 of 10 in use)`, then `place 1 in line`.

plugins/factory/scripts/factory.py:5225: an agent may lock only the agents' share of the pool (slots 6–9 of 10), but a full share prints `waiting for an agent slot (4 of 10 in use)`, then `place 1 in line`. The person sees 6 slots free and can't tell why nothing starts. Say that agents' room is full and how big it is, for example `waiting for an agent slot (4 of the 4 agents may hold are in use; 4 of 10 in the pool)`.

Evidence: plugins/factory/scripts/factory.py:5225
Class: ux review, round 1
Disposition: fixed
By: ux

## F17. [important] [context] it says that past `SLOT_WAIT` "a gate parks the change on `gate slot` … a `check` exits 1, an agent reports a problem … and a `precheck` or `accept` refuses; none records anything".

plugins/factory/README.md:306: it says that past `SLOT_WAIT` "a gate parks the change on `gate slot` … a `check` exits 1, an agent reports a problem … and a `precheck` or `accept` refuses; none records anything". A build round's gate does record: it writes `runs/parked.md`, vouched (`parking._gate_busy()`). A landing's gate writes nothing and stops the train. Edit: "past it, a build round's gate records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the train; a `check` exits 1, an agent reports a problem naming the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing."

Evidence: plugins/factory/README.md:306
Class: docs review, round 1
Disposition: fixed
By: docs

## F18. [important] [context] *The gate queue* still describes the rest of the line as gates only: "A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build gates", "Nothing pre-empts a gate already running, a gate gone …", "A waiting gate prints its place", and at line 335 "To put a change's gates ahead of the other build rounds'".

plugins/factory/README.md:326: *The gate queue* still describes the rest of the line as gates only: "A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build gates", "Nothing pre-empts a gate already running, a gate gone …", "A waiting gate prints its place", and at line 335 "To put a change's gates ahead of the other build rounds'". `queue_order()` now applies the 30-minute rise and the person's urgent mark to every ticket of a change: gates, `check`, `precheck` and agent sessions. So `factory.py urgent` also moves that change's agents ahead. Edit: "A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal` steps … Nothing pre-empts a step already running, a step gone … A waiting step prints its place …", and "To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal` ones".

Evidence: plugins/factory/README.md:326
Class: docs review, round 1
Disposition: fixed
By: docs

## F19. [nit] [context] `# gate_jobs = 1` sits under `[machine]` while its comment says it is a top-level key above it.

plugins/factory/README.md:762: `# gate_jobs = 1` sits under `[machine]` while its comment says it is a top-level key above it. Uncommented where it is, it reads as the unknown key `machine.gate_jobs`. Move the line above the `[machine]` header.

Evidence: plugins/factory/README.md:762
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: docs

## F20. [nit] [context] "always finds room" overstates it.

plugins/factory/README.md:302: "always finds room" overstates it. A `check` run from a session still waits while another gate or accept holds the pool. Say it is never blocked by the agent sessions themselves.

Evidence: plugins/factory/README.md:302
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F21. [nit] [context] the new line "The whole check runs only through the `check` command your prompt names" follows "never run the whole suite … not `factory.py check`" and reads as permission.

plugins/factory/agents/reviewer-code.md:50: the new line "The whole check runs only through the `check` command your prompt names" follows "never run the whole suite … not `factory.py check`" and reads as permission. `reviewer-test.md:41` and `reviewer-docs.md:38` have the same clash, and the arbiter and security prompts follow "never run the gate yourself" with it. These are agent prompts rather than docs, so it is not a CHANGE here. In the agents told not to run it, keep only the share sentence. R12's wording asks for the `check` mention, so check what `test_agents_that_run_commands_are_asked_to_keep_their_share` requires first.

Evidence: plugins/factory/agents/reviewer-code.md:50
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F22. [important] [correctness] the rework makes a second gate read memory while another gate holds the only turn.

plugins/factory/scripts/factory.py:5241: the rework makes a second gate read memory while another gate holds the only turn. A gate's range is now the whole pool, so `mine & set(free)` is true whenever any slot is free, even though `slot_pick()` gives that gate nothing. I ran it (pool of 10, one gate held, memory pressure): the second gate printed `waiting for memory` and raised `MemoryWaitExpired`. A build round's gate would then park on `memory` instead of `gate slot`, and a landing's train would stop naming memory. Round 1's range was all held by the first gate, so it did not read memory there, and R10 says "With nothing free, memory is not read". Fix: behind the head, read memory only when this step could take something from what is free, i.e. `slot_pick(kind, need, set(free), slots, jobs)` is non-empty. Make the same change in the hand gate's copy (`scripts/sdlc.py:3942`, with `"gate"`). Add a test where one gate is held, memory is short, other slots are free, and a second gate ends in a plain `SlotWaitExpired` without reading memory.

Evidence: plugins/factory/scripts/factory.py:5241
Class: code review, round 2
Disposition: fixed
By: code

## F23. [nit] [correctness] no test reads the new agents' wait line (`N of the M slots agents may hold in use`), so it could revert to the old pool-only line unnoticed.

plugins/factory/scripts/factory.py:5151: no test reads the new agents' wait line (`N of the M slots agents may hold in use`), so it could revert to the old pool-only line unnoticed.

Evidence: plugins/factory/scripts/factory.py:5151
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F24. [nit] [correctness] `_claude_told` falls back to `AGENT_HOLD["weight"] or 1`, so the agent, autopilot and seed share cases still pass with no hold at all.

tests/test_machine.py:771: `_claude_told` falls back to `AGENT_HOLD["weight"] or 1`, so the agent, autopilot and seed share cases still pass with no hold at all. The full-pool tests and `test_the_agents_session_is_told_its_share` cover R11, but without the `or 1` the share cases would check the hold too

Evidence: tests/test_machine.py:771
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F25. [nit] [correctness] nothing shows that a step behind a gate with no turn slot free still starts (D9, R5).

tests/test_machine.py:190: nothing shows that a step behind a gate with no turn slot free still starts (D9, R5). A `slot_pick()` that claimed slots for that waiting gate while still returning no plan for it would pass; add a queue of a turnless gate and then an agent, where the agent takes its slot

Evidence: tests/test_machine.py:190
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: test

## F26. [nit] [correctness] no test reads the agent's new wait line from `_use_text()` ("of the N slots agents may hold in use")

plugins/factory/scripts/factory.py:5162: no test reads the agent's new wait line from `_use_text()` ("of the N slots agents may hold in use")

Evidence: plugins/factory/scripts/factory.py:5162
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F27. [pre-existing] [context] `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored.

plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`.

Evidence: plugins/factory/README.md:759
Class: docs review, round 2
Disposition: recorded
By: docs

## F28. [nit] [context] the new comment calls `gate_jobs` "a top-level key, kept above [machine]", but the line is still under `[light]`, so uncommenting it there gives `unknown key light.gate_jobs`.

plugins/factory/README.md:762: the new comment calls `gate_jobs` "a top-level key, kept above [machine]", but the line is still under `[light]`, so uncommenting it there gives `unknown key light.gate_jobs`. My round 1 nit asked only for it to go above `[machine]`, which was not far enough. Move it above `[light]`, with `mode`.

Evidence: plugins/factory/README.md:762
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F29. [nit] [correctness] the comment says removal in the very next release is ruled out, but `remove_in > current` accepts 1.15.0 while the current version is 1.14.1.

tests/test_machine.py:109: the comment says removal in the very next release is ruled out, but `remove_in > current` accepts 1.15.0 while the current version is 1.14.1. Either reword the comment or assert the minor gap in a way that still holds after 1.15.0 is released.

Evidence: tests/test_machine.py:109
Class: code review, round 4
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F30. [nit] [correctness] the comment says `remove_in` is past the very next release, but `remove_in > current` on 1.14.1 also admits 1.15.0, the release this change ships in.

tests/test_machine.py:104: the comment says `remove_in` is past the very next release, but `remove_in > current` on 1.14.1 also admits 1.15.0, the release this change ships in. `sdlc.py release` would refuse that cut, so either drop the claim or say the release check covers it

Evidence: tests/test_machine.py:104
Class: test review, round 4
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
