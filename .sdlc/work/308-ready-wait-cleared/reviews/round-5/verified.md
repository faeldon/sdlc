- KEPT: behaviour: C1: plugins/factory/scripts/landing.py:558: after a refused commit, editing `checks.md` without running `accept` still shows the checks `passed`, so `land --by auto` commits with a command that never ran. Require the `PASS` to match `checks.md` and the build as they stand, and add the test.

## Notes

I read the code and ran no tests and no gate. The round 5 gate record (`build/round-5.gate.md`) is `PASS`.

Why C1 holds:
- **The condition:** for a shipped, uncommitted change, `land_parts()` calls `_accept_state(..., settled=True)`. That skips the `Build:` comparison, the only place a `checks.md` edit would show.
- **No other signal catches it:** `land_unreviewed()` leaves out the change folders, so an edited `checks.md` raises nothing. An edited code file would at least raise `unreviewed`.
- **No other refusal catches it:** `_land_readiness()` adds `accept` to `before` only at `stage: test`, and the `_commit_failed()` branch of `cmd_land()` doesn't check the checks again.
- **Requirement:** R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. D3 only drops the signal for checks that passed.
- **Not a repeat:** the round 4 change was about a recorded `FAIL`. My round 4 note named this gap but didn't claim it.
- **The new test doesn't cover it:** `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed` runs `accept` after the edit.

For the rework, none of this tried:
- `accept_build()` returns `landed_build()` for any stage other than `build` or `test`. If it keeps the uncommitted digest while the commit has failed, `settled=True` is no longer needed in `land_parts()`. An `accept` run after the refused commit would then record that same digest.
- The existing behaviour must still hold: a plain rerun after a refused commit, with nothing edited, commits as `by=auto`.
