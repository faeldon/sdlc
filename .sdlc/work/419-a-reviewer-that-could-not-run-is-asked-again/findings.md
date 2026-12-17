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

## F1. [nit] [correctness] `plugins/factory/scripts/factory.py` `unrun_replies()`: a line in `runs/unrun` that has no `": "` is silently dropped, and the file stays vouched.

`plugins/factory/scripts/factory.py` `unrun_replies()`: a line in `runs/unrun` that has no `": "` is silently dropped, and the file stays vouched. Only the ledger hash guards edits, so this is harmless. A one-line comment saying so would help the next reader.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] a `runs/unrun` deleted after the ledger vouched for it reads as no note; read it as `UNRUN_FORGED` as an edit is

plugins/factory/scripts/factory.py:2482: a `runs/unrun` deleted after the ledger vouched for it reads as no note; read it as `UNRUN_FORGED` as an edit is

Evidence: plugins/factory/scripts/factory.py:2482
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] `test_an_unrun_pass_is_never_counted` bundles the R7, R8 and mend-drops-line assertions in one long test, so a failure is harder to localise

tests/test_unrun.py:182: `test_an_unrun_pass_is_never_counted` bundles the R7, R8 and mend-drops-line assertions in one long test, so a failure is harder to localise

Evidence: tests/test_unrun.py:182
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the new sentence about unrun reviewers splits the "And the session's Bash timeouts" sentence mid-paragraph, so "And the session's Bash timeouts…" now reads as a new thread.

plugins/factory/README.md:396-400: the new sentence about unrun reviewers splits the "And the session's Bash timeouts" sentence mid-paragraph, so "And the session's Bash timeouts…" now reads as a new thread. It would be easier to read as its own bullet.

Evidence: plugins/factory/README.md:396-400
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
