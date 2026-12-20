DECISION: READY

**Why:** The change touches only `tests/test_deploy.py`. It adds a `signal.SIGKILL` stand-in of 9 (`raising=False`), and the `posix` case now asserts `groups == [(4321, 9)]`. The code, behaviour and docs reviewers all passed it in round 1, and the round gate is PASS. The behaviour reviewer reproduced the Windows `AttributeError` by deleting `SIGKILL` without the patch, and the test passes with the patch in. The builder also made it go red by swapping the signal sent to `SIGTERM`. No script changed, and the intent's Constraints are met.

**Open items:** None. The code reviewer's one NIT (a `# 496:` tag in a comment at `tests/test_deploy.py:318`) is style only.

**Decisions to confirm:** None. There is no `decisions.md` ledger, so no blocking decision or open default exists.

- SHOWN: The Windows CI job hasn't run on this change. The reviewers simulated Windows on macOS by deleting `SIGKILL`. Main's CI goes green only once the Windows job runs on the landed commit. That job is red on main now, and this fix is meant to clear it.
- PERSON: After landing, check that CI's Windows job on main is green. The person who lands it runs this.

**For the person at ship:** Read the single patch in `test_the_deploy_starts_in_a_group_of_its_own` in `tests/test_deploy.py`. That covers the `signal` import, the `SIGKILL` stand-in, the `killpg` recorder that now keeps `(pid, sig)`, and the new assertion. No published interface is touched.

- IMPACT: none — a test-only fix. Nothing anyone holding the previous release receives has changed.

`notes.md` doesn't exist, so there are no undone items to dispose of.
