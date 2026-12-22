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

## F1. [nit] [correctness] scripts/closing.py:`_propose_release`: a real run (not `--check`) that is refused goes through `_ask_release()`, so its `skipped` steps are labelled `(--check)`.

scripts/closing.py:`_propose_release`: a real run (not `--check`) that is refused goes through `_ask_release()`, so its `skipped` steps are labelled `(--check)`. A local release refused before writing lists none. Emit the refusal without that label when `r.check_only` is false.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] scripts/sdlc.py:`print_status`: while a release waits on its pull request, the `■ Release due: … /sdlc:release` block can still print for the changes that release already carries.

scripts/sdlc.py:`print_status`: while a release waits on its pull request, the `■ Release due: … /sdlc:release` block can still print for the changes that release already carries. The base's version files and tags haven't moved, so `due` is unchanged. That also undercuts the status skill's rule that a release waiting on review ranks last. Leave the block out for the units `release_said` names.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] scripts/closing.py:`_release_landed`: if the person decides a squashed or merge-committed result is not the release (they revert it, say), every later run stays refused.

scripts/closing.py:`_release_landed`: if the person decides a squashed or merge-committed result is not the release (they revert it, say), every later run stays refused. The message gives only the tag route. Say how to drop the record.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [contract] the key a yes covers leaves out the base branch, though the question names it ("open a pull request into <base>").

scripts/closing.py:3385: the key a yes covers leaves out the base branch, though the question names it ("open a pull request into <base>"). If `git.base` changes while a release waits and the plan is the same, a later run gives `asks: false` and retargets the pull request, with auto-merge, into a branch nobody approved. Add `"base": r.trunk` to `named`

Evidence: scripts/closing.py:3385
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: security

## F5. [nit] [contract] with `built`, every release file HEAD lacks is deleted from the disk, including one that was there untracked before the run (an uncommitted changelog, or a file `after_bump` swept in with `git add -A`).

scripts/sdlc.py:9852: with `built`, every release file HEAD lacks is deleted from the disk, including one that was there untracked before the run (an uncommitted changelog, or a file `after_bump` swept in with `git add -A`). Its only copy is then the proposed commit, and a remake on a moved base starts the changelog empty and drops the old text. Refuse up front when a changelog exists untracked, and compare `after_bump`'s added files with the untracked set taken before it

Evidence: scripts/sdlc.py:9852
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F6. [nit] [contract] `git add -f` takes the files as pathspecs, so a tracked name with glob characters (`[id].tsx`) can also match other files, and `-f` lets in ignored ones, in a commit that is pushed at once.

scripts/closing.py:3508: `git add -f` takes the files as pathspecs, so a tracked name with glob characters (`[id].tsx`) can also match other files, and `-f` lets in ignored ones, in a commit that is pushed at once. Run it with `--literal-pathspecs`

Evidence: scripts/closing.py:3508
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F7. [nit] [contract] *Through a pull request* doesn't say the release commit is made with `commit-tree`, so a host's `pre-commit` and `commit-msg` hooks (a secret scan, say) and `commit.gpgsign` don't apply to it, as they do to a local release.

docs/REFERENCE.md: *Through a pull request* doesn't say the release commit is made with `commit-tree`, so a host's `pre-commit` and `commit-msg` hooks (a secret scan, say) and `commit.gpgsign` don't apply to it, as they do to a local release. One sentence would tell a host to put such checks in CI

Evidence: docs/REFERENCE.md
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F8. [important] [correctness] R9 asks for a test that `--unit` naming another release gives a different plan, and there is none.

tests/test_release_pull_request.py:551: R9 asks for a test that `--unit` naming another release gives a different plan, and there is none. Only `--version` is tried (line 524), and the `--unit` test only checks that a bare run keeps it, so code that ignored a `--unit` given while waiting would pass. Add one: in `_units`, `_yes(unit="writer")`, then `_check(unit="reader")` gives `asks` true. A run with `--unit reader` and no `--approved` is refused with nothing pushed. With the new key, the same pull request is retitled `Release reader 0.5.0`.

Evidence: tests/test_release_pull_request.py:551
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] nothing tests the spec's "Always: tag only a commit the remote's base holds".

tests/test_release_pull_request.py:617: nothing tests the spec's "Always: tag only a commit the remote's base holds". Neither refusal in `_release_landed()` (`which … doesn't hold`, `isn't on <base>'s own line`, scripts/closing.py:3640-3652) has a test, so removing that guard would leave the new tests' assertions as they are. Add one: merge the release, `git fetch` here so the merged commit is held, then `update-ref` the remote's `main` back to the recorded base. The run must be refused, with no tag made, the local base unmoved and the record kept.

Evidence: tests/test_release_pull_request.py:617
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [correctness] no test reaches the finish's file check (`doesn't hold the files … proposed`), the design's fourth shape condition; a rebase onto a base that changed `pkg.json` compatibly, or a stubbed `_replayed`, would cover it

scripts/closing.py:3595: no test reaches the finish's file check (`doesn't hold the files … proposed`), the design's fourth shape condition; a rebase onto a base that changed `pkg.json` compatibly, or a stubbed `_replayed`, would cover it

Evidence: scripts/closing.py:3595
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F11. [nit] [correctness] the auto-merge-off wording, both `status`'s and the report's `then`, is never asserted

tests/test_release_pull_request.py:1011: the auto-merge-off wording, both `status`'s and the report's `then`, is never asserted

Evidence: tests/test_release_pull_request.py:1011
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [correctness] the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared

