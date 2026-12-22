All of 534 is built and left uncommitted: with `[git] land = "pr"`, a release now goes through a pull request. My one complete gate run failed on 3 of 8,271+ tests. I fixed those three and they pass by name, but I haven't rerun the whole gate since.

## Slices built

1. **The split.** `cmd_release()` is now a plan, the file steps and the local ending. The three existing release test files pass unedited.
2. **Propose and wait.** The release commit is made off the checkout and pushed as `sdlc-release` alone, with one pull request.
3. **Remake.** If the base moved but the plan is the same, a run updates the pull request without asking. A changed plan asks again.
4. **Finish.** A run tags the merged commit, pushes the tag and removes the branch. Squashes and merge commits are refused, and a change that landed late is asked about.
5. **What is said.** This covers the `--check` questions, the `status` line and `RELEASE_LIFECYCLE`.
6. **Publish.** It pushes a tag the base has moved past, once the remote's base is where the local one is.
7. **Skill, push policy, docs and `checks.md`.**

## Tests, and each requirement's broken run

The new files are `tests/test_release_pull_request.py` and `tests/test_release_lifecycle.py`, plus one test in `tests/test_skills.py`. I broke one line per requirement, saw the named test fail on its assertion, then restored the line; checksums matched after each batch.

- **R1:** made `_base_land()` always say `pr`; `test_a_local_release_is_as_it_was` went red.
- **R2:** read `land` from the checkout instead of the commit; `test_land_is_read_from_the_base_branch_s_commit`.
- **R3:** left the notes out of the commit; `test_the_first_run_proposes_the_release`.
- **R4:** left new files on disk; `test_the_checkout_is_as_it_was_after_a_proposal`.
- **R5:** skipped the "behind" refusal; `test_a_release_that_can_t_be_proposed_is_refused_first[behind]`.
- **R6:** let the leased push take any name; `test_the_leased_push_reaches_the_release_branch_and_no_other`.
- **R7:** treated tags already made as still due; `test_a_finish_stopped_anywhere_is_finished_once`.
- **R8:** ignored an unreadable answer; `test_a_pull_request_that_can_t_be_read_changes_nothing`.
- **R9:** took any plan as agreed; `test_another_plan_is_asked_again`.
- **R10:** tagged the base's tip instead of the merged commit; `test_a_merged_release_is_tagged[after]`.
- **R11:** skipped the subject check; `test_a_merge_in_another_shape_is_refused[squash-squashed]`.
- **R12:** listed no late changes; `test_a_change_that_landed_late_is_never_lost`.
- **R13:** skipped the comparison of files; `test_the_finishing_run_runs_no_host_command[True]`.
- **R14:** left `branch_left` out; `test_a_branch_that_can_t_be_deleted_is_left[theirs]`.
- **R15:** stopped counting a closed pull request as none in flight; `test_a_closed_pull_request_is_proposed_afresh_on_a_yes`.
- **R16:** kept the first tag when the second failed; `test_no_unit_is_tagged_when_one_can_t_be`.
- **R17:** let `--check` write the record; `test_check_writes_nothing_and_words_each_question`. Removing `cases` from the report also turned `test_the_plugin_s_own_cases_are_said_here_too` red.
- **R18:** reworded the skill's `asks: false` rule; `test_a_release_s_pull_request_question_is_the_script_s`.
- **R19:** printed the next-release line as well; `test_status_shows_the_release_in_flight[False]`.
- **R20:** listed the states inline; `test_release_goes_on_by_the_table_s_guards`.
- **R21:** skipped the check of the remote's base; `test_publish_pushes_a_tag_the_base_moved_past[pr-…]`.
- **R22:** proved by `checks.md`, so it needs no broken run. Its commands also fail on the old `REFERENCE.md` and the old `AGENTS.md`.

## Runs

- **Named tests:** 1,193 passed and 1 skipped, across the ten files the spec names plus the two files holding the gate's failures.
- **Whole gate:** 8,271 passed, 3 failed and 109 skipped. The failures were an unused test fixture, a line over 100 columns in `AGENTS.md`, and its architecture section two lines over its limit. After those fixes, `ruff` and the named tests are green.

## Changes to `plan.md`

- **`unreleased` gains `in_flight`,** only while a release waits. Without it, a merged but untagged release reads as `missing`, and the skill would have told the person to tag it by hand.
- **Two of close's refusals became shared helpers,** `_others_commits()` and `_no_rebase_merge()`.
- **`KEPT_APART` has a new row,** because the factory's `holding.py` has its own `release_state()` with a different meaning.

## Left in `notes.md`

If a release's pull request is closed and the release is then made locally, `sdlc-release` stays on the remote. A later release through a pull request refuses it and names the command that removes it.

- PERSON: in a scratch GitHub repo with a protected base and `land = "pr"`, propose a release, merge it with *Rebase and merge*, release again, and check that the tag names the commit the base shows and `sdlc-release` is gone; then repeat with a squash, which should be refused with the tag command, the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_suite_shape.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 534
$ ! git grep -n -e "Six tables" -e "still pushes the base branch" -e "called only by close's" -e "called only by .cmd_publish., and by" -- AGENTS.md README.md docs scripts skills
$ git diff --quiet HEAD -- tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py .sdlc/work/inbox.md
```
