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

## F1. [nit] [correctness] the `names` check and the `defaults` dict comparison cover the same ground, so one of them could go.

tests/test_factory_tune.py:176: the `names` check and the `defaults` dict comparison cover the same ground, so one of them could go.

Evidence: tests/test_factory_tune.py:176
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] The test hard-codes the expected value of `deploy` as `RISK_OTHER`.

The test hard-codes the expected value of `deploy` as `RISK_OTHER`. That's fine while `deploy` isn't in `RISK_WEIGHTS`, but it would break silently if someone added it there.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the last asserted dict repeats `risk_defaults()`'s own construction.

tests/test_factory_tune.py:187: the last asserted dict repeats `risk_defaults()`'s own construction. That makes it partly circular, though the `autopilot_config()` comparison above it is independent.

Evidence: tests/test_factory_tune.py:187
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the added comment line "and `tune` lists every kind it weighs" is wording only.

plugins/factory/README.md:1669: the added comment line "and `tune` lists every kind it weighs" is wording only. It sits in a sample config block, where a note on `tune` is arguably unneeded.

Evidence: plugins/factory/README.md:1669
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
