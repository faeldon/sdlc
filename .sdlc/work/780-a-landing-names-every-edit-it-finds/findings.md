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

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] A proposal's `fixes_unknown` note is kept only when this run gets through `close` and writes the train state.

plugins/factory/scripts/landing.py:4358: A proposal's `fixes_unknown` note is kept only when this run gets through `close` and writes the train state. If the run is killed after close proposed the change but before `write_train`, the rerun takes the 'proposed already' path (`stand is not None`). That path records `proposed` from `--check` and waits, and no `fixes_unknown` is ever stored. The finishing run then has nothing to name, and the finishing close doesn't compute it again. The same loss happens when close proposes but exits non-zero, because the refusal emit drops `closed`'s note. Fix: in the already-proposed path, read `fixes_unknown` from close's record (or from `--check`'s output) into `mine`, and carry it on the refusal path too. Failure scenario: Register on GitHub issues, and the bug the change fixes is missing there. `land --close` runs `sdlc.py close`, which proposes the PR and reports `fixes_unknown`. The process is killed before `write_train`. The rerun records the proposal from `--check`, and the later merged run's JSON has no `fixes_unknown`, so the person is never told the bug's details were lost.

Evidence: plugins/factory/scripts/landing.py:4358
Class: code review, round 1
Disposition: wrong
Reason: the defect is real. Close stores the note nowhere (`closing.fix_trailers()` only fills the report it is handed), and the "proposed already" path and the refusal emit drop it. But both cases are rare: a kill in a window of a few lines, or a close that proposes and still fails. The only loss is a note in the final report; no run stops on it, and the `Sdlc-Fixes: … unknown` trailer is still committed. The fix suggested, reading it from close's record, has nothing to read today. Carry it to notes.md.
By: code

## F2. [important] [correctness] `unmade_edits()` takes a round's paths from `_patch_item()`.

plugins/factory/scripts/landing.py:3797: `unmade_edits()` takes a round's paths from `_patch_item()`. That function drops any path the index no longer tracks and the disk no longer holds (`paths = [p for p in paths if p in tracked or … (root / p).exists()]`). So when a patch round deletes a file with `git rm`, or moves one with `git mv`, the deleted path (or the move's old path) is left out of `made`. `_status_entries(olds=True)` still lists it as `D ` (or as the `R` entry's old path), so the landing names the round's own deletion as "made by none of its patch rounds", and `land`, the train's first step and `land --patched` all refuse it with "remove each", which a deletion can't act on. Before this change, `_amend_patch` amended it in, because an amend commits whatever is staged, so this is a regression for that case. Fix: build `made` from the round's whole diff (`factory.patch_round._patch_diff(root, ask["base"])[1]`), not from `_patch_item()`'s filtered `paths`. Add a test in which a round runs `git rm` on a tracked file outside the folder and the change still lands on the yes.

Evidence: plugins/factory/scripts/landing.py:3797
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `cat-file --filters` runs each path's smudge filter.

plugins/factory/scripts/landing.py:1266: `cat-file --filters` runs each path's smudge filter. Under Git LFS that can reach the network, or fail when the object is missing. A failure reads as `deleted`, so the path then shows as unreviewed. That is the safe direction, but the docstring could say a smudge failure reads as a change.

Evidence: plugins/factory/scripts/landing.py:1266
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F4. [nit] [correctness] the rewrapped line ("with close's two ways on, nothing put back.

plugins/factory/README.md:283: the rewrapped line ("with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes") runs past the file's ~100-column wrap.

Evidence: plugins/factory/README.md:283
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F5. [nit] [correctness] `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset.

plugins/factory/scripts/train.py:1460: `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset. That means one `git status` plus each unamended round's diff each time. The reading's git-call bound test is in the gate and passed, so this is fine as it is, but a memo would keep the reading cheap if trains grow.

Evidence: plugins/factory/scripts/train.py:1460
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F6. [nit] [correctness] the "unread" branch of the new signal (`unmade_edits()` returns None while `unreviewed` isn't) has no test.

tests/test_land_base.py: the "unread" branch of the new signal (`unmade_edits()` returns None while `unreviewed` isn't) has no test.

Evidence: tests/test_land_base.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F7. [nit] [correctness] no test covers a rename's old path counting as an edit, though `unmade_edits()` says it does.

tests/test_land_base.py: no test covers a rename's old path counting as an edit, though `unmade_edits()` says it does.

Evidence: tests/test_land_base.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F8. [nit] [context] plugins/factory/README.md:~279: the new `fixes_unknown` sentence leaves the next line far past the usual wrap width, because it was added without rewrapping.

plugins/factory/README.md:~279: the new `fixes_unknown` sentence leaves the next line far past the usual wrap width, because it was added without rewrapping.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [correctness] `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset, which costs one `git status` plus each unamended round's diff each time.

plugins/factory/scripts/train.py:1460: `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset, which costs one `git status` plus each unamended round's diff each time. The git-call bound test passes, so it is fine as it is. A memo would keep the reading cheap if trains grow.

Evidence: plugins/factory/scripts/train.py:1460
Class: code review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F10. [important] [correctness] The rework now reads `made` from each round's live diff, `_patch_diff(root, ask["base"])`, which compares the round's opening tree with the worktree as it is now.

plugins/factory/scripts/landing.py:3797: The rework now reads `made` from each round's live diff, `_patch_diff(root, ask["base"])`, which compares the round's opening tree with the worktree as it is now. That clears the round's own `git rm`, as last round asked. But it also counts any tracked file deleted after the round ended as the round's own. The signal doesn't catch it either: `patch_unreviewed()` still takes `_patch_item()`'s filtered paths, which leave out a path that is neither in the index nor on disk, so a deletion is never hashed against the round's snapshot. So a staged deletion nobody reviewed gets through the change's own control. Someone runs `git rm` on a test, a guard or a CI file in a put-back change's worktree after its patch round is reviewed. `unmade_edits()` returns `[]`, `patch_unreviewed()` returns `[]`, no signal is raised, and with `land.auto` or autopilot the batch counts as clear and lands itself. The amend commits the deletion. Round 1's code named and refused this. A modification made the same way is still caught as `changed since its last review`, so only deletions get through. That breaks the intent's Outcome ("No staged edit reaches a landing commit through a patch round that didn't make it… Such a batch is never clear"). Fix: count a deleted path as the round's only when the round's vouched end snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()` at `_record_patch_end`) already had it gone. Or put the round's deletions into the set `patch_unreviewed()` hashes, with the snapshot recording a deleted path as `deleted`, so a reviewed deletion clears and a later one is named. Add a test: a done, reviewed patch round edits README.md; afterwards `git rm` deletes a tracked file outside the folder. The landing should then name the deleted path and refuse to land it.

Evidence: plugins/factory/scripts/landing.py:3797
Class: security review, round 2
Disposition: fixed
By: security

## F11. [nit] [context] plugins/factory/README.md:~114 (the line starting "with close's two ways on, nothing put back.

plugins/factory/README.md:~114 (the line starting "with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes"): the new `fixes_unknown` sentence leaves this line far past the usual wrap width, because it was added without rewrapping.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [correctness] `cat-file --filters` runs each path's smudge filter.

plugins/factory/scripts/landing.py:1266: `cat-file --filters` runs each path's smudge filter. Under Git LFS that can reach the network or fail. A failure reads as a change, so the path shows as unreviewed, which is the safe direction. The docstring could say so.

Evidence: plugins/factory/scripts/landing.py:1266
Class: code review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [correctness] `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset.

plugins/factory/scripts/train.py:1460: `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset. That costs one `git status` plus each unamended round's diff each time. A memo would keep it cheap if trains grow.

Evidence: plugins/factory/scripts/train.py:1460
Class: code review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F14. [nit] [contract] `_gone_unmade()` looks up the base branch and the fork once per round that has a deleted path.

plugins/factory/scripts/landing.py:3822: `_gone_unmade()` looks up the base branch and the fork once per round that has a deleted path. With several rounds and a deletion in each, that repeats the same git calls. Look them up once in `unmade_edits()` and pass them in.

Evidence: plugins/factory/scripts/landing.py:3822
Class: security review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F15. [nit] [correctness] the "unread" branch of `unmade_edits()` (it returns None) has no test, and neither has `_gone_unmade()` returning None for a missing or unvouched snapshot.

tests/test_land_base.py: the "unread" branch of `unmade_edits()` (it returns None) has no test, and neither has `_gone_unmade()` returning None for a missing or unvouched snapshot.

Evidence: tests/test_land_base.py
Class: test review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
