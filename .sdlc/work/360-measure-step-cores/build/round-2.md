I addressed all six kept changes from round 1 and both nits. The touched tests pass, including all 161 in `tests/test_machine.py`, and ruff is clean. I didn't rerun the whole suite; the gate will.

**Kept changes**
- **code, `tests/test_machine.py:1366` (portable R5 test):** its "with the accounting, a row" control now uses a stand-in `resource` with two `_Usage` readings, as suggested. It no longer depends on the real module, so it passes the same way in CI's Windows job.
- **test, `tests/test_machine.py:1366` (same test):** fixed by the same change.
- **test, `tests/test_machine.py:1405` (R6 "slots unchanged" couldn't fail):** the `ui-agent` probe is gone. A new helper, `_every_slot_free()`, takes every slot of the 6-slot pool, and runs after both halves of the test: the unwritable row and the raising reader.
- **test, `tests/test_machine.py:1328` (R3 had no exception leaving the block):** new test `test_a_step_that_raises_is_still_measured`, run on both paths: the pooled one, and the one that takes nothing because `held` covers the gate's weight. It raises inside `machine_slots(..., record=...)` under `pytest.raises`, then asserts one row with its `cpu`, `weight` and `nested`. To prove it can fail, I swapped the no-pool path's `try/finally` for a plain call after `yield`: that case failed and the pooled one still passed. I then restored the file from a copy.
- **docs, `plugins/factory/README.md:352`:** now reads "Every step with a change folder, whether it waited or not, also adds a row to the change's `runs/machine-use.jsonl` as it lets its slots go…".
- **docs, `docs/REFERENCE.md:2179`, and the README:** both now say a change with no `runs/` folder gets no row. A `check` on a change built by hand leaves its folder as it was, unless it had to wait for the machine; then its wait row has already made `runs/`.

**Nits**
- `cmd_check()`'s docstring now says it writes only the machine's own records (its wait and use rows, into a factory run's `runs/`), not "writes nothing".
- The nested-check test now sets `usable_cores` to 18 and asserts `row["share"] == 12`.

**Other files:** `plan.md`'s R3 line now names the new test; `notes.md` is unchanged, with the same two open items.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff format tests/test_machine.py plugins/factory/scripts/factory.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 1 tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs tests/test_machine.py::test_a_check_inside_an_agent_names_what_its_caller_held tests/test_machine.py::test_measuring_never_changes_a_step tests/test_machine.py::test_a_step_that_raises_is_still_measured tests/test_machine.py::test_a_failed_or_timed_out_step_is_measured tests/test_metrics.py::test_docs_name_the_use_record
$ uv run --group dev pytest -q -n 1 tests/test_machine.py
