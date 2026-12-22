# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-22-3
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] finishing a merged change can silently discard work shipped after the proposal.

scripts/closing.py:2906: finishing a merged change can silently discard work shipped after the proposal. Propose a change, commit to its branch (a second `/sdlc:ship`), and let GitHub merge the old head before the next close. `_read_proposal` then says `merged`, `_covered` returns True (the state isn't `stale`, so `asks` is false), and `_step_shape` runs `git reset --keep <sha>^` in the worktree. That moves the branch off the newer commits, because `--keep` protects only uncommitted edits. `branch -d` then deletes the branch and the worktree is removed. Before any step, refuse (in `_finish` and in `--check`) unless the branch holds what was proposed: its tip is `entry["commit"]`, or the merged `sha^` on a rerun, or the same change after a stopped rebase. `_shipped_again()` alone won't serve on a rerun, since the span past the base is then empty. The refusal should list the unmerged commits and say how to carry them into a new change. `--unrecorded` needs the same guard before `remove worktree`; today only the `update-ref` old value stops it, after the worktree is gone. Add a test that ships again, merges the old head, closes, and fails if the new commit becomes unreachable.

Evidence: scripts/closing.py:2906
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] what the change itself deletes from the main checkout is never shown in PR mode.

scripts/closing.py:3074: what the change itself deletes from the main checkout is never shown in PR mode. `_base_moves` lists only the move from the local base to the remote's (`c.tip`), which at proposal time doesn't hold the change, and the finishing run asks nothing (`asks: false`). A change that untracks and ignores a file (a `.env`, say) therefore removes it from disk at the finishing fast-forward, unannounced, where a local close names it in the question. The spec's preview is "the PR's title and body, then what the fast-forward deletes". When proposing or proposing again, also run `_ff_deletions(c.main, c.tree, c.trunk, c.branch)`, put the result in `report["deletes"]` and the preview's lines, and add a test with a change that stops tracking a file.

Evidence: scripts/closing.py:3074
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `seen.problem = "shape"` is saved only by a non-`--check` run.

scripts/closing.py:2895: `seen.problem = "shape"` is saved only by a non-`--check` run. The skill stops on `--check`'s refusal, so after a squash merge `status` and the board keep the older reading ("waiting on review"), not the wrong-merge line R26 describes; the R26 test writes the record by hand

Evidence: scripts/closing.py:2895
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] on a refresh, `next_entry_ids()` reads `refs/sdlc/proposed/*` through `log --all`, which already holds the id this change was renumbered to, so each refresh of a clashing entry should hand out a higher one.

scripts/closing.py:642: on a refresh, `next_entry_ids()` reads `refs/sdlc/proposed/*` through `log --all`, which already holds the id this change was renumbered to, so each refresh of a clashing entry should hand out a higher one. I inferred this from reading; a test with two refreshes after a clash would settle it

Evidence: scripts/closing.py:642
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [contract] finishing a merged change silently destroys commits made on its local branch after it was proposed.

scripts/closing.py:2906: finishing a merged change silently destroys commits made on its local branch after it was proposed. `_finish()` and `_step_shape()` never compare the local branch tip with the record's `commit`. The state is `merged` whatever `moved` says, so `git reset --keep <merged>^` drops the newer commits, then the worktree is removed and `branch -d` succeeds. I reproduced it: propose, commit a fix locally ("second ship"), and let the earlier version merge, as auto-merge can at any moment. `close --check` then gives `asks: false`, no refusals and no mention of the commit. `close` exits 0 with every step done, no ref holds the commit, and `main` lacks the fix. The branch and worktree reflogs go too, so only a dangling object is left. Fix: before any write, in `_finish()` and in `_check_pr()`'s merged branch, `--unrecorded` included, refuse unless the local tip is `entry["commit"]` or the merged change commit (`sha^`, for a rerun after the reset). List the commits that didn't merge and the way on (keep them on another branch or open them as a new change). Check again right before the reset, and add a test that ships again, merges the earlier proposal and closes.

