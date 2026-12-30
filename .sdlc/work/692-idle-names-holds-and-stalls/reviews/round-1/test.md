VERDICT: PASS

Every requirement has a test that fails without it. I read the gate record (`build/round-1.gate.md`, `GATE: PASS`, attempt 1, exit 0). I ran no tests myself.

- The causes and the exact-sum rule are covered by `test_idle_split_names_holds_and_stalls`. Its second half checks that the older causes keep their seconds.
- A gap of exactly ten minutes versus one a minute longer is covered by `test_a_stall_is_a_gap_longer_than_ten_minutes`. The builder broke `>` to `>=` and the test failed.
- A hold and a stall in one gap, and the hold claiming before the stall, are covered in the same test.
- A gap filled by a gate is covered in both stall tests, and by `test_idle_waits_read_the_gates_and_checks_spans` for reading the spans.
- A released hold, a plain hold, a hold with no run after it, and no field for a missing file, a missing `HELD:` line, a missing `SINCE:` or an unreadable `SINCE:` are covered by `test_idle_waits_read_a_holds_span`.
- The trailer's field order and the read-back total are covered by `test_lead_trailer_writes_hold_and_stall_before_rest`. A split without the new causes writes neither field.
- Close's wiring is covered by `test_close_splits_holds_and_stalls_from_the_branch`, and the retrospective's names and per-line shares by `test_holds_and_stalls_are_shared_over_the_lines_that_carry_them`.
- Four existing close fixtures now carry `idle_stall=0`. That checks every older field is unchanged.

## Notes
- NIT: tests/test_modules.py: `test_idle_waits_read_a_holds_span` has no case for an unreadable `RELEASED:` on a hold with a readable `SINCE:`. The code falls back to the next run's start, and a reversion would go unseen. {tests S low}
- No `checks.md` exists. None is needed, because every requirement is a suite test that fails without the code.
- The builder's evidence record shows exit 0 for every command it ran. Its 135-change figure (`rest` from 9,252 to 394 minutes, 4%) is a one-time check and not kept as a test, as the intent asked. I didn't re-run it.
- Gate result: `./check.sh --round --remote`, `Scope: round`, PASS.
