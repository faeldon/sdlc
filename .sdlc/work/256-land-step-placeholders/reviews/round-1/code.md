VERDICT: PASS

I found nothing that needs changing. The single new test passes when run on its own. The gate record `build/round-1.gate.md` says `GATE: PASS`.

This is a Tier 1 change, so there is no `spec.md`. I checked the diff against the Outcome and Approach sections of `intent.md`.

## Notes

- **Correctness:** `_record_land()` now passes every problem through `_placeholders(p, root)` before `land_step_text()` writes it. All the landing steps that write the record go through this one function, and `land_step_text()` is unchanged. A problem can still be empty or already marked, and `_placeholders()` handles both without trouble. The new test covers the repo root and the home directory. It also runs the repo's `forbidden()` scan over the written record and checks that `read_land_step()` reads the lines back.
- **Docs:** the `_record_land()` docstring now says what the change does.
- **Scope:** `landing.py` is untouched, as the intent asked, so the open changes 250 and 252 don't conflict.
- **Done well:** the fix sits in one place, and the test checks both the exact marks and the repo scan.
- PREEXISTING: plugins/factory/scripts/landing.py:1846: `plain` there is the `refusals` value from `closed`. If that value were ever a plain string rather than a list, `_record_land()` would iterate it character by character. I did not check what `closed` returns, so this is only a possible problem, and not part of this change.
- **Tests run:** `tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine`, which passed. I did not run the full gate.
