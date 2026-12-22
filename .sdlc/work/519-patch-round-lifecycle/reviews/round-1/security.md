VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:1147: `patch_unreviewed()` leaves out every path `_unlanded()` calls one that "can never land", but on a put-back change that path does land. `_amend_patch()` stages all of `_patch_item()`'s paths without that filter. So when an unreviewed patch round adds an untracked file that the base's `.gitignore` ignores and the branch's older one doesn't, no signal names it, and `land --by auto` commits it. I reproduced this: after a round that added only `out/evil.py`, `land-check` gave `clear: true` with no signals, `land --by auto` returned `committed`, and `HEAD` held `out/evil.py`. Code no reviewer or person saw goes into the landing commit, which is the bypass R5 is meant to close. If the round also touched other files, the signal lists those and leaves this one out. The new test misses it because it deletes `out/gate.log` just before `land`. Fix: drop `_unlanded()` paths in `_patch_item()` itself, so the signal, the `.amended` record and the staging share one list and the file stays in the worktree, as `ship --leave` does. Then remove the `unlink()` in `test_a_put_back_changes_unreviewed_patch_is_a_signal` and assert `out/gate.log` is not in `HEAD`. If the amend must stay as it is, don't subtract `_unlanded()` in `patch_unreviewed()`.

- FINDING: spec R5 treats an unreviewed patch round as covered once a later round is reviewed, but a patch round's reviewers are given only that round's own diff, from its `BASE-TREE` (`patch_round.py:539`). If round 1 is unreviewed and changes `a.py`, and round 2 is reviewed and changes only `b.py`, no reviewer is given `a.py`'s change and the landing says nothing. The build follows the spec, and `stage: test` already works this way (456 R17), so this is a gap in the rule, not in this build.

## Notes

**Severity of the CHANGE.** I rate it High, at the low end. It needs three things: a put-back change, a base ignore rule newer than the branch, and a patch round that ran no review. The file still passes the round's gate, and a `[review] sensitive` path would still give its own signal. I hold it because it defeats the landing's approval under `land.auto`, it is reproduced, and the fix is small. The amend's staging was there before this change. The filter that hides the path is new.

**Trust boundaries**
- **Vouched records to the landing's gate (tampering, elevation):**
  - The state still comes only from records the ledger vouches for, and nothing new is stored.
  - The guard fails closed: a state not in `lands` always gives a signal, including one with no words of its own.
  - `--by auto` rechecks the signals in `_land_readiness()`, so a round opened after `land-check` is still refused.
- **Kept lines:** they now clear only on a vouched `done` round. `patch_kept()` changed to match, so the signal can't get stuck after a red gate.
- **Unreadable ask record:** it gives `no snapshot of its last review`, so the landing asks.
- **`status` and the board:** they only read, and with no ledger they show no round. The words hold only a round number and a change id.
- **The person's yes:** `land --by person` still goes ahead while a round runs. The spec chose this ("Ask first"), and the question now carries the wait.
- **Other areas:** no new dependency, secret, network call, host command, permission rule or push. The land skill's WAIT and `allowed-tools` are unchanged.

**What I ran**
- I read the round's gate record: PASS, exit 0, `Scope: round`. The part of its output I read shows no test count.
- `tests/test_land.py`, the four tests for the running, `auto`, put-back and kept-line cases: 4 passed.
- `tests/test_patch_lifecycle.py`: 13 passed.
- The reproduction was a scratch test outside the repo, since deleted. My first attempt used too broad a filter and ran a copy of all of `test_land.py`. It passed its limit and finished in the background, with 6 failures among the copied tests. I didn't look into those: they ran from outside `tests/`, without its `conftest.py`, and the round's gate passed.
