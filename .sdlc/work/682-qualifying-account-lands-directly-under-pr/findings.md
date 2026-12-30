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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-30-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the `_push()` docstring wraps awkwardly after the added lines; one short line sits between longer ones.

scripts/closing.py:2186: the `_push()` docstring wraps awkwardly after the added lines; one short line sits between longer ones.

Evidence: scripts/closing.py:2186
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_direct_unasked()` runs before `_tracker_refusals` and the proposal read.

scripts/closing.py:3773: `_direct_unasked()` runs before `_tracker_refusals` and the proposal read. It refuses a proposed change with "close it without --way", which is correct, but no test shows the order is intended.

Evidence: scripts/closing.py:3773
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `_direct_offer()` says the config "won't parse" when `_config_at()` returns None, which also covers a base with no `.sdlc/config.toml` at that ref

scripts/closing.py:3781: `_direct_offer()` says the config "won't parse" when `_config_at()` returns None, which also covers a base with no `.sdlc/config.toml` at that ref

Evidence: scripts/closing.py:3781
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the `local` case in R9's table says only `"pull request"`, so any refusal containing those words would pass.

tests/test_direct_landing.py:196: the `local` case in R9's table says only `"pull request"`, so any refusal containing those words would pass. Assert the refusal's exact phrase.

Evidence: tests/test_direct_landing.py:196
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the "Only the named steps push" bullet was re-wrapped at a different width, so most of its lines show as changed and the real addition is hard to see.

AGENTS.md:394-413: the "Only the named steps push" bullet was re-wrapped at a different width, so most of its lines show as changed and the real addition is hard to see. The content is correct.

Evidence: AGENTS.md:394-413
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `commands`-signal sentence is now one very long line.

docs/REFERENCE.md:165-166: the `commands`-signal sentence is now one very long line.

Evidence: docs/REFERENCE.md:165-166
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
