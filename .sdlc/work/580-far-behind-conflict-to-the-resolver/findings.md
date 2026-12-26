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

## F1. [nit] [correctness] `closed_on_base()` runs one extra `git show` per matching candidate.

plugins/factory/scripts/landing.py:3640: `closed_on_base()` runs one extra `git show` per matching candidate. At most a few commits match, so this is fine. If that ever grows, cache the result.

Evidence: plugins/factory/scripts/landing.py:3640
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `closed_on_base()` accepts an `Sdlc-LandedVia:` line anywhere in the commit body, not just in its closing trailer block.

plugins/factory/scripts/landing.py:3650: `closed_on_base()` accepts an `Sdlc-LandedVia:` line anywhere in the commit body, not just in its closing trailer block. This is harmless because close writes the body, but the check would be stricter if it read only the closing trailer block, as `metrics.parse_trailers` does

Evidence: plugins/factory/scripts/landing.py:3650
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] the stand-in `Close` commits share a name, so the first-parent loop passes over each bad one in turn.

tests/test_land_pr.py:921: the stand-in `Close` commits share a name, so the first-parent loop passes over each bad one in turn. A miscount-only case with no other bad commit isn't isolated, but the combined assertion still fails if any of them is accepted. {tests S low low}

Evidence: tests/test_land_pr.py:921
Class: test review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F4. [nit] [context] docs: the sentence is long and runs "so what git can settle is settled once; one whose conflict… stays… So is what your own `[land] probe` says".

plugins/factory/README.md:193-199: docs: the sentence is long and runs "so what git can settle is settled once; one whose conflict… stays… So is what your own `[land] probe` says". "So is" now has no clear antecedent, since the left-out clause it used to attach to is gone.

Evidence: plugins/factory/README.md:193-199
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
