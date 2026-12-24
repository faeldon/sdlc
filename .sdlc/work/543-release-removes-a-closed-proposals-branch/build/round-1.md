The local release made after a closed pull request now deletes the `sdlc-release` branch it left behind, once the yes has named that deletion. If the branch stays, the report says why and gives the one command that removes it. The 1,045 tests in the spec's six test files pass, lint is clean and the acceptance check passes. I didn't run the whole suite; the gate does that.

**Slices built**
1. **The deletion (R1–R8, R13).**
   - `release --check` reports `leftover`, and the run deletes the branch only when given that key as `--approved`.
   - The deletion uses the existing leased push, so a commit someone else pushed is never lost.
   - The local release is made whatever happens to the branch.
2. **The next proposal (R9–R11).**
   - When the branch is left, only the ref `refs/sdlc/proposed/sdlc-release` is kept. The next proposal then recognises release's own commit, and its question names the commit it replaces.
   - A teammate's commit on top is still refused, and is listed alone.
3. **The nit (R15, R16).** When a release through a pull request fails, any new file `after_bump` staged is removed. Files that were there before the release stay.
4. **The skill and the docs (R12, R14).**

**Broken runs**

For each requirement I broke the code, saw the named test fail on its assertion, then put the code back.
- **R1:** skipped the deletion; `test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it` went red.
- **R2:** ignored other people's commits and swapped the lease for a plain `--force`; all three cases of `test_a_commit_somebody_pushed_is_never_deleted` went red.
- **R3:** dropped the key comparison; both cases of `test_no_branch_is_deleted_without_its_yes` went red.
- **R4:** ignored `git.push` being off; `test_git_push_off_deletes_nothing` went red.
- **R5:** left the command out of `branch_left`; `test_a_remote_that_refuses_deletions_keeps_the_branch` went red.
- **R6:** reported a branch that was already gone, then dropped the "couldn't read" reason; each case of `test_a_leftover_never_stops_a_local_release` went red.
- **R7:** let `--check` fetch; `test_check_of_a_closed_one_writes_nothing` went red in its teammate's-commit case.
- **R8:** ignored the missing pull request number; `test_a_proposal_with_no_pull_request_keeps_its_branch` went red.
- **R9:** deleted the ref instead of keeping it; `test_the_next_proposal_goes_on_after_a_closed_one` went red in its branch-left case.
- **R10:** removed the added words from the question; the same case went red.
- **R11:** accepted any commit when no release is in flight; `test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal` went red.
- **R12:** loosened the skill's rule on when to pass the key; `test_release_deletes_a_leftover_only_on_the_yes_that_named_it` went red.
- **R13:** removed the `git.push` reading from `_leave_proposal()`; `test_only_the_named_steps_push` went red.
- **R14:** proved by `checks.md`, *The docs name the deletion*, so it needs no broken run.
- **R15:** turned the removal off; all four cases of `test_a_failed_proposal_removes_what_after_bump_created` went red.
- **R16:** removed files without checking what was there before; all three cases of `test_a_failed_proposal_keeps_what_may_be_the_person_s` went red.

**A bug found on the last read.** If a proposal stopped between its push and recording it, and the branch then couldn't be read, the ref was dropped instead of kept. I fixed it; `test_a_push_the_record_missed_is_still_release_s_own` failed before the fix and passes now.

**Where the build departs from the spec's design**
- **R16:** a new `.gitignore` written by `after_bump` could expose a file of yours that git had been ignoring, and the spec's rule would then have deleted it. The release now also notes ignored files before the command runs and never removes one of those. `plan.md` says so.

**Left in `notes.md`:** if a proposal replacing a leftover commit is killed between moving the ref and writing its record, the next run refuses that commit, as it does today. Nothing is lost or overwritten.

- PERSON: in a scratch GitHub repo, propose a release, close its pull request, set `land` back to `local` and run `/sdlc:release`; check that the question names the deletion and that the branch is gone from GitHub after a yes, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_release.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 543
$ ! git grep -n -e "only where the repo lands through a pull" -e "both gone with the release, and a" -- AGENTS.md README.md docs scripts skills tests
```

The gate's one failure is fixed. `test_a_leftover_never_stops_a_local_release` took a `monkeypatch` fixture it never used, and `tests/test_suite_shape.py` refuses that. I removed the argument.

Nothing else changed: no script, skill or doc, and what the test checks is the same, so the broken runs from the last report still stand. `plan.md` and `notes.md` are unchanged too.

The failed test now passes, along with the rest of its file and all of `tests/test_release_pull_request.py` (124 tests), and lint is clean. I didn't rerun the whole suite, since the gate does that next. In the failed attempt, this was the only failure among 7,866 passing tests.

## Evidence

```
$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_release_pull_request.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
