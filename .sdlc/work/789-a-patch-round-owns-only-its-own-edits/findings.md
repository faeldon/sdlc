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

## F1. [important] [correctness] If `_amend_patch` stops part way, the rerun refuses the stopped round's edits that the first run would have landed.

plugins/factory/scripts/landing.py:3867: If `_amend_patch` stops part way, the rerun refuses the stopped round's edits that the first run would have landed. The function amends one round per commit. On the rerun, `round_owners()` raises `floor` to the highest round already amended and drops every stop below it, even when its edits went to a later round that hasn't been amended yet. Fix: base the take-in floor on which rounds actually took the stop in, or record the take-in so a rerun reads the same owners. Failure scenario: Stop 1 leaves x.py, and done rounds 2 and 3 open on it, so round 3 takes it in as the newest owner. `land --patched` amends round 2, then refuses round 3 on its untracked-strays check. The person removes the stray and reruns. Now floor=2, stop 1 is ignored, and x.py is refused as "made by none of its patch rounds: remove each", which throws away an edit that should have landed.

Evidence: plugins/factory/scripts/landing.py:3867
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] A stopped round whose `STOP-TREE` git can no longer read makes `round_owners()` return None.

plugins/factory/scripts/landing.py:3869: A stopped round whose `STOP-TREE` git can no longer read makes `round_owners()` return None. The landing then refuses with "couldn't read" every time, even when no done round could ever take that stop in. The stops loop reads every vouched stop above `floor`, including stops after the newest done round, and returns None as soon as `_tree_paths` fails. These trees are unreferenced (`worktree_tree()`'s docstring says `git gc` prunes them), so an old stop can block the change for good. Fix: only read stops with `j < max(rounds)`, and treat an unreadable stop tree as not taken in (its edits named as unmade) instead of failing the whole reading. Failure scenario: Round 3 stops and writes a STOP-TREE. The person later runs round 2... no edits are taken in by a later done round, and two weeks pass, so auto gc prunes the tree. Every `land`, `land --patched` and `land-check` now reads unmade as None and refuses. Nothing outside deleting records clears it.

Evidence: plugins/factory/scripts/landing.py:3869
Class: code review, round 1
Disposition: wrong
Reason: the spec's terms make a stop's tree a round's end tree. R8 says a tree git can't read leaves the reading unread and `land` refuses, and the Design's edge cases accept this gc risk as the one `BASE-TREE:` already carries. Treating a pruned stop as "not taken in" would go against R8.
By: code

## F3. [important] [correctness] On take-in, any later done round absorbs a stopped round's edits, not just the next round that opens on them, which is what the README describes.

plugins/factory/scripts/landing.py:3898: On take-in, any later done round absorbs a stopped round's edits, not just the next round that opens on them, which is what the README describes. The check is per path: `paths - moved` is compared against each done round's own base. A stop's edits can be split across rounds, and one that an intermediate done round left unchanged is taken by a much later round. Its Patched paragraph then names edits it never saw. Fix: only let the first done round after stop j take it in, or check what is wanted and align the code or the README. Failure scenario: Stop 1 leaves x.py edited. Done round 2 opens with x.py unchanged but is already amended... or round 2 is pending and round 3 also opens on the same x.py. Round 3 owns x.py and is credited with stop 1's unreviewed edit, while round 2's record omits it.

Evidence: plugins/factory/scripts/landing.py:3898
Class: code review, round 1
Disposition: wrong
Reason: R6 lets "a later done round" that opened on the path unchanged take it in, and R5 gives a path two rounds own to the later one. Round 3 winning over round 2 is the declared rule, and the path is still named unreviewed.
By: code

## F4. [important] [correctness] The rule that a path two rounds own goes to the later one (R5) only covers rounds that have an end tree.

plugins/factory/scripts/landing.py:3906: The rule that a path two rounds own goes to the later one (R5) only covers rounds that have an end tree. A round recorded before 789 (no `DONE-TREE`) keeps every path in its diff, even ones a later new-style round also owns. `newest` is built from `sorted(ends)` alone and only `ends` rounds get filtered. Fix: include legacy rounds in the `newest` computation, so the later round wins for every owned path. Failure scenario: Legacy round 1 (no DONE-TREE) and new round 2 both changed b.py and are both unamended. `_amend_patch` stages b.py for round 1, so round 2's content goes into round 1's amend and its `Patched (patch-1)` paragraph. Round 2's `.amended` record then names b.py again.

Evidence: plugins/factory/scripts/landing.py:3906
Class: code review, round 1
Disposition: wrong
Reason: this is real, but it only arises while old and new rounds are both waiting to be amended. R8 asks for such a round to read as before, and it did claim the path before. The content still lands; only which round's Patched paragraph names it is off.
By: code

## F5. [important] [correctness] When a patch round opens, its `unmade` list still includes paths that an earlier done round changed and that changed again after it ended.

plugins/factory/scripts/patch_round.py:472: When a patch round opens, its `unmade` list still includes paths that an earlier done round changed and that changed again after it ended. The build skill (`skills/build/patch-round.md`, line 32) then tells the person to remove each one. `cmd_patch()` (line 472) and a train round's opening (line 960) print `unmade_edits()` as it is, without `unmade_said()`, so they ignore the new rule that these paths are put back as the round left them and never removed. Fix: word `unmade` through `unmade_said()`, or emit `round_owners()`'s `after` beside it, and update the skill text. Failure scenario: Round 1 edits a.py and ends done. Someone touches a.py again. Opening round 2 prints `unmade: [a.py]`, and the skill says to remove it. The person deletes a.py and loses round 1's reviewed edit, which is the outcome R4 is meant to prevent.

Evidence: plugins/factory/scripts/patch_round.py:472
Class: code review, round 1
Disposition: wrong
Reason: the same fault as C6, which also covers the skill text and the test.
By: code

## F6. [important] [correctness] [correctness] R4 lists the opening of a patch round (`patch`'s and `open_train_round()`'s `unmade`, also at :960) among the places that must name a path changed after its round "with the round's number and its end tree", and says the plain words never tell the person to remove it.

plugins/factory/scripts/patch_round.py:472: [correctness] R4 lists the opening of a patch round (`patch`'s and `open_train_round()`'s `unmade`, also at :960) among the places that must name a path changed after its round "with the round's number and its end tree", and says the plain words never tell the person to remove it. The opening still returns only bare paths in `unmade`, as the builder's report says. `plugins/factory/skills/build/patch-round.md:32` then words each one as an edit "no patch round made … which the landing refuses until it is removed". So for exactly the R4 case (a file round 1 changed, edited again after round 1 ended), opening round 2 tells the person to remove it, which would throw away round 1's own edit. `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree` checks only `land-check` and `land`, so nothing catches this. The fix: give the opening's reading the words `unmade_said()` already builds (for example an `unmade_said` list beside `unmade`, built from the same `round_owners()` reading), and have `patch-round.md` show those words instead of its own "until it is removed" line. Extend the R4 test to open a later round with `cmd_patch` and check that the round and tree are named and "remove" isn't. Changing the side file makes the skills' cases owed, against the spec's "No skill changes". R4 is the requirement and the spec's line is only a verification note, so R4 wins.

Evidence: plugins/factory/scripts/patch_round.py:472
Class: code review, round 1
Disposition: fixed
By: code

## F7. [nit] [correctness] `land_signals()` runs `round_owners()` up to three times for one change: in `patch_unreviewed()`, in `unmade_edits()`, and again in `unmade_said()` when there is a path to name.

plugins/factory/scripts/landing.py:2015: `land_signals()` runs `round_owners()` up to three times for one change: in `patch_unreviewed()`, in `unmade_edits()`, and again in `unmade_said()` when there is a path to name. Each run writes the worktree's tree with `add -A` and runs several `diff-tree` calls. Read it once and pass it to all three, as `_amend_patch()` already does. The builder already left this as an unticked line in `notes.md`.

Evidence: plugins/factory/scripts/landing.py:2015
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F8. [nit] [correctness] `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict.

plugins/factory/scripts/landing.py:3965: `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict. `if owners is None` says what is meant and won't break if that shape ever changes.

Evidence: plugins/factory/scripts/landing.py:3965
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F9. [nit] [contract] the skip uses the change-wide `owners["taken"]` set rather than the paths the round being amended took in; keying `taken` by round would match R6's wording exactly

plugins/factory/scripts/landing.py:4196: the skip uses the change-wide `owners["taken"]` set rather than the paths the round being amended took in; keying `taken` by round would match R6's wording exactly

Evidence: plugins/factory/scripts/landing.py:4196
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F10. [nit] [correctness] `land-check` reads ownership twice when it has a path to name; the builder left this as an open `- [ ]` line

`.sdlc/work/789-a-patch-round-owns-only-its-own-edits/notes.md`: `land-check` reads ownership twice when it has a path to name; the builder left this as an open `- [ ]` line

Evidence: .sdlc/work/789-a-patch-round-owns-only-its-own-edits/notes.md
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F11. [nit] [context] plugins/factory/README.md:~1160: the new paragraph is one long run of several rules, which is hard to scan.

plugins/factory/README.md:~1160: the new paragraph is one long run of several rules, which is hard to scan. A short list would read easier.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F12. [nit] [correctness] `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict.

plugins/factory/scripts/landing.py:3988: `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict. `if owners is None` says what is meant and won't break if that shape ever changes. The same pattern is at :1323, :4005 and in `unmade_edits()`.

Evidence: plugins/factory/scripts/landing.py:3988
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [correctness] the `round_owners()` docstring breaks a line at "between" and then wraps again, so it reads oddly.

plugins/factory/scripts/landing.py:3883: the `round_owners()` docstring breaks a line at "between" and then wraps again, so it reads oddly. Rewrap that sentence.

Evidence: plugins/factory/scripts/landing.py:3883
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F14. [nit] [context] plugins/factory/README.md:~1160-1176: the patch-round paragraph is still one long run of several rules, which is hard to scan.

plugins/factory/README.md:~1160-1176: the patch-round paragraph is still one long run of several rules, which is hard to scan. A short list would read easier.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [nit] [context] plugins/factory/README.md:~1172: the line starting "it changed those files or not, so an amend cut short..." is much longer than the paragraph's other lines, so the wrap is uneven.

plugins/factory/README.md:~1172: the line starting "it changed those files or not, so an amend cut short..." is much longer than the paragraph's other lines, so the wrap is uneven.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
