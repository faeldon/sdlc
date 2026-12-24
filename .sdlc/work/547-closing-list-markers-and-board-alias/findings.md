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

## F1. [nit] [correctness] a task-list box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted (I ran it).

scripts/trackers/github.py:64: a task-list box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted (I ran it). The class takes `[` but not `]`, and the pattern is meant to err towards a match. Allow `\[[ xX]\]` after a list marker and add a case. `notes.md` already records this, and I haven't checked whether GitHub closes on this shape

Evidence: scripts/trackers/github.py:64
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F2. [nit] [correctness] `LINK_TEXT` misses link text with an unbalanced `]` inside a code span (``fixes [`a]`](<issue URL>)`` goes unquoted).

scripts/trackers/github.py:66: `LINK_TEXT` misses link text with an unbalanced `]` inside a code span (``fixes [`a]`](<issue URL>)`` goes unquoted). This is a very unlikely shape

Evidence: scripts/trackers/github.py:66
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] a task-list box after a list marker (`Fixes:\n- [ ] #12`, `- [x] #12`) is still sent unquoted; let `LIST_MARKERS` take an optional `\[[ xX]\]` after the marker, with a test for each

scripts/trackers/github.py:59: a task-list box after a list marker (`Fixes:\n- [ ] #12`, `- [x] #12`) is still sent unquoted; let `LIST_MARKERS` take an optional `\[[ xX]\]` after the marker, with a test for each

Evidence: scripts/trackers/github.py:59
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [correctness] no test covers a GitHub-numbering tracker with no `issues_url`, where no card should link; `docs/CONTRIBUTING.md` now promises that

scripts/board.py:518: no test covers a GitHub-numbering tracker with no `issues_url`, where no card should link; `docs/CONTRIBUTING.md` now promises that

Evidence: scripts/board.py:518
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] "The board links each change's issue by the same rule" doesn't say that the board reads each remote URL once, so an edit to `~/.ssh/config` shows only after the board restarts.

docs/REFERENCE.md:1796: "The board links each change's issue by the same rule" doesn't say that the board reads each remote URL once, so an edit to `~/.ssh/config` shows only after the board restarts. `_issue_base()`'s docstring does say it.

Evidence: docs/REFERENCE.md:1796
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
