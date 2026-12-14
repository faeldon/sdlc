VERDICT: CHANGES

Most of R1–R16 has a test or a check that would fail without it. Three behaviours could break with the suite still green.

- CHANGE: tests/test_machine.py:2285: R3's Linux branch has no test. If `cpu_reading()` never read `/proc/pressure/cpu`, or always returned `stalled: False` (plugins/factory/scripts/factory.py:5983), every test would pass: `cpu_of()` is tested alone, the reading test sets `darwin`, and the `real_cpu` test only checks that `stalled` is a bool. Add a test that sets `sys.platform` to `linux`, stands in the PSI file's text at 50.0 and at 49.99, and asserts `stalled` is True and then False. A third case, an unreadable file, should give `stalled: False`.
- CHANGE: tests/test_machine.py:2478: R6's `max(load, Σ live holds' cores) + cores ≤ usable_cores()` is not proved for declared cores. In every `machine_slots()` test the wait is driven by the load or `stalled`. The only holds-over-load assertion uses one old hold, estimated from its weight. So ignoring a hold's own `cores`, or using `total =` in place of `total +=` (factory.py:5728), passes. Add a test with two live holds declaring `cores` of 5 and 4, above their weight estimates, and a load of 0:
  - a step measured at 2 waits, saying `9.0 of 10 in use`;
  - with 5 and 3 it starts at once (the `≤` boundary);
  - a dead hold declaring 100 cores doesn't count (R7).
- CHANGE: tests/test_machine.py:2462: no test runs fit admission with `held > 0`, a check inside an agent's session. Passing `None` in place of `change if held > 0 else None` (factory.py:5647), which is decision D1's whole behaviour, passes the suite. So does dropping `- held` from the fit need (factory.py:5568), which R6 requires. Add a test where the step's own change holds an agent slot, another measured step is called with `held=1`, and the reading is over the cores. It should start at once, take `fit_weight() - 1` slots, and say nothing about cores. A second case, where another change also holds, should wait.

## Notes

- NIT: tests/test_machine.py:2623: `if _use_rows(record):` skips the `admitted` assertion whenever no rows are written, including by a bug; condition it on `factory._children_usage() is not None` instead {tests S low}
- NIT: tests/test_machine.py:2593: the `agent` case of R10 can't tell a fit share from a fixed one, since both weights are 1; only the `gate` case proves it {tests S low}

**Well covered:**
- R1 and R2 (percentile, history minimum, cap).
- R4: append with and without a record, the trim, and a failed write.
- R5's four fallbacks.
- R7's lone step, R8's ticket rewrite, R9's head claim and R11's shared clock.
- R12's `read_hold` source pin, and R13's status lines and cause words.

The board's admission split is only checked as text in `machineLine()`, which I accept. R14's test pins unchanged behaviour and can still fail, because a fit need would take the two free slots.

**`checks.md`** (read, not run). All four only read files and leave the tree unchanged. I expect each to fail without the change and pass with it:
- **Factory README:** greps the joined lines for both sections' new wording and the history file.
- **REFERENCE.md:** the same for *The machine's share*.
- **AGENTS.md:** the new policy sentence and the history file.
- **Docstrings:** the new sentences in `step_weight()` and `machine_slots()`.

They stand in for the spec's `test_the_docs_name_admission_by_fit`, which follows the process doc's *Acceptance*.

**The run.** The gate record (`build/round-1.gate.md`, `Scope: round`, `./round-check.sh`) says `Verdict: PASS`, `Exit: 0`, `Tree: unchanged`. Its last 80 lines show no test count.

I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "cores or cpu or history or admit or lone_step or queue_order or past_its_limit or fixed_share or mid_wait or too_little or fit_weight"`: `33 passed, 225 deselected`. The three gaps above come from reading the code and tests; I didn't run mutations.
