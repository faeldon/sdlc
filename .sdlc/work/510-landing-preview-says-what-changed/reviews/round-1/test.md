VERDICT: CHANGES

- CHANGE: tests/test_land.py: R4's `−` side and its counting of multiples have no test that fails without them. `test_land_check_names_a_line_gained_between_two_questions` only adds a note, so `0 gone` and a `  − <Head>: <item>` line are never asserted. Likewise, nothing checks that two copies of one item count as two. Add a test that asks, then removes or changes a `- SHOWN:` note (or has a note repeated twice and then once), asks again, and asserts the exact `N added, M gone` line and the `−` line under the right head.
- CHANGE: tests/test_land.py: R3's pruning and R4's `changed` hold only the entry's `lines` and `asked`, but no test covers a record whose entry is missing `lines`. In `shown_changes`, `entry["lines"]` and `entry['asked']` are read straight from the record, after `read_shown` has checked the shape. Add a case with a record that parses, with the right top-level keys and an entry missing `lines`. It should show that `read_shown` turns it into none plus a warning, not a `KeyError`. If `read_shown` already checks entries, a test must pin that. `test_a_broken_shown_record_is_a_warning_never_a_refusal` only covers a bad top level.

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, `./check.sh --round`, exit 0. The record's tail shows only plugin validation, with no pytest count. I did not rerun the suite.
- R1, R2, R3, R5, R6, R7 and R8 each have a test that fails without them. R7 is checked for both the agent session and autopilot, and for the plain reading still working.
- R4's joined/left/new cases are covered by `test_changed_names_who_joined_and_who_left`. Item grouping and heads are covered by the pure test `test_an_item_carries_its_parts_head`.
- R9 is checked through `PREVIEW_NAMES` in `tests/test_skills.py` and the existing WAIT tests.
- Check `## The docs name the landing's shown record` in `checks.md`: it is sound (three greps, no tree writes, it fails after a revert). It is a short token grep, not a multi-word prose phrase. I did not run it. I expect it to exit 0 once the docs diff is in place.
- NIT: tests/test_land.py: `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block {tests S low}
