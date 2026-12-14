VERDICT: PASS

All three round-1 changes were made, and each new test would fail without the code it covers. Every requirement R1–R16 has a test in the suite or a section in `checks.md`, and the latest gate attempt passed.

## Notes

- NIT: tests/test_machine.py:2593: the `agent` case of R10 can't tell a fit share from a fixed one, since both weights are 1; only the `gate` case proves it {tests S low}
- NIT: plugins/factory/scripts/factory.py:5658: no test fails if `queue[:place]` becomes `queue`, so a step would count the cores of steps behind it (or its own) and two waiting steps could hold each other back; add a case with a `cpu`-waiting ticket behind the step and assert it still starts {tests S med}
- NIT: plugins/factory/scripts/factory.py:5665: the `; CPU is stalled` ending on the waiting line has no test; the stall test's first wait is on load, so it never prints it {tests S low}

**Round-1 changes, all done:**
- **Linux PSI:** `test_on_linux_cpu_pressure_says_stalled` covers 50.00, 49.99 and an unreadable file.
- **Declared cores:** `test_declared_cores_count_above_the_load` covers the wait, the exact fit and a dead hold.
- **A check inside an agent's session:** `test_a_check_inside_an_agent_never_waits_on_cpu` covers it. It asserts the fit weight less what the session holds, and it follows D3 rather than D1.
- **First nit:** the `admitted` assertion now depends on `_children_usage()`, so it is fixed and not raised again.

**New rework code:** the rule that a later step counts the cores of a `cpu`-waiting head has `test_a_later_step_never_overtakes_a_head_waiting_for_cores`. Writing those cores into the ticket has `test_a_step_waiting_for_cores_puts_them_in_its_ticket`.

**`checks.md`** (read, not run): the four sections only read files. I expect each to fail without the change and pass with it. The AGENTS.md check joins lines before it greps, so this round's rewrap doesn't break it.

**The run:**
- **Gate:** `build/round-2.gate.md` (`Scope: round`, `./round-check.sh`), attempt 2, says `Verdict: PASS`, `Exit: 0`, `Tree: unchanged`. Its last 80 lines show no test count.
- **Attempt 1:** it read `2 failed, 5962 passed, 62 skipped`. One failure was the AGENTS.md line width, since fixed. The other was `test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`, where `git commit` exited 128 in the test's scratch repo. It did not recur, and I don't know its cause.
- **My run:** `uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_machine.py -k "cores or cpu or history or admit or lone_step or queue_order or past_its_limit or fixed_share or mid_wait or too_little or fit_weight or declared or inside_an_agent or overtakes or waiting_for"` gave `45 passed`.

The three nits come from reading the code and tests; I ran no mutations.
