A commit made while `--unrecorded`'s checks run is now pinned by a test. `scripts/closing.py` is unchanged. The change is Tier 1 and touches one file, so I wrote no `plan.md`.

**Slice built (one).** `test_a_commit_after_unrecorded_verified_is_never_lost` in `tests/test_pull_request.py` has a third case, `_unmerged`. It commits on the change's branch from inside the `_unmerged()` call that `_step_unrecorded()` makes. It then asserts what the other two cases do: close exits 1, says `delete branch failed`, and the branch still holds the commit. All 3 cases pass, and ruff's check and format are clean on the file.

**Shown to fail.** I moved the `c.verified` read in `_step_unrecorded()` below its `_unmerged()` call. The `_unmerged` case went red on its exit-code assertion: close exited 0 with no refusal. The two older cases still passed, which is the gap nit 2026-12-23-4 describes. I then put the read back.

**One departure from the Approach.** The Approach has the commit made before the real `_unmerged()` is called. I ran it that way and the test failed: the real check sees the commit and refuses at `verify` ("merged without work 001-thing holds"), so close never reaches the branch's move. The Outcome asks for a refusal at that move, so the test commits after the real check has read the branch and before it returns.

- DECISION: [default: spec] Commit after the real `_unmerged()` has read the branch, not before as the Approach says? Going ahead with after unless told otherwise.
  - OPTION: after the real check — meets the Outcome, and fails when the read is moved; departs from the Approach's wording
  - OPTION: before the real check — follows the Approach's wording; close refuses at `verify`, so it can't meet the Outcome or pin the order of the read
  - WHY: only a commit the check didn't see depends on `c.verified` being read first

I left nothing in `notes.md`. The diff changes no count or list that the docs restate.

## Evidence

```
$ uv run --group dev pytest -q tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
$ uv run --group dev ruff check tests/test_pull_request.py && uv run --group dev ruff format --check tests/test_pull_request.py
$ git diff --quiet HEAD -- scripts/closing.py
```
