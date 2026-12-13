VERDICT: PASS

## Notes

- NIT: tests/test_machine.py:1255: no use-row case runs a `ui-agent` hold, so its mapping to `kind` `agent` with weight 2 is unproven {tests S low}

**Kept changes: all made**
- **Portable R5 test:** its first half now uses a stand-in `resource`. It passes with `sys.modules['resource'] = None` set before pytest starts.
- **R6 "slots unchanged":** `_every_slot_free()` takes all 6 slots after both halves. `_hold_all()` asserts each lock, so a leaked slot fails the test.
- **R3 exception path:** `test_a_step_that_raises_is_still_measured` covers both the pooled path and the `need == 0` path, and asserts one row with its `cpu`, `weight` and `nested`.
- **Nested-check `share` nit:** done. The test sets `usable_cores` to 18 and asserts `share == 12`.

**Coverage:** the rework leaves no requirement without a test that would fail without the code. There is no `checks.md` in the change folder.

**The gate's record** (`build/round-2.gate.md`): `GATE: PASS`, `./round-check.sh`, `Scope: round`, exit 0, 731.7 s, tree unchanged. The lines it keeps are plugin validation output, so it shows no pytest count.

**What I ran**
- `uv run --group dev pytest -q -n 2 -p no:cacheprovider` on `test_no_accounting_writes_no_row_and_the_step_runs`, `test_a_step_that_raises_is_still_measured`, `test_measuring_never_changes_a_step` and `test_a_check_inside_an_agent_names_what_its_caller_held` in `tests/test_machine.py`: 5 passed.
- `uv run --group dev python -c "import sys; sys.modules['resource']=None; import pytest; …"` on the portable R5 test and `test_resolve_records_hold_machine_use`: 2 passed.
