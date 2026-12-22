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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-23-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [contract] the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1.

scripts/trackers/github.py:57: the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1. #12" are sent unquoted, as are `fixes&nbsp;#12` and `fixes [the bug](https://github.com/o/r/issues/12)`. I don't know that GitHub closes an issue from any of these, but the comment says the pattern errs towards a match. Allow `-`, `+` and `\d+[.)]` at a line start, and add these shapes to the person's throwaway-repo check

Evidence: scripts/trackers/github.py:57
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F2. [nit] [contract] `CLOSING_PAIR_RE` takes quadratic time on a keyword followed by a long run of `_` or `:`, because both the separator and the URL host class match them.

scripts/trackers/github.py:55: `CLOSING_PAIR_RE` takes quadratic time on a keyword followed by a long run of `_` or `:`, because both the separator and the URL host class match them. 4,000 underscores took 0.10 s and 8,000 took 0.38 s, so a body near GitHub's limit could stall close for many seconds. The text is the change's own, so this is only a self-inflicted delay. Start the host class with `[a-z0-9]`, or cap the separator run

Evidence: scripts/trackers/github.py:55
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [contract] `_landed_drop()` lists commits from `drop..branch`, so it doesn't list the drop commit itself, which the printed `reset --keep <drop>^` also discards.

scripts/closing.py:3047: `_landed_drop()` lists commits from `drop..branch`, so it doesn't list the drop commit itself, which the printed `reset --keep <drop>^` also discards. If someone committed the drop by hand together with other files, that work goes without being named, though the reflog still has it. Use `{drop}^..{branch}` with the same exclusion: a drop that touches only the change's folder stays unlisted

Evidence: scripts/closing.py:3047
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

tests/test_pull_request.py:1508: the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

Evidence: tests/test_pull_request.py:1508
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F5. [nit] [correctness] the pattern also defuses `/pull/N` URLs and escaped `\#12`, but the URL case only crosses `/issues/`

tests/test_pull_request.py:398: the pattern also defuses `/pull/N` URLs and escaped `\#12`, but the URL case only crosses `/issues/`

Evidence: tests/test_pull_request.py:398
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
