VERDICT: PASS

The change fixes the runner-environment leak and adds the three missing cases, all in `tests/test_machine.py`. `factory.py` is untouched.

## Notes
- Correctness: `test_a_sessions_bash_timeouts_make_room_for_the_wait` now takes a `runner` parameter. It clears both variables with `delenv(raising=False)`, using `factory.BASH_TIMEOUTS`, before it sets each case's own values. All three cases run once with nothing set and once with both variables set to other values (`7` and `8`). That proves the fix for the `{}` and unreadable-value cases.
- The two new `plain` captures (`plain runs under default`, `plain refused under bypass`) each expect None, one per condition. The new `test_a_claude_newer_than_the_finding_keeps_it` runs in `auto` and `bypassPermissions`. It uses a version one patch past `RULES_MATCH_FROM` and an `allow` rule, so `==` in place of `>=` would fail it.
- Evidence: the builder ran a mutation check, which I couldn't repeat. Each wrong condition made its own new test fail, and `factory.py` was restored afterwards.
- The gate's record shows attempt 1 red on a flaky `tests/test_retro.py` test, which passed alone. Attempt 2 is green, with the whole suite and `claude plugin validate --strict` passing. The builder raised that flake as D1, and it isn't part of this change.
- I ran no tests and no gate. The shell was refused slots at first, then worked for read-only commands. I read the diff, the intent and the gate record.
- Done well: the red-first evidence and the mutation proof for each new case.
