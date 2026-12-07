- KEPT: behaviour: C1: plugins/factory/scripts/landing.py:558: a shipped but uncommitted change shows its checks `passed` even when its latest vouched accept attempt is `FAIL`, so `land --by auto` can commit it. Require the latest attempt to be `PASS` and add the test.

## Notes

I read the code and ran no tests and no gate. The round 4 gate record (`build/round-4.gate.md`) is `PASS`.

Why C1 holds:
- **The condition:** `land_parts()` sets `passed` from `_accept_state(...) == "PASS" or _shipped_uncommitted(...)`. The second half ignores what the latest attempt says.
- **The `FAIL` can be recorded:** `cmd_accept()` has no stage restriction, so it adds a `FAIL` attempt to a shipped, uncommitted change.
- **Nothing else stops it:** `_land_readiness()` adds `accept` to `before` only at `stage: test`. The `auto` refusal therefore depends entirely on the checks signal, which `passed: true` removes. This contradicts R12.
- **The fix keeps the earlier rerun fix:** `_accept_state(where, folder, settled=True) == "PASS"` still lets an `auto` landing whose commit failed be rerun, because its last attempt is the `PASS`.

One related gap that C1 doesn't claim: with `settled=True`, editing `checks.md` or the code after the refused commit, without running `accept` again, would still show `passed`. Closing it would mean keeping the uncommitted build's digest comparable after ship stamps the change. A test that edits `checks.md` and reruns `land --by auto` without `accept` would show whether that matters.
