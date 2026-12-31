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

## F1. [nit] [correctness] `SPLIT_LINES_MIN = 3` is a fixed heuristic, so a split of one or two meaningful lines still stops the landing for the person.

plugins/factory/scripts/factory.py:14290: `SPLIT_LINES_MIN = 3` is a fixed heuristic, so a split of one or two meaningful lines still stops the landing for the person. It fails safe.

Evidence: plugins/factory/scripts/factory.py:14290
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the added sentence runs past the line wrapping used around it.

plugins/factory/README.md:1117: the added sentence runs past the line wrapping used around it.

Evidence: plugins/factory/README.md:1117
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] SPLIT_LINES_MIN=3 with `\w\w` takes common lines like `return None` as evidence of a move; requiring lines absent from the target's prior content would tighten the fence

plugins/factory/scripts/factory.py:14288: SPLIT_LINES_MIN=3 with `\w\w` takes common lines like `return None` as evidence of a move; requiring lines absent from the target's prior content would tighten the fence

Evidence: plugins/factory/scripts/factory.py:14288
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [contract] `_hashes_at()` hashes cleaned blobs while snapshots hash checked-out bytes, so a host with eol or LFS filters never clears a reviewed round; say so in its docstring or hash both sides the same way

plugins/factory/scripts/landing.py:1249: `_hashes_at()` hashes cleaned blobs while snapshots hash checked-out bytes, so a host with eol or LFS filters never clears a reviewed round; say so in its docstring or hash both sides the same way

Evidence: plugins/factory/scripts/landing.py:1249
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [correctness] no test covers a round whose snapshot isn't vouched, or whose ask record is missing, in `_review_reach()`.

plugins/factory/scripts/landing.py: no test covers a round whose snapshot isn't vouched, or whose ask record is missing, in `_review_reach()`.

Evidence: plugins/factory/scripts/landing.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] `SPLIT_LINES_MIN = 3` is a magic threshold.

plugins/factory/scripts/factory.py: `SPLIT_LINES_MIN = 3` is a magic threshold. It is pinned by tests but has no boundary test at exactly 2 lines versus 3.

Evidence: plugins/factory/scripts/factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] the new sentence breaks the paragraph's line wrap, with one long line and a short one before it.

plugins/factory/README.md:1117-1119: the new sentence breaks the paragraph's line wrap, with one long line and a short one before it.

Evidence: plugins/factory/README.md:1117-1119
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
