VERDICT: PASS

## Notes

**The two changes kept from round 3 are both done.**
- `plugins/factory/scripts/landing.py:556`: `land_parts()` now marks a change's checks `passed` when the vouched accept record is a current `PASS`, or when `_shipped_uncommitted()` holds (the change is `stage: shipped` and `_commit_failed()` is true). `land_signals()` counts only checks that aren't passed, so the rerun of an `auto` landing whose commit failed is no longer refused. The new test `test_an_auto_landing_with_passed_checks_commits_on_rerun` does what was asked: precheck passes, a commit hook refuses the first `auto` landing, and the rerun makes exactly one commit ending in `Sdlc-Landed: by=auto`. I ran it with the other commit-failed and rerun tests in `tests/test_land.py`: 5 passed.
- `plugins/factory/README.md:177`: the risk-signal list now reads "acceptance checks not already passed on the build as it stands".

**Medium (not a CHANGE):** `plugins/factory/scripts/landing.py:557`. In the shipped-but-uncommitted case, the record only has to be vouched. Its last verdict is never read, so a vouched `FAIL` or `HELD` record also counts as passed. The factory can't reach this through its own path, because `cmd_land` refuses to ship at `stage: test` unless `_accept_state()` is `PASS`. A person can reach it: if they run `sdlc.py ship` by hand and the commit fails, while the record holds a precheck `HELD` (the checks never ran) or a `FAIL`, then a later `land --by auto` would treat the checks as passed and land unattended as `by=auto`. That needs the person's own action outside the factory's flow, and no outside input can trigger it, so it is not a High finding. Fix: in that case also require the record's last attempt to be `PASS`, on any build (`_accept_state(where, folder)` with the build comparison relaxed, or read the last verdict directly). Add a test where a `HELD` record plus a hand `ship` keeps the checks signal.

**Trust boundaries checked:**
- **Commands that run unattended:** `cmd_precheck` runs a check only when every command passes `read_only_command()`. It also needs `stage: build`, a decision in place and a vouched record. Off-list or unreadable checks are recorded as held.
- **Records the script trusts:** `passed` requires `factory.vouched()`, so a record the script didn't write is never read as passed (`test_an_unvouched_pass_is_not_passed`).
- **`_log_train`:** it appends JSON built from the script's own timestamps to a file in the git common dir. No outside input reaches it.

Nothing else in the reworked paths raises a security concern.

**Gate:** `build/round-4.gate.md` is PASS.

- NIT: plugins/factory/scripts/landing.py:553: `passed` is one flag for the whole change, copied onto every check. It is correct today, since the record has one verdict, but a later per-check reader would take it for a per-check result. A comment saying so would help {docs S low}
