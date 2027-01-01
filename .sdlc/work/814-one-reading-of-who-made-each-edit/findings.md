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

## F1. [important] [correctness] At `stage: test`, the two landings now disagree on the same path, against R4.

plugins/factory/scripts/landing.py:230: At `stage: test`, the two landings now disagree on the same path, against R4. `_ship_args()` counts `owners['after']` as made, so `sdlc.py ship` adds an untracked file a round made and that was edited after the round ended. On a put-back, `unmade_edits()` counts only `owned`, so the same path is refused. Fix: treat `after` the same way on both landings (refuse it at `stage: test` too), or confirm the spec means this difference. Failure scenario: Round 1 creates untracked `gen.txt` and ends with a DONE-TREE, then a person edits `gen.txt`. The first landing runs `ship --add=gen.txt` and commits the unreviewed edit. On a put-back the same state is refused as changed after patch round 1 ended.

Evidence: plugins/factory/scripts/landing.py:230
Class: code review, round 1
Disposition: wrong
Reason: R8 tells `_ship_args()` to add what the reading puts in `owned` or `after`. The old code did the same, through the round's snapshot. `land_unreviewed()` names the edit before the yes, because its hash differs from the reviewed round's, so nothing lands unnamed.
By: code

## F2. [important] [correctness] [correctness] At `stage: test`, when `round_owners()` can't be read (`None`, say a round tree git can't read), `_ship_args(root, folder, None)` counts no round's path as made.

plugins/factory/scripts/landing.py:3546: [correctness] At `stage: test`, when `round_owners()` can't be read (`None`, say a round tree git can't read), `_ship_args(root, folder, None)` counts no round's path as made. An untracked file a done patch round wrote is then refused as "untracked outside the change's folder, not in the build's snapshot: <path>". That refusal comes with `UNSNAPPED`'s plain line, "remove each, or stage it with git add", which tells the person to delete the round's own work. Before this change, `_ship_args()` read the round's snapshot on its own, so it let the file through, and `_patch_plan()` then refused with the unread words ("git couldn't read patch round k's trees or the worktree's"). So an unread reading is still refused, but now with the wrong cause and advice that loses data. The fix: in `_land_step()`, right after `owners = factory.round_edits.round_owners(root, folder)`, refuse while `owners is None` and `patch_unamended()` is non-empty. Use the unread words `_amend_patch()` uses ("git couldn't read its worktree's status or a patch round's records"), with no stray plain line, before `_ship_args()` runs. Do the same on the rerun path at line 3602. Add a `stage: test` case to `test_a_round_tree_git_cant_read_is_never_clean` (it covers only the put-back now): an untracked round file and an unreadable `DONE-TREE:` should give the unread refusal, not the stray one.

Evidence: plugins/factory/scripts/landing.py:3546
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] On a put-back, the landing can tell the person to delete a file the patch round edited and that was reviewed.

plugins/factory/scripts/round_edits.py:148: On a put-back, the landing can tell the person to delete a file the patch round edited and that was reviewed. `mine = (paths | took) - there` drops any path the ask listed as UNTRACKED, even when the round changed it. `unmade_edits()` then names it, and `unmade_said()` words it as 'remove', because it is in neither `owned` nor `after`. 789 R4 avoids exactly this for `after` paths. Fix: leave the refusal as R6 asks, but word a path the round's own diff names like the `after` case, put back rather than removed, or check the wording with the spec. Failure scenario: `notes.txt` is untracked before round 1 opens, and round 1 edits it and ends done. On a put-back, `_amend_patch()` refuses with UNMADE_SAID words telling the person to remove `notes.txt`, and doing so throws away round 1's edit.

Evidence: plugins/factory/scripts/round_edits.py:148
Class: code review, round 1
Disposition: wrong
Reason: R6 asks for exactly this. Its put-back case is refused "in `UNMADE_SAID`'s words", and the spec's case C says "Its content before `k` is no round's".
By: code

## F4. [important] [correctness] A train pair now fails to read because of records that have nothing to do with the pair's rounds.

plugins/factory/scripts/round_edits.py:200: A train pair now fails to read because of records that have nothing to do with the pair's rounds. `round_paths()` for a done round runs `_rounds_made()` over every unamended round before `k`, and `_rounds_made()` returns None when any of them has no readable ask or its trees or snapshot won't read. `_shared_paths()` then returns None, and `_pair_step()` sets the upper round aside with `shared: []`. Fix: build round `k`'s own reading so an earlier round that won't read drops only what it hands on, or say in the set-aside why the reading failed. Failure scenario: The lower change has an older done round from before 789 whose snapshot is missing, plus a done round in this train with a DONE-TREE. The pair's paths don't overlap, but `round_paths()` returns None, so the upper round is set aside anyway and the train loses a round with no real conflict.

