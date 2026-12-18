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

## F1. [nit] [correctness] `left_out("")` treats an empty `SDLC_CHANGED` as "nothing changed" and leaves out everything.

tests/round_gate.py:46: `left_out("")` treats an empty `SDLC_CHANGED` as "nothing changed" and leaves out everything. That matches the test, but the intent says "no `SDLC_CHANGED` at all" is the case that leaves out nothing. Check that the factory never sets it empty on a round with changes.

Evidence: tests/round_gate.py:46
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the end-to-end test reads `tests/test_retro.py` and shells out to `pytest --co`, which adds a few seconds to every gate.

tests/test_round_gate.py:78: the end-to-end test reads `tests/test_retro.py` and shells out to `pytest --co`, which adds a few seconds to every gate. Fine for now, but it would break if retro tests were renamed or moved.

Evidence: tests/test_round_gate.py:78
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the `./check.sh --round` command line is a good place to say it needs `SDLC_CHANGED` to leave anything out, though the paragraph below it says so.

docs/CONTRIBUTING.md:80: the `./check.sh --round` command line is a good place to say it needs `SDLC_CHANGED` to leave anything out, though the paragraph below it says so.

Evidence: docs/CONTRIBUTING.md:80
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
