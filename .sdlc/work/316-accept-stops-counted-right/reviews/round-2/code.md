VERDICT: PASS

## Notes

The kept change is done. `docs/REFERENCE.md` now says, after the `By: autopilot` clause, that "a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted". That matches `landing_accepts()`, which leaves out only sections carrying one of the three `By:` lines. The reworked sentence introduces no new problem beyond the wrapping nit below.

Both round 1 nits still hold:

- NIT: plugins/factory/scripts/factory.py:8539: `accept` on a shipped change whose commit was refused records the landing step `recheck`, because `_before_commit()` only reads `stage: test`. The rerun now sends the person down this path, so the board shows "acceptance" after the gate for a change not yet committed. Record `checks` when `_commit_failed()` is true as well. {robustness S low}
- NIT: docs/REFERENCE.md:1672: the edited paragraph leaves one line far longer than its neighbours; rewrap it. {style S low}

Done well: the added clause states the limit on older records plainly, in the same paragraph as the figure it qualifies, so someone reading a retrospective will see why old landings can overcount.

What I ran: `git status`, `git diff` and `grep`, and I read the round 2 gate record (`./check.sh`, PASS, exit 0). The part of that record I read shows no test count. I ran no tests, since no finding depends on one.