Evidence: plugins/factory/scripts/round_edits.py:200
Class: code review, round 1
Disposition: wrong
Reason: this is the designed doubt path (`_pair_step()`: "none when git couldn't compare them, a doubt"). Round k's reading depends on what earlier rounds handed on and on `earlier`, so it can't be read without them. The landing's `round_owners()` would refuse the same records anyway. The scenario, a pre-789 unamended round inside a train, is narrow.
By: code

## F5. [important] [correctness] A paired step can now crash with KeyError or TypeError when one change of the pair has no worktree entry.

plugins/factory/scripts/train.py:1810: A paired step can now crash with KeyError or TypeError when one change of the pair has no worktree entry. `_shared_paths()` reads `trees[name]` and builds `folder` before it checks `newest`. The old code only reached `trees[name]` when `_newest_ask()` had found a tree, and `_newest_ask()` uses `trees.get(name)` and treats a missing or None entry as 'no round'. Fix: return None when `trees.get(name)` is None, before building `folder`, or build `folder` only inside the `if newest` branch. Failure scenario: Both rounds' verdicts read done, but `trees` has no entry for `lower` or `upper` (its worktree is gone or never resolved). `_newest_ask()` returns None, yet `tree = trees[name]` raises KeyError, or `None / ...` raises TypeError. `train --run` dies mid-step instead of setting the upper round aside with `shared: []`.

Evidence: plugins/factory/scripts/train.py:1810
Class: code review, round 1
Disposition: wrong
Reason: the only caller already has both entries. It reaches `_pair_step()` only after `trees.get(name)` is non-None (line 1408). It gets `upper` only when `_paired_above()`'s `_newest_ask(upper)` found a tree. `_pair_step()` itself indexes `trees[upper]` first.
By: code

## F6. [nit] [correctness] `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (the builder flagged this in `notes.md`; it was wrong before this change too)

tests/test_modules.py:1: `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (the builder flagged this in `notes.md`; it was wrong before this change too)

Evidence: tests/test_modules.py:1
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F7. [nit] [correctness] `earlier |= mine` also counts a stopped round's paths that no done round took in.

plugins/factory/scripts/round_edits.py:153: `earlier |= mine` also counts a stopped round's paths that no done round took in. So R6's exemption covers a file a stopped round made that was then edited by hand before round k opened and changed by k. R6's "made by R5" arguably means only what was handed on. It's worth a line in `_rounds_made()`'s docstring saying which reading was meant

Evidence: plugins/factory/scripts/round_edits.py:153
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F8. [nit] [correctness] the rule that a path two rounds made belongs to the later one now applies to rounds with no end tree too (the old code applied it only to rounds with `ends`).

plugins/factory/scripts/round_edits.py:125: the rule that a path two rounds made belongs to the later one now applies to rounds with no end tree too (the old code applied it only to rounds with `ends`). The spec's R3 supports this, but case list A–G doesn't name it. A line in the spec's case list or the docstring would keep the change visible

Evidence: plugins/factory/scripts/round_edits.py:125
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F9. [nit] [contract] when `round_owners()` returns None, `_ship_args()`'s refusal could say the rounds' records wouldn't read instead of calling the files strays, so the board names the real cause

plugins/factory/scripts/landing.py:3546: when `round_owners()` returns None, `_ship_args()`'s refusal could say the rounds' records wouldn't read instead of calling the files strays, so the board names the real cause

Evidence: plugins/factory/scripts/landing.py:3546
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F10. [nit] [context] the new sentence is long and breaks `[review] sensitive` across a line.

plugins/factory/README.md:2415: the new sentence is long and breaks `[review] sensitive` across a line. It reads fine and would be easier to scan if it were split in two.

Evidence: plugins/factory/README.md:2415
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F11. [nit] [correctness] `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (wrong before this change too)

tests/test_modules.py:1: `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (wrong before this change too)

Evidence: tests/test_modules.py:1
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [correctness] `earlier |= mine` also counts a stopped round's paths that no done round took in.

plugins/factory/scripts/round_edits.py:153: `earlier |= mine` also counts a stopped round's paths that no done round took in. R6's exemption can therefore cover a file a stopped round made, edited by hand, then changed by round k. A line in `_rounds_made()`'s docstring should say which reading was meant

Evidence: plugins/factory/scripts/round_edits.py:153
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [correctness] a path two rounds made now goes to the later one for rounds with no end tree too.

plugins/factory/scripts/round_edits.py:125: a path two rounds made now goes to the later one for rounds with no end tree too. The old code did this only for rounds with `ends`. R3 supports it, but the spec's case list A–G doesn't name it

Evidence: plugins/factory/scripts/round_edits.py:125
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F14. [nit] [context] the new sentence is long, and it breaks `[review] sensitive` across a line.

plugins/factory/README.md:2415: the new sentence is long, and it breaks `[review] sensitive` across a line. It would be easier to scan split in two.

Evidence: plugins/factory/README.md:2415
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