Evidence: scripts/closing.py:2906
Class: security review, round 1
Disposition: fixed
By: security

## F6. [important] [contract] a deploy or cleanup command that no yes covered can run on the person's machine, which R22 says always asks.

scripts/closing.py:2859: a deploy or cleanup command that no yes covered can run on the person's machine, which R22 says always asks. `_finish()` compares the commands only with `c.shown`, which this same run worked out moments earlier, never with the record's `approved`. If anything fetches the base branch between `--check` and the run (an editor's autofetch, another session), both sides already hold the new command and the guard passes. I reproduced it: a teammate changes `land_deploy`, the PR merges, `--check` says `asks: false` and shows the old deploy, a plain `git fetch` runs, and `close` exits 0 having run the new command. Fix: tie the run to what was asked. For example, `--check` prints a hash of the commands (and whether it asked), the skill passes it to the run, and the run refuses on a mismatch. With no hash passed, refuse unless the commands equal `entry["approved"]`. `_wait()` and `_make_proposal()` should save `approved` only under the same rule. Add the fetch-in-between case to `test_a_changed_deploy_is_asked_again`.

Evidence: scripts/closing.py:2859
Class: security review, round 1
Disposition: fixed
By: security

## F7. [nit] [contract] the auto-merge mutation leaves out `expectedHeadOid`, though core already passes the pushed `sha` to `propose()`, which ignores it; passing it stops auto-merge being turned on over a commit somebody pushed since close's own check

scripts/trackers/github.py:72: the auto-merge mutation leaves out `expectedHeadOid`, though core already passes the pushed `sha` to `propose()`, which ignores it; passing it stops auto-merge being turned on over a commit somebody pushed since close's own check

Evidence: scripts/trackers/github.py:72
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F8. [nit] [contract] a pull request that merges between the drop's read and its withdrawal is no longer listed as open, so `propose()` returns no error and a landed change is recorded as dropped; read `proposal()` again when the withdrawal found nothing open

scripts/closing.py:2964: a pull request that merges between the drop's read and its withdrawal is no longer listed as open, so `propose()` returns no error and a landed change is recorded as dropped; read `proposal()` again when the withdrawal found nothing open

Evidence: scripts/closing.py:2964
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: security

## F9. [nit] [contract] the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open

scripts/closing.py:2532: the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open

Evidence: scripts/closing.py:2532
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: M
Value: med
By: security

## F10. [important] [correctness] R16's "a new `Close` for a moved base alone keeps the first one's measured trailers" has no test that would fail without it.

tests/test_pull_request.py:945: R16's "a new `Close` for a moved base alone keeps the first one's measured trailers" has no test that would fail without it. I replaced `_kept_trailers` in memory with a fresh `measure_change()` and `test_a_second_change_is_refreshed_after_the_first_merges` still passed, because both measurements give the same lines in this fixture. Make a second measurement differ, for example by patching `measure_change` to return a distinct `Sdlc-Totals` line on the refresh run. Then assert that the new `Close` still carries the first one's lines, and that a change shipped again carries the new ones.

Evidence: tests/test_pull_request.py:945
Class: test review, round 1
Disposition: fixed
By: test

## F11. [important] [correctness] R22 says a changed deploy **or cleanup** command always asks, but only a changed deploy is tested.

tests/test_pull_request.py:1408: R22 says a changed deploy **or cleanup** command always asks, but only a changed deploy is tested. No test changes `close_cleanup` after the first yes, so comparing only `deploy` in `_covered()` or in `_finish()` would go unnoticed. Add the cleanup case: propose with `CLEAN`, then change the cleanup command on the base and merge. Assert that the run refuses and runs nothing, and that `--check` then gives `asks: true` with the new command in the question.

Evidence: tests/test_pull_request.py:1408
Class: test review, round 1
Disposition: fixed
By: test

## F12. [important] [correctness] R22's preview is untested where the fast-forward deletes files from the main checkout (Design, *The question*).

tests/test_pull_request.py:1358: R22's preview is untested where the fast-forward deletes files from the main checkout (Design, *The question*). No PR-mode test reads `deletes` or the lines `_base_moves()` adds (`scripts/closing.py:3083`), so the yes could stop naming the deleted files and every test would pass. Propose a change that removes a tracked file and assert that `--check`'s `preview` and `deletes` name it. Also assert that a merged change whose base commit isn't fetched yet says `deletes.unknown`.

Evidence: tests/test_pull_request.py:1358
Class: test review, round 1
Disposition: fixed
By: test

## F13. [nit] [correctness] R2's test asserts no `gh pr` call, but `proposal(None)` goes through `gh api graphql`, so a local close calling it would pass; also assert `not fake.ran("api", "graphql")`

tests/test_pull_request.py:122: R2's test asserts no `gh pr` call, but `proposal(None)` goes through `gh api graphql`, so a local close calling it would pass; also assert `not fake.ran("api", "graphql")`

Evidence: tests/test_pull_request.py:122
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F14. [nit] [correctness] no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised

scripts/closing.py:2862: no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised

Evidence: scripts/closing.py:2862
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: M
Value: med
By: test

## F15. [nit] [correctness] dropping a change that was pushed but has no pull request yet (`_undroppable()` with no `number`), and then closing that drop, has no test through a real stopped run

scripts/sdlc.py:6927: dropping a change that was pushed but has no pull request yet (`_undroppable()` with no `number`), and then closing that drop, has no test through a real stopped run

Evidence: scripts/sdlc.py:6927
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F16. [nit] [correctness] no test gives `proposal_said()` a `mergeable: "conflicting"` reading, only the `problem: "conflict"` one

scripts/sdlc.py:4970: no test gives `proposal_said()` a `mergeable: "conflicting"` reading, only the `problem: "conflict"` one

Evidence: scripts/sdlc.py:4970
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F17. [nit] [correctness] `_part_closed()`'s second case, closed on the base with its worktree still here, has no `pr-check` test

scripts/closing.py:3115: `_part_closed()`'s second case, closed on the base with its worktree still here, has no `pr-check` test

Evidence: scripts/closing.py:3115
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F18. [important] [correctness] the drawer now puts two buttons, "GitHub issue #N" and "Pull request", into `<span id="d-links">`, which has no style.

scripts/board.html:518: the drawer now puts two buttons, "GitHub issue #N" and "Pull request", into `<span id="d-links">`, which has no style. `replaceChildren` (line 1889) adds them with no whitespace between, so the two bordered inline-flex buttons touch and lose the drawer head's `6px 10px` gap. Add `#d-links { display: flex; flex-wrap: wrap; gap: 6px 10px; }` beside `.d-issue` (index-1280x800.png; no screenshot opens a drawer, so this comes from the code)

Evidence: scripts/board.html:518
Class: ui review, round 1
Disposition: fixed
By: ui

## F19. [important] [correctness] a proposed change reads only `waiting on review` in `status` and on the board, with no command.

scripts/sdlc.py:4970: a proposed change reads only `waiting on review` in `status` and on the board, with no command. Only a later `/sdlc:close NNN` can learn that GitHub merged it, and `skills/close/SKILL.md:61` (no number given) and `skills/status/SKILL.md:184` pick changes by their `→ /sdlc:close` line, so both now skip it. Keep "waiting on review" and name the next step, e.g. `waiting on review: /sdlc:close NNN once it has merged`.

Evidence: scripts/sdlc.py:4970
Class: ux review, round 1
Disposition: fixed
By: ux

## F20. [important] [context] it says `Landing` lists each shipped or dropped change waiting on close on a `→ /sdlc:close NNN` line (or `→ /sdlc-factory:land NNN`).

docs/REFERENCE.md:1100: it says `Landing` lists each shipped or dropped change waiting on close on a `→ /sdlc:close NNN` line (or `→ /sdlc-factory:land NNN`). A shipped change with a recorded pull request now prints `→ <what it waits on>  <url>` instead (`_close_line()`), often `waiting on review` with no command. Add that exception after the `/sdlc-factory:land` one, pointing to *Landing through a pull request*.

Evidence: docs/REFERENCE.md:1100
Class: docs review, round 1
Disposition: fixed
By: docs

## F21. [important] [context] it says the deploy record is `deploying` "from the `Close` commit, written under the same lock".

docs/REFERENCE.md:171: it says the deploy record is `deploying` "from the `Close` commit, written under the same lock". Through a pull request, the `Close` commit is made when the change is proposed, and the record is written only after the merge, by a later close's `record landing` step (`_step_record_landing()`). Say so here, and at line 160 say that "after the push (or the nudge)" means after GitHub's merge there, since that run pushes nothing. AGENTS.md:175-176 ("from the `Close` commit, under the same lock") needs the same qualification.

Evidence: docs/REFERENCE.md:171
Class: docs review, round 1
Disposition: fixed
By: docs

## F22. [nit] [context] "`/sdlc:close` renders it a last time … before it removes the folder" doesn't hold through a pull request: the folder leaves in the proposed `Close` commit, and the archive runs after the merge

docs/REFERENCE.md:1611: "`/sdlc:close` renders it a last time … before it removes the folder" doesn't hold through a pull request: the folder leaves in the proposed `Close` commit, and the archive runs after the merge

Evidence: docs/REFERENCE.md:1611
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F23. [nit] [context] "Lead time runs … to the close" could say that it ends at the proposal for a change landed through a pull request, which is only said at line 385

docs/REFERENCE.md:2800: "Lead time runs … to the close" could say that it ends at the proposal for a change landed through a pull request, which is only said at line 385

Evidence: docs/REFERENCE.md:2800
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F24. [nit] [context] "Close asks again only when…" names a re-ship and a changed deploy or cleanup, but `--unrecorded` and a drop also always ask

docs/REFERENCE.md:364: "Close asks again only when…" names a re-ship and a changed deploy or cleanup, but `--unrecorded` and a drop also always ask

Evidence: docs/REFERENCE.md:364
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F25. [nit] [correctness] `_unmerged()` and `_merged_shape()` trust `entry["pushed"]`.

scripts/closing.py:2895: `_unmerged()` and `_merged_shape()` trust `entry["pushed"]`. It is stale if a refresh stops after its push lands but before `_save(pushed=…)`. If GitHub merges before the rerun, a correct rebase merge is refused as having the wrong head, so accepting `entry["close"]` too would fix it. This comes from reading; a stop-after-push refresh test followed by a merge would settle it

Evidence: scripts/closing.py:2895
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F26. [nit] [correctness] the "another deploy or cleanup" refusal says only "close again".

scripts/closing.py:2930: the "another deploy or cleanup" refusal says only "close again". By hand, without `--approved`, running it again refuses again, so the message should name `close NNN --check` and the `approves` it prints

Evidence: scripts/closing.py:2930
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F27. [nit] [contract] when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the next close removes the branch, so no ref holds them (reproduced); name the drop commit's parent instead, so `_unmerged()` still sees them

scripts/closing.py:3024: when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the next close removes the branch, so no ref holds them (reproduced); name the drop commit's parent instead, so `_unmerged()` still sees them

Evidence: scripts/closing.py:3024
Class: security review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F28. [nit] [contract] `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record stay (reproduced; nothing is lost); the `update-ref` expects the record's `commit`, so use the tip read at `verify` as the old value

scripts/closing.py:1816: `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record stay (reproduced; nothing is lost); the `update-ref` expects the record's `commit`, so use the tip read at `verify` as the old value

Evidence: scripts/closing.py:1816
Class: security review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F29. [nit] [correctness] nothing pins that `pull-request.md`'s Step 3 passes `--approved <approves>`; without it a changed deploy is refused after every yes, so assert the flag in this test

tests/test_skills.py:677: nothing pins that `pull-request.md`'s Step 3 passes `--approved <approves>`; without it a changed deploy is refused after every yes, so assert the flag in this test

Evidence: tests/test_skills.py:677
Class: test review, round 2
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test
