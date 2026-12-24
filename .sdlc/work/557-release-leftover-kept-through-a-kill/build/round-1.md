A release proposal killed between making its commit and writing its record no longer makes the next `/sdlc:release` refuse release's own leftover commit. The work is uncommitted in the worktree.

**Tier.** The prompt said Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to its Approach and wrote no `plan.md`, since the change touches one script and its tests.

## What was built

One slice, in `scripts/closing.py`:
- **Order:** the record, which names the leftover as `pushed`, is now written before `refs/sdlc/proposed/sdlc-release` moves.
- **Rerun:** the ref moves in one place in `_propose_release()`, before the push. A rerun that finds its commit already recorded moves the ref there and makes no second commit.
- **Ref failure:** if git refuses to move the ref, the run stops before pushing and says nothing is lost. The next run finishes with the same commit.
- **Checkout:** its files are now put back before the record and the ref are written, so a kill at the ref's move no longer leaves it dirty.

`RELEASE_LIFECYCLE` gained no state.

## Tests

They are in `tests/test_release_pull_request.py`, where 543's leftover tests are, not `tests/test_pull_request.py` as the Approach says. There are nine cases across three tests. For each outcome I broke the code, saw the test fail on its assertion, then restored it:
- **Leftover replaced after a stop:** I moved the ref before the record again. `test_a_proposal_stopped_over_a_leftover_still_replaces_it` went red in three of its four cases, and in `record-True` the rerun was refused, as in the bug.
- **Rerun finishes without a second commit or pull request:** I skipped the ref's move when the commit was already made. The same test went red in `record-False` and `ref-True`, on the ref being at the old commit. `test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun` also went red, because the ref didn't exist.
- **Somebody else's commit still refused:** I made `_release_foreign()` accept any commit. `test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused` went red in all four cases.

With the code restored, the release pull request, release lifecycle, module and nothing-local test files pass (361 tests). I didn't run the full suite.

**Docs:** the change alters no count or list. The one doc that names the ref, `docs/REFERENCE.md`, is still accurate.

## Left in `notes.md`

If a proposal is stopped after its record but before its push, and then asked again on another plan, the question doesn't say it replaces the leftover commit. I read this in the code and didn't run it. It was already so before this change.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_modules.py tests/test_nothing_local.py -q -n 1
$ uv run --group dev ruff check scripts/closing.py tests/test_release_pull_request.py && uv run --group dev ruff format --check scripts/closing.py tests/test_release_pull_request.py && git diff scripts/closing.py && git status --short && git log --oneline -1 && git grep -n "proposed/sdlc-release" -- docs README.md AGENTS.md skills
```

The gate's one failure is fixed. `test_no_test_takes_a_fixture_it_never_uses` had caught that my new `test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun` took `monkeypatch` without using it, so I dropped the argument. The gate's other 8,176 tests passed.

Only that test's signature in `tests/test_release_pull_request.py` changed. `scripts/closing.py` and what the tests assert are as they were, so round 1's broken runs still hold.

I reran all of `tests/test_suite_shape.py` and the leftover and ref tests: 18 passed, and the lint and format checks are clean. I didn't rerun the full suite, since the gate runs again on this.

No decisions to raise, and nothing new in `notes.md`.

## Evidence

```
$ uv run --group dev ruff check tests/test_release_pull_request.py && uv run --group dev ruff format --check tests/test_release_pull_request.py && uv run --group dev pytest tests/test_suite_shape.py tests/test_release_pull_request.py -q -k "suite_shape or leftover or ref_that"
```
