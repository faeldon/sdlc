VERDICT: PASS

The kept change and the settled test and docs points are done. The gate passed, so I ran no tests myself.

- The Step 2 paragraph in `plugins/factory/skills/land/SKILL.md` is rewrapped. Lines 190–195 are under 100 columns. The lines still over 100 are the quoted question blocks at 199 and 201, and the long lines at 33–135 that this change didn't touch.
- `AGENTS.md` now has the pointer to `land-check --asking` and `write_shown()` after the factory-state sentences. It also has the "read-only but under `--asking`" qualifier on the `land-check` line.
- The `−` side and the counting of multiples are covered by `test_land_check_names_a_line_gone_and_one_changed` and `test_two_copies_of_an_item_count_as_two`. Both assert the exact `N added, M gone` line and the `−` lines under the right head. They fail if the `−` side or the multiples counting is removed.
- `test_a_broken_shown_record_is_a_warning_never_a_refusal` now has records that parse with the right top-level keys. One has an entry with no `lines`, and one has an entry that isn't a dict. Each must give no record plus a warning, never a `KeyError`.

## Notes
- The gate record `build/round-3.gate.md` reads `GATE: PASS`, `Scope: round`, exit 0, 388.5 seconds. The excerpt I read had no pytest count and showed `claude plugin validate` passing. I did not run any test of my own.
- `checks.md` is not part of this round, so I have no check to report on.
- NIT: tests/test_land.py:7458: `_signalled` and `_note` could be shared with the existing `_ready` helper at line 446 instead of defined in the change's block {tests S low}
