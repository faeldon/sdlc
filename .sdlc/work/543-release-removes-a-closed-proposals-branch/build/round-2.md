Both kept changes and the nit are in. The two kept lines were gaps in the tests, not bugs; the nit was a real bug, now fixed. The 951 tests in the five test files I ran pass, and lint is clean. After that test run I only rewrapped one comment in `scripts/closing.py`.

**Kept changes**
- **C1, a teammate's commit is never kept in the ref:** `test_a_commit_somebody_pushed_is_never_deleted` now also checks, in all three cases:
  - the ref still names release's own commit;
  - the next proposal is refused with "never overwrites";
  - the teammate's commit is still on the branch.

  With the reviewer's mutation, `keep = left["sha"] or next(iter(ours), None)`, all three cases went red on the ref assertion.
- **C2, the branch is at `commit` and `pushed` is older:** the new `test_the_ref_keeps_the_commit_that_is_on_the_branch` checks that the ref is the remote's tip and that the next proposal goes on. With `keep = next(iter(ours), None)` it went red, and it was the only one of the seven related cases to fail.

**The nit: whose commits are listed**
- **Confirmed:** with `pushed` unset and a teammate's commit on top, `branch_left` listed the repo's whole history as commits release didn't push.
- **Fix:** the listing now leaves out the record's `pushed`, its `commit` and the local base branch.
- **Different from the suggestion:** `pushed or commit` would still have listed release's own commit when a remake was pushed but never recorded, so I leave out both.
- **Test:** `test_only_their_commits_are_listed` covers a commit on top, a teammate's rebase onto a newer base, and a commit on an unrecorded remake. All three cases failed before the fix and pass now.

`plan.md` lists the new tests and the extra argument to `_others_commits()`. `notes.md` is unchanged, and no doc, skill or count changed this round.

## Evidence

```
$ uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_suite_shape.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
