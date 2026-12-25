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

## F1. [nit] [correctness] A local run that times out (`code` None, but not "didn't run") records its `seconds`, which is the timeout, as a local figure.

plugins/factory/scripts/factory.py:7194: A local run that times out (`code` None, but not "didn't run") records its `seconds`, which is the timeout, as a local figure. The 90th percentile then drifts toward `GATE_TIMEOUT`. That can only push a step toward the remote, which is today's behaviour, so it's harmless. Skipping `seconds` when `code is None` would keep the figure clean

Evidence: plugins/factory/scripts/factory.py:7194
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

tests/remote_gate.py:331: move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

Evidence: tests/remote_gate.py:331
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [context] `land_remote runs first` and `bisect_remote runs first` don't say "when it pays", but the paragraph a few lines below states the rule for all three.

docs/REFERENCE.md:790: `land_remote runs first` and `bisect_remote runs first` don't say "when it pays", but the paragraph a few lines below states the rule for all three.

Evidence: docs/REFERENCE.md:790
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped.

docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped. This changes nothing a reader would take from them.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] a local run that times out (`code` None, not "didn't run") still teaches its timeout length as `seconds`.

`plugins/factory/scripts/factory.py:7204`: a local run that times out (`code` None, not "didn't run") still teaches its timeout length as `seconds`. It could skew the 90th percentile upward and push a step to the remote. Skipping the row on `code is None` would avoid that.

Evidence: plugins/factory/scripts/factory.py:7204
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F6. [nit] [context] the `land_remote` and `bisect_remote` mentions there don't say "when it pays", but the paragraph a few lines below states the rule for all three.

docs/REFERENCE.md:790: the `land_remote` and `bisect_remote` mentions there don't say "when it pays", but the paragraph a few lines below states the rule for all three.

Evidence: docs/REFERENCE.md:790
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F7. [nit] [context] docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped.

docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped. It changes nothing a reader would take from them.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
