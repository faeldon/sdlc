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

## F1. [important] [correctness] Some open pull requests now appear in neither list.

scripts/sdlc.py:3856: Some open pull requests now appear in neither list. A teammate's PR is shown in neither `On the remote` nor `Pull requests no change owns` when its branch fits the change-name pattern but the change already has a `Close`/`Drop` on the base branch, or when it never started as a change. `_owned_branch()` counts any non-fork PR on a branch matching `DIR_RE` as owned, while `remote_proposals()` drops the ones that have ended on the base or have a folder here. Fix: treat a PR as owned only when `remote_proposals()` would list it or a local change folder or record matches it, and send the rest to the unowned list. Failure scenario: A teammate's dropped change `812-foo` still has its PR open, or a teammate opens a PR from a hand-named branch `120-hotfix`. `_ended_on_base` hides the first from On the remote, and `_owned_branch` hides both from the unowned section. `status`, the board and `intake` never show the open PR.

Evidence: scripts/sdlc.py:3856
Class: code review, round 1
Disposition: wrong
Reason: R4 and the Design say ownership is decided by the branch name and `fork` alone, "never by walking the base branch's history", so the board's poll pays nothing. R4's own check counts `012-sort-drafts` from the repo as owned.
By: code

## F2. [important] [correctness] Status can tell the person to review their own pull request, and that command always refuses.

scripts/sdlc.py:6157: Status can tell the person to review their own pull request, and that command always refuses. `_unowned_step` marks every fork PR as the person's and gives it the step `/sdlc:review-pr N`, without comparing the author to the signed-in login. `pull_review.review_read` refuses an author's own PR ('#N is your own'). Fix: pass the person's login into `unowned_proposals()` and give their own PRs (fork or member) a 'waits on review' step, not a review-pr command. Failure scenario: A maintainer opens PRs from a personal fork (`isCrossRepository: true`). `status` lists '#57 … (fork) in review → /sdlc:review-pr 57' first under NEXT FOR YOU, triage counts it in `yours`, and running the command fails with '#57 is your own'.

Evidence: scripts/sdlc.py:6157
Class: code review, round 1
Disposition: wrong
Reason: R6's table gives a fork's unapproved one `/sdlc:review-pr N`, yours. The spec's rejected alternatives turn down reading the login (`gh api user`) to keep R12's "GitHub is asked no more often", and the intent's resolved question settles a fork's as the person's step.
By: code

## F3. [important] [correctness] `intake` used to read only issues.

scripts/sdlc.py:15202: `intake` used to read only issues. Now, before anything else, it makes a network listing of pull requests (up to `PR_TIMEOUT`, 10 s) and writes the PR cache. It also calls `remote_proposals()` just for its note, which walks the base branch's whole first-parent history whenever a teammate's change PR is listed. Fix: work out the note from the listing alone, without `remote_proposals`, and check that a READ_ONLY command writing the cache and blocking on GitHub is intended. Failure scenario: `/sdlc:triage` on a repo with `land = "pr"` and slow GitHub access waits up to 10 s on the PR listing. With a teammate's change PR open, it also walks `git log --first-parent` on the base and the remote base, only to throw the result away.

Evidence: scripts/sdlc.py:15202
Class: code review, round 1
Disposition: wrong
Reason: R15 names `pr_reading.for_status(home, cfg, [])` (asked only when due) and "`remote_proposals()`'s note". The Design says `intake` writes `PR_CACHE` as `status` does and stays in `READ_ONLY`. The history walk happens only when a teammate's change pull request is open, and it costs time but nothing more.
By: code

## F4. [important] [correctness] Fork PRs now use up the listing's limit, so the repo's own PRs can drop off the list.

scripts/trackers/github.py:483: Fork PRs now use up the listing's limit, so the repo's own PRs can drop off the list. `open_proposals()` no longer filters forks, so the newest `limit` rows (100 for status, `OTHERS_LISTED` for land_record) include them. `land_record._say_others` never checks `more`, so a teammate's open retrospective PR can be dropped without a word. Fix: ask for more rows or filter forks per caller after a larger listing, and have `_say_others` report `more` as it does `others_unread`. Failure scenario: A public repo has many open fork PRs, newer than a teammate's `sdlc-retro-YYYY-MM-DD-xxxxxxx` PR. The listing is cut before it, so `others` is empty and nothing says some may be missing. The retrospective window logic proceeds as if no other retrospective were open.

