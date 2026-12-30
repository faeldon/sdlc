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

## F1. [nit] [correctness] the check-runs read is one page (`per_page=100`).

tests/ci_skip.py:96: the check-runs read is one page (`per_page=100`). A head with over 100 runs, or with `linux` and `windows` pushed off the first page, reads as "check missing". That runs the suite, so it is never unsafe.

Evidence: tests/ci_skip.py:96
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] replace newlines in `why` before printing, so a stderr or exception message can't start a line the runner reads as a workflow command

tests/ci_skip.py:109: replace newlines in `why` before printing, so a stderr or exception message can't start a line the runner reads as a workflow command

Evidence: tests/ci_skip.py:109
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] R2's "no warning from `sdlc.py config`" is covered only by grepping the config lines, not by running `config`

.sdlc/work/714-pr-landings-run-the-suite-once/checks.md: R2's "no warning from `sdlc.py config`" is covered only by grepping the config lines, not by running `config`

Evidence: .sdlc/work/714-pr-landings-run-the-suite-once/checks.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the `land_remote` paragraph doesn't say it now gates direct landings only.

docs/CONTRIBUTING.md:279: the `land_remote` paragraph doesn't say it now gates direct landings only. Line 83 and lines 153–160 already say so.

Evidence: docs/CONTRIBUTING.md:279
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
