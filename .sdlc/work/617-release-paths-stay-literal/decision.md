DECISION: READY

**Why:** Every Outcome item is built and has a test that failed on the old code. The code, test, security, behaviour and docs reviewers all returned PASS in round 1, and the gate record is `GATE: PASS`. The open question about `factory.py`'s `_git_call()` is left out because it is on no release path, and the intent allows that. The one finding, the docs nit about the "(617)" tag, was marked minor and is not worth filing.

**Open items:** None. No CHANGE is open.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking decision or default is open.

- SHOWN: `scripts/closing.py` is a `[review] sensitive` path, and this change closes a real leak. A tracked file named `*` or `[ab]` that `after_bump` changed could stage an ignored `secret.env`, and the release would push it. The review panel ran in full, and the security reviewer checked the fix against the remote branch's tree.
- SHOWN: `_git()` now sends git's stderr to `DEVNULL` instead of decoding it leniently. This differs from the Approach's wording, which allowed lenient decoding or bytes. No caller read that stderr, and stdout and the memo are unchanged.
- SHOWN: `_restore_release()` at `scripts/sdlc.py:10915` still hands `report["files"]` to `ls-tree` without `--literal-pathspecs`. The security reviewer checked in a scratch repo that `ls-tree` matches by literal prefix, so this call can't over-match. It is Info only.
- SHOWN: The flag on `_release_unready()`'s `ls-tree` has no test that fails without it. Git matches a name exactly before treating it as a pattern, so that list can't differ. The flag is there for consistency.

**For the person at ship:**
- Look first at `scripts/closing.py` around line 4090, the proposed release's separate-index build, and at `commit()` and `_put_back()` in `scripts/sdlc.py`.
- Then look at `_git()`'s stderr handling and at `_handoff()`'s two prints.
- No published interface is touched.

- IMPACT: patch — a release no longer stages or pushes files a glob-named path matched by accident, and the other fixes only stop a crash on non-UTF-8 names. Nothing anyone receives changes.

- UNDONE: `plugins/factory/scripts/factory.py`'s `_git_call()` decodes git's stderr strictly as `_git()` did. It is on no release path, so the intent's open question leaves it out here. It could take the same fix if one of its callers ever passes a name that isn't UTF-8. → nit: plugins/factory/scripts/factory.py: give `_git_call()` the same stderr handling as `_git()` {code S low}
