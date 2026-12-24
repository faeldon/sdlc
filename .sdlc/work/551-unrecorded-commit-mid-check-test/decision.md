DECISION: READY

**Why**
The new `_unmerged` case commits from inside `_step_unrecorded()`'s own `_unmerged()` call, then asserts that close refuses at the branch's move and the branch keeps the commit. The builder and the behaviour reviewer each saw that case go red with the `c.verified` read moved below the check. All three round 1 reviews are PASS, the round gate is green, and `scripts/closing.py` is unchanged.

**Open items**
None. No reviewer raised a CHANGE or a nit, and there is no `notes.md`, so there are no undone items.

**Decisions to confirm**
- SETTLED: D1: the intent's Outcome requires the refusal at the branch's move, and a commit made before the real `_unmerged()` is refused earlier, at `verify` (`scripts/closing.py`, `_step_unrecorded()`). So only committing after the check can pin the order of the read, as `build/round-1.md` reports from trying the Approach's order and `reviews/round-1/code.md` agrees.

**For the person at ship**
- The diff touches only `tests/test_pull_request.py`. Look first at the `during` wrapper in `test_a_commit_after_unrecorded_verified_is_never_lost`. It patches `_unmerged` only while `_step_unrecorded` runs, and commits after the real check returns, which differs from the Approach's wording (D1).
- No published interface is touched.

- IMPACT: none — only a test is added, so nothing anyone receives changes.
