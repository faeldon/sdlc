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

## F1. [nit] [correctness] the leftover path runs before `_read_base()`, so `r.tip` is None when `_others_commits()` lists other people's commits.

scripts/closing.py:4201: the leftover path runs before `_read_base()`, so `r.tip` is None when `_others_commits()` lists other people's commits. If the record has `pushed` None (a proposal stopped between its push and recording it) and a teammate then commits on top, `known` is empty. `git log <sha> --not` then lists the whole history as "commits release didn't push". A teammate's rebase onto a newer base would likewise list the base's own commits. Pass `entry.get("pushed") or entry.get("commit")`, also exclude the local base branch's commit, and test the `pushed` None case. I found this by reading the code and did not run it.

Evidence: scripts/closing.py:4201
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [contract] `_git()` decodes strictly, so listing every ignored file (`node_modules` and the like) raises `UnicodeDecodeError` on a non-UTF-8 name, which Linux allows.

scripts/sdlc.py:10215: `_git()` decodes strictly, so listing every ignored file (`node_modules` and the like) raises `UnicodeDecodeError` on a non-UTF-8 name, which Linux allows. The comment says a list git couldn't give stays None, but here the release would crash with its version files already edited. Catch the error and leave `rel.here` None. Found by reading, not reproduced.

Evidence: scripts/sdlc.py:10215
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [important] [correctness] nothing fails if the ref kept after a local release points at a teammate's commit (R11, "never deleted or overwritten").

tests/test_release_pull_request.py: nothing fails if the ref kept after a local release points at a teammate's commit (R11, "never deleted or overwritten"). With `keep = left["sha"] or next(iter(ours), None)` in `_leave_proposal()`, every new test still passes by my reading. `test_a_commit_somebody_pushed_is_never_deleted` checks neither `REF` nor the next proposal, and `test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal` pushes theirs only after the release. The next proposal would then take their commit for release's own and overwrite it. Extend the first test (at least the `before` case): after the release, assert `_git(root, "rev-parse", REF) != tip`, call `_back_to_pr(root)`, assert the next proposal is refused with "never overwrites", and assert `_branch(remote) == tip`.

Evidence: tests/test_release_pull_request.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [important] [correctness] the spec's edge case "The branch was remade and the last push never went", where `pushed` and `commit` differ, has no test for what is kept.

tests/test_release_pull_request.py: the spec's edge case "The branch was remade and the last push never went", where `pushed` and `commit` differ, has no test for what is kept. In every new case they are equal or `pushed` is None, so `keep = next(iter(ours), None)`, ignoring the remote's tip, passes. Add a case: propose, land another change, propose again stopped just after `_push_change` (so the tip is `commit` and `pushed` is the older one), close the pull request, set `local` and release with no key. Assert `REF` is the remote's tip and that the next proposal goes on (R9).

Evidence: tests/test_release_pull_request.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [nit] [correctness] when the branch can't be read and `pushed` differs from `commit`, the kept ref takes `pushed`, though the remote may hold `commit`; the next proposal would then stop on release's own commit

scripts/closing.py:4236: when the branch can't be read and `pushed` differs from `commit`, the kept ref takes `pushed`, though the remote may hold `commit`; the next proposal would then stop on release's own commit

Evidence: scripts/closing.py:4236
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] "the next one through a pull request replaces the commit release left there" follows a list that includes "somebody else pushed to the branch".

docs/REFERENCE.md:2074: "the next one through a pull request replaces the commit release left there" follows a list that includes "somebody else pushed to the branch". In that case the next proposal stops instead, as the bullet below and R11 say. Adding "with nothing pushed on top of it" would fix it.

Evidence: docs/REFERENCE.md:2074
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] nothing here says that a failed proposal now removes a new file `after_bump` staged, so the rerun makes it again.

docs/REFERENCE.md:2078: nothing here says that a failed proposal now removes a new file `after_bump` staged, so the rerun makes it again. Only `skills/release/pull-request.md` says so. A clause after "A file only your disk has" would cover it. The line at 1926, "a new untracked file it makes is listed", still holds.

Evidence: docs/REFERENCE.md:2078
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
