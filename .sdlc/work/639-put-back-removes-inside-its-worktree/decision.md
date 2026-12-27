DECISION: READY

**Why:** The one slice in `train.py` meets every Outcome line. A put-back no longer follows a symlinked parent and no longer crashes on a directory. `_clear()` checks every path before it removes any, and `_give_back()` says it couldn't give them all back. All five reviewers passed it with no Critical, High or Medium findings. Both new tests were broken on purpose in round 1 and went red, and the gate passed. `notes.md` doesn't exist, so nothing is undone.

**Open items:** None. The four nits are minor, and `findings.md` records each with a disposition.

**Decisions to confirm:** None. D1 and D2 are builder `finding` lines about the gate mirror's budget. They ask nothing of the build.

- SHOWN: The gate mirror's Actions budget runs out today, 2026-12-27 (D1 and D2). About $163 more would last to 2027-01-01. After that, round gates fall back to this machine.
- SHOWN: `train.py` is a sensitive path, so the full review panel ran. Its test and behaviour reviewers ran tests only. They did not run `train --eject` or `train --stop` against a live train.
- SHOWN: Two branches have no test: the `OSError` catch in `_remove_left()` and a left path whose parent is a regular file. The test reviewer filed this as a low nit, and the intent didn't require tests for them.

**For the person at ship:** Look first at `_left_refusal()` and `_remove_left()` in `plugins/factory/scripts/train.py`, then at the two new tests in `tests/test_train.py`. The change touches no published interface. No git call names the base branch.

- IMPACT: patch — a put-back is safer and names its refusal instead of ending in a traceback, and nothing anyone receives has changed.