tests/test_release_pull_request.py:932: the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared

Evidence: tests/test_release_pull_request.py:932
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F13. [nit] [correctness] `--check` on a closed pull request isn't compared with `_all()`, so a fetch or an object written in that state would go unseen

tests/test_release_pull_request.py:833: `--check` on a closed pull request isn't compared with `_all()`, so a fetch or an object written in that state would go unseen

Evidence: tests/test_release_pull_request.py:833
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F14. [important] [context] it says a function lives in `closing.py`, `landing.py` or `train.py` "when it is close's, the push's, the lock's, the landing's or the train's, or only code there calls it".

AGENTS.md:83-84: it says a function lives in `closing.py`, `landing.py` or `train.py` "when it is close's, the push's, the lock's, the landing's or the train's, or only code there calls it". `closing.py` now also holds a release's pull-request ending, and `cmd_release()` calls its entries (`_release_pr`, `_ReleasePr`, `_forget_release`, added to `CLOSING_NAMES` in `tests/test_modules.py`). Edit it to "…close's, the push's, the lock's, a release's through a pull request, the landing's or the train's, or only code there calls it".

Evidence: AGENTS.md:83-84
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [important] [context] it says, with no qualification, that in a repo with units "A tag the remote lacks may have only `Release …` commits after it, another unit's release".

docs/REFERENCE.md:1896: it says, with no qualification, that in a repo with units "A tag the remote lacks may have only `Release …` commits after it, another unit's release". With `[git] land = "pr"`, `publish` now also pushes such a tag past landed work once the remote's base branch is where the local one is (`_tag_may_trail()`). Add after that sentence: "(with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*, below)".

Evidence: docs/REFERENCE.md:1896
Class: docs review, round 1
Disposition: fixed
By: docs

## F16. [nit] [context] the `scripts/closing.py` row says "close, the push and the main lock" and could add a release through a pull request

docs/CONTRIBUTING.md:381: the `scripts/closing.py` row says "close, the push and the main lock" and could add a release through a pull request

Evidence: docs/CONTRIBUTING.md:381
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F17. [nit] [context] the docstring's placement rule names only "close's, the push's or the lock's named entries", though it now has release entries too

scripts/closing.py:21: the docstring's placement rule names only "close's, the push's or the lock's named entries", though it now has release entries too

Evidence: scripts/closing.py:21
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F18. [nit] [context] the `remote` comment could say it is also where a `land = "pr"` release pushes `sdlc-release`, whatever `[git] push` says

docs/REFERENCE.md:67: the `remote` comment could say it is also where a `land = "pr"` release pushes `sdlc-release`, whatever `[git] push` says

Evidence: docs/REFERENCE.md:67
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F19. [nit] [correctness] the new stray-file refusal also catches the release's own leftovers.

scripts/closing.py:446: the new stray-file refusal also catches the release's own leftovers. If `after_bump` creates and stages a new file, and it, `prepare` or the commit then fails, the file is put back as untracked. The next run refuses it as "here untracked before the release" until someone removes it by hand; `tests/test_release_pull_request.py:322` does exactly that. When putting the files back through a pull request, delete the files the command created (tracked changes now, neither in `HEAD` nor in the untracked set from before it ran), or have the failure message say to remove them.

Evidence: scripts/closing.py:446
Class: code review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F20. [nit] [contract] the new check compares configured names with `ls-tree`'s output as text, so a committed `./pkg.json` in `version_files` is refused as "isn't committed", with advice that can't help.

scripts/closing.py:3435: the new check compares configured names with `ls-tree`'s output as text, so a committed `./pkg.json` in `version_files` is refused as "isn't committed", with advice that can't help. It fails safe. Normalise each name before comparing

Evidence: scripts/closing.py:3435
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F21. [nit] [correctness] scripts/closing.py:`_tell_release`: the release pull request's body carries `report['notes']`, which holds change titles, without the tracker's `defused()`, which 532 applies to close's pull request text.

scripts/closing.py:`_tell_release`: the release pull request's body carries `report['notes']`, which holds change titles, without the tracker's `defused()`, which 532 applies to close's pull request text. A title such as "Fix #12 …" can close that issue when the pull request merges. The release commit's message holds the same notes, so defusing the body alone wouldn't stop it. Decide whether release quotes both, or document that it quotes neither.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F22. [nit] [contract] 532 made close put issue references after closing keywords in backticks (`defused()`), so quoted prose closes nobody's issue.

scripts/closing.py:3853: 532 made close put issue references after closing keywords in backticks (`defused()`), so quoted prose closes nobody's issue. Release's pull request body sends its notes, which hold change titles, without it, so a title like "fixes #12" closes #12 on merge. The release commit's own message carries the same notes, as a local release's does, so this adds little exposure. Pass the notes through the tracker's `defused()` when it has one, as `_pr_text()` does

Evidence: scripts/closing.py:3853
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F23. [nit] [correctness] `_tell_release` sends the release notes, which hold change titles, as the pull request body without the tracker's `defused()`, which close applies to its own pull request text, so a title such as "Fix #12 …" can close that issue on merge.

scripts/closing.py:3849: `_tell_release` sends the release notes, which hold change titles, as the pull request body without the tracker's `defused()`, which close applies to its own pull request text, so a title such as "Fix #12 …" can close that issue on merge. The release commit's message holds the same notes, so decide whether release defuses both or document that it defuses neither.

Evidence: scripts/closing.py:3849
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code