Evidence: scripts/trackers/github.py:483
Class: code review, round 1
Disposition: wrong
Reason: the old code already sliced `rows[:limit]` before filtering out forks, so forks always used up the limit. That is no regression, and the spec says so. `_say_others()` not checking `more` predates this change: the diff touches only its filter.
By: code

## F5. [nit] [correctness] `for_status()` now reads close's record a second time (`sdlc.proposals(home)`), right after `asked()` has read it.

scripts/pr_reading.py:209: `for_status()` now reads close's record a second time (`sdlc.proposals(home)`), right after `asked()` has read it. Passing the record through, or reading it once, would save a file parse on every `status` and `intake` run

Evidence: scripts/pr_reading.py:209
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F6. [nit] [correctness] `_unowned_lines()` prints `p['url']` as the tracker gives it, while the board checks for `https://` first.

scripts/sdlc.py:18112: `_unowned_lines()` prints `p['url']` as the tracker gives it, while the board checks for `https://` first. The URL comes from GitHub, not from the pull request's author, so this matters little, but status and the board could share the same check

Evidence: scripts/sdlc.py:18112
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F7. [important] [context] docs/REFERENCE.md:~1867-1880 (the `■ Pull requests no change owns` paragraph): It says a bot's and a fork's are "the person's, listed first", and that anyone else's reads `waits on its author` or `waits on review`.

docs/REFERENCE.md:~1867-1880 (the `■ Pull requests no change owns` paragraph): It says a bot's and a fork's are "the person's, listed first", and that anyone else's reads `waits on its author` or `waits on review`. `_unowned_step()` doesn't do that.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] docs/REFERENCE.md:~446-452: the reflowed paragraph leaves a short line (`keeps them in`) and a very long one.

docs/REFERENCE.md:~446-452: the reflowed paragraph leaves a short line (`keeps them in`) and a very long one.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [context] docs/REFERENCE.md:~1713: the `sdlc.py sync` sentence now sits on a long line after the new `pull_requests` sentence.

docs/REFERENCE.md:~1713: the `sdlc.py sync` sentence now sits on a long line after the new `pull_requests` sentence.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F10. [nit] [correctness] `for_status()` reads close's record a second time (`sdlc.proposals(home)`), right after `asked()` has read it (line 81).

scripts/pr_reading.py:209: `for_status()` reads close's record a second time (`sdlc.proposals(home)`), right after `asked()` has read it (line 81). Passing the record through, or reading it once, would save a file parse on every `status` and `intake` run

Evidence: scripts/pr_reading.py:209
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] `_unowned_lines()` prints `p['url']` as the tracker gives it, while the board checks for `https://` first.

scripts/sdlc.py:3932: `_unowned_lines()` prints `p['url']` as the tracker gives it, while the board checks for `https://` first. The URL comes from GitHub, not from the pull request's author, so this matters little, but status and the board could share the same check

Evidence: scripts/sdlc.py:3932
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [context] docs/REFERENCE.md:~449-451: the reflowed paragraph still leaves a short line (`keeps them in`) before the long `sdlc-pull-requests.json` line.

docs/REFERENCE.md:~449-451: the reflowed paragraph still leaves a short line (`keeps them in`) before the long `sdlc-pull-requests.json` line.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [context] docs/REFERENCE.md:~1714: the `sdlc.py sync` sentence still sits on a long line after the new `pull_requests` sentence.

docs/REFERENCE.md:~1714: the `sdlc.py sync` sentence still sits on a long line after the new `pull_requests` sentence.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [context] docs/REFERENCE.md:~1873: the `Each line is ...` sentence runs to one very long line.

docs/REFERENCE.md:~1873: the `Each line is ...` sentence runs to one very long line.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
