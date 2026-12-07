VERDICT: PASS

The rework made the one change kept from round 4.

## Notes

- **Kept change, now made (`plugins/factory/scripts/landing.py:558`):** before, a change that was shipped but whose commit failed showed its checks as `passed` even when the latest `accept` had failed. Now that path also needs the latest attempt to be `PASS` (`_accept_state(where, folder, settled=True) == "PASS"`), and it still needs the accept record to be vouched. So a `FAIL` recorded after the refused commit leaves the checks unpassed, and `auto` is refused. The new test `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed` covers this. The fix from earlier still holds: an `auto` landing whose commit failed lands on rerun (`test_an_auto_landing_with_passed_checks_commits_on_rerun`).
- **Trust boundary:** what decides whether a landing can approve itself is the vouched accept record plus `_commit_failed()`. That check reads `HEAD`'s message and `HEAD`'s `intent.md`, so a change a person shipped and committed by hand never counts as uncommitted. The settled read can't be reached by an unvouched record.
- **Medium, Info:** on the shipped-but-uncommitted path, the settled read ignores whether `checks.md` changed after ship stamped the change. Someone would have to edit `checks.md` after the commit failed and then rerun `land --by auto` without running `accept`. The edited checks would then show as passed, though never run. Both the edit and the rerun are the change's own actor in its own worktree, and the train still gates its tip, so this isn't exploitable from outside. If you want it closed, record the `checks.md` digest in the attempt and compare it on this path.
- **Checked and ran:** I read the reworked region, `_accept_state()`, `_shipped_uncommitted()` and `_commit_failed()`, and the gate record `build/round-5.gate.md` (PASS). I ran `pytest tests/test_land.py -k "refused_commit or commits_on_rerun or unvouched_pass"`: 4 passed.

- NIT: plugins/factory/scripts/landing.py:553: `passed` is one flag for the whole change, copied onto every check. It is correct today, since the record has one verdict, but a later per-check reader would take it for a per-check result. A comment saying so would help {docs S low}
