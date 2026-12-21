VERDICT: PASS

All three changes kept from round 1 were made.

- **R4 `−` side and multiples:** `test_land_check_names_a_line_gone_and_one_changed` asks, removes a `- SHOWN:` note, and asks again. It asserts the exact `0 added, 1 gone` line and `  − Shown at landing: a test may flake`. It then rewords a note and asserts `1 added, 1 gone`, with the `+` line before the `−` line. `test_two_copies_of_an_item_count_as_two` covers two copies becoming one (`0 added, 1 gone`, a `−` line under `How to recover`). It also covers one copy becoming three (`2 added, 0 gone`, two `+` lines). Either test would fail if `surplus()` dropped the `−` side or stopped counting multiples.
- **R3/R4 entry missing `lines`:** `test_a_broken_shown_record_is_a_warning_never_a_refusal` now writes two more records. Each parses with the right top-level keys. One has an entry with no `lines`, and the other has an entry that is a list. For each it asserts `read_shown` returns `None` plus a message naming `LAND_SHOWN`. It also asserts `land-check` exits 0 with `changed` as `None` and a warning. `read_shown`'s `entry()` check does the validating, so `shown_changes` never meets a `KeyError`.
- **AGENTS.md:** a new paragraph says `land-check --asking` records `LAND_SHOWN` in the git common dir through `write_shown()`. It is refused in an agent's session and under autopilot. The "read-only reading" sentence now says "read-only but under `--asking`".

## Notes
- Gate record `build/round-2.gate.md` is green (ends in `✔ Validation passed`). I ran only the three named tests: `-k "gone_and_one_changed or two_copies or broken_shown"` gave 3 passed.
- `checks.md`: I read none and expect none.
- The round-1 nit is still true: the `_signalled` and `_note` helpers sit in the change's own test block instead of sharing `_ready`.
- NIT: tests/test_land.py:7455: `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block {tests S low}
