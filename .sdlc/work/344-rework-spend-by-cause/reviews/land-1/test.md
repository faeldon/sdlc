VERDICT: PASS

## Notes

- NIT: tests/test_retro.py:4981: no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested {tests S low}

**Requirements:**
- R1 to R7, R9 and R10 each have a named test that would fail without the code.
- R8 rests on the existing cost tests and `test_rework_causes_change_no_other_cost_figure`. The only edit to an existing test adds the new coverage line's name.
- R11 rests on `tests/test_modules.py`, with the new names listed.
- R12 rests on the `_state(root) == before` assertion.

**Landing conflict resolution:** both sides are still there, and tests cover the merged behaviour.
- The version table still follows the tier table (342's `test_the_cost_section_shows_the_split_by_plugin_version`).
- `Rework by cause:` still sits right after the waste line (`test_the_report_shows_rework_by_cause`).
- The diff against the rebase base only adds to `_cost()`, and the docstrings and `REFERENCE.md` describe both changes.

**checks.md:** the change has none.

**Gate record** (`build/land-1.gate.md`): `GATE: PASS`, `Command: ./check.sh`, `Exit: 0`, `Tree: unchanged`, 686.6 seconds. Its last 80 lines show only plugin validation, so it gives no test count.

**Tests I ran** (5 passed in 80.82s):

`uv run --group dev pytest -q tests/test_retro.py::test_the_report_shows_rework_by_cause tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_report_says_how_far_cost_and_waste_rest tests/test_retro.py::test_retro_splits_rework_spend_by_cause 2>&1 | tail -15`
