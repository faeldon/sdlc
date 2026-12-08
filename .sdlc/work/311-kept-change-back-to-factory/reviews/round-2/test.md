VERDICT: CHANGES

- CHANGE: tests/test_train.py: no test fails if `_relanded_by_person()` loses either guard (`by != "person"` or `not relanded`), so an `auto` or `autopilot` landing could be recorded as the person's; add one that calls it on a `by=auto` landing commit under a live train entry for each case (an `auto` train and an `autopilot` train with `relanded` true, and a `person` train with `relanded` false) and asserts the message is unchanged, then a `person` + `relanded` case on a `by=autopilot impact=… proposed=…` line asserting only `by=` becomes `person`

## Notes

**Why the CHANGE.** The rework added `_relanded_by_person()` to carry out D2. Only its positive path is tested: R7's end-to-end test, with an `auto` first train and a `person` rerun.
- `test_a_fix_already_made_is_still_a_signal` runs with no train. `train_names()` returns None there, so it never reaches either guard. The builder report's "181 R9 still holds" does not rest on that test for the `relanded` condition.
- I found no test that relands a change under an `auto` or `autopilot` train and asserts its trailer. I checked this by reading and searching the tests, not by mutating the code.
- The `autopilot` rewrite, and keeping the line's other keys, are untested too.

**Rest of the rework.**
- The README's three edits match the code. `test_land_sends_a_kept_change_back_to_its_builder` still has the phrases it pins.
- R7's test now covers the realistic self-approved first landing. It would fail without the rewrite, because close refuses a fix under `by=auto`.

**Checks and runs.**
- The change has no `checks.md`.
- `build/round-2.gate.md` records PASS, `./check.sh` exit 0. The lines it keeps don't include a pytest count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider` on `test_a_kept_change_lands_through_a_fix_at_its_next_landing` and `test_a_fix_already_made_is_still_a_signal`: 2 passed. `git status` listed the same paths afterwards.

**Round 1 nits, all still true:**

- NIT: tests/test_land.py:5043: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer {tests S low}
- NIT: tests/test_land.py:5068: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass {tests S low}
- NIT: plugins/factory/scripts/landing.py:2199: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure {robustness S low}
