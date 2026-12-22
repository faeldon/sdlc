All 11 kept changes and all five nits are done, along with D6. The full gate passes, everything is uncommitted, and `HEAD` is still `2e006de7`.

## Kept changes
- **C1 and C3 (lost commits):** close now refuses to finish, `--unrecorded` included, when the branch holds work the pull request merged without. It checks in `--check`, before the run's first write, and again right before the branch moves. The refusal lists the commits and gives the commands that keep them.
    - I compare against the commit close last *pushed*, not the record's `commit` as the reviewers suggested. A stopped refresh can move `commit` past what actually merged.
- **C2 (deleted files):** the question's preview and `deletes` now name the files the change itself removes, from the first question on.
- **C4 (uncovered command):** `--check` prints `approves`, a key to the commands its question names, and the run takes it as `--approved`. A finishing run refuses any deploy or cleanup no yes named, whoever fetched it. Waiting and refreshing no longer record new commands as approved.
    - **By hand:** closing a merged change without the key now refuses if its deploy or cleanup was never approved.
- **C5 (trailers):** a new test makes a second measurement differ, so a refresh that measured again would fail.
- **C6 (cleanup):** the changed-command test now covers a deploy and a cleanup, each with and without a fetch in between.
- **C7 (preview):** a new test covers both kinds of deleted file, and `deletes.unknown` in the stale and merged states.
- **C8 (drawer):** the two buttons now have the drawer head's own gap. I haven't seen it in a browser.
- **C9 (next step):** the line now reads `waiting on review: /sdlc:close NNN once it has merged`. The close and status skills pick it up.
- **C10 and C11 (docs):** `docs/REFERENCE.md` and `AGENTS.md` are corrected as asked.

## Nits
- **Wrong merge:** a finishing run now spots it before moving anything and records it, so `status` and the board say so. `--check` still writes nothing, so the skill also runs plain `close` after that refusal.
- **Auto-merge:** it now names the commit close pushed.
- **Drop:** close reads the pull request again when it finds none open to withdraw.
- **Tests:** a local close is now checked for making no GraphQL call, and a drop after a stopped first run has a test.

## Decisions
- BUILT: D6: with auto-merge refused or off, `status` and the board say `waiting on review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close NNN`.

There are no new decisions.

## Proof the tests can fail
I made 17 breaks in a scratch copy, since deleted, and each turned its test red:

| What I broke | Test that went red |
|---|---|
| R19, R20: the lost-work check in the run, then in `--check` | `test_a_commit_that_never_merged_is_never_lost` |
| R19: the second look before the branch moves | `test_a_commit_made_while_it_finishes_is_never_lost` |
| R19: allowing the same change on another base | `test_a_refresh_stopped_before_its_push_still_finishes_what_merged` |
| R22: the change's own deletions, then the "not fetched" note | `test_the_question_names_what_leaves_the_disk` |
| R22: comparing with the run's own reading, then only the deploy | `test_a_changed_command_is_asked_again` |
| R22: a waiting run approving commands | `test_a_run_that_waits_approves_nothing_new` |
| R16: a refresh measuring again | `test_only_another_ship_measures_the_change_again` |
| R26: the named step, then the auto-merge wording | `test_status_and_the_board_say_what_a_proposed_change_waits_on` |
| R20, R26: recording a wrong merge | `test_a_wrong_merge_is_refused_then_finished_unrecorded` |
| R5: naming the pushed commit | `test_auto_merge_is_only_for_the_commit_close_pushed` |
| R21: reading again after an empty withdrawal | `test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop` |
| R21: dropping a change pushed but not proposed | `test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped` |
| R2: a local close that reads GitHub | `test_a_local_close_stays_local` |

The button gap and the doc lines are covered by `checks.md`, not suite tests.

## Tests run
- **Full check:** 8,084 passed, 109 skipped.
- **Pull request, lifecycle and feature-map tests, by name:** 166 passed, 1 skipped.
- **Acceptance checks:** all three passed, including the new one for the button gap.

`plan.md` has a new section on this round's changes. `notes.md` is unchanged, with three open follow-ups.

- PERSON: run the eight-step trial on a scratch GitHub repo in the spec's Verification, the maintainer. No test here reaches GitHub itself, including whether it accepts auto-merge with the commit named.
- PERSON: run or skip the close, drop and status skills' paid cases (`sdlc.py run-cases`), the maintainer.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527
$ uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_feature_map.py
$ uv run --quiet --script scripts/sdlc.py accept 527
$ ! git grep -n "changes with a .→ /sdlc:close" -- docs README.md AGENTS.md skills plugins/factory/README.md
$ git grep -n "waiting on review" -- docs README.md AGENTS.md skills plugins/factory/README.md scripts
$ git grep -n "from the .Close. commit" -- docs README.md AGENTS.md skills plugins/factory/README.md scripts
```
