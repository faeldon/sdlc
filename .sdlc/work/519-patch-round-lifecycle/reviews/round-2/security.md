VERDICT: PASS

The change kept last round is done: a file the base ignores no longer lands unseen. I found no new Critical or High issue in the reworked paths.

## Notes

**The kept change (`plugins/factory/scripts/landing.py`)**
- `_patch_item()` now drops untracked paths the base ignores. The signal (`patch_unreviewed()`), the `.amended` record and the staging in `_amend_patch()` all read that one list, as does `_patch_plan()` for a first landing.
- I reran round 1's reproduction: an unreviewed patch round on a put-back change that adds only `out/evil.py`, which the base ignores.
  - `land-check` is still clear and `land --by auto` still returns `committed`.
  - `HEAD` no longer holds the file, `.amended` says `none`, and the file stays untracked in the worktree.
  - After the base stopped ignoring `out/`, a second `land --by auto` still didn't commit it.
- `test_a_put_back_changes_unreviewed_patch_is_a_signal` no longer deletes `out/gate.log`. It asserts the file is in neither `HEAD` nor `.amended`.

**The rework's other edits**
- **Tracked files:** a tracked file the base ignores is still named in the signal and still lands, deletions included. This errs the safe way and has a test.
- **Leftover files:** the stray refusal in `_amend_patch()` now exempts only untracked files the base ignores. `_patch_item()` leaves out the same files, so the exemption lets nothing into the commit. The rules come from the base's committed `.gitignore` files, so a change can't widen its own exemption.
- **Git failures:** if `git ls-files` can't be read, the round counts as unreadable and the landing asks. If the base's rules can't be read, nothing is filtered, so the file is both signalled and staged.
- **Other boundaries:** the rework adds no dependency, secret, network call, host command, permission or push.

**What I ran**
- Round 2's gate record reads PASS, exit 0, `Scope: round`. The part of its output it keeps shows no test count.
- Seven named tests in `tests/test_land.py` passed. They cover the put-back signal, a first landing with an ignored path, a tracked file the base ignores, a round done before the first landing, `auto` refused while a round runs, the wait signal and the kept lines.
- The reproduction was a scratch test outside the repo, since deleted. Its first version failed and I didn't see the error in the output I kept. The likely cause is its own prints mixing with the JSON it parsed. The rewritten version, without those prints, passed.
