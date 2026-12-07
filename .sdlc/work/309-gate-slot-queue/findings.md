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

## F1. [nit] [correctness] the line starting "gates however many changes wait on them" was not rewrapped and runs well past the width of the lines around it

plugins/factory/README.md:294: the line starting "gates however many changes wait on them" was not rewrapped and runs well past the width of the lines around it

Evidence: plugins/factory/README.md:294
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F2. [nit] [contract] `next(...)` with no default crashes the gate (a `RuntimeError` from the generator) if its own ticket file is removed while it waits; fall back to writing the ticket again or to the last place

plugins/factory/scripts/factory.py:5356: `next(...)` with no default crashes the gate (a `RuntimeError` from the generator) if its own ticket file is removed while it waits; fall back to writing the ticket again or to the last place

Evidence: plugins/factory/scripts/factory.py:5356
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F3. [nit] [contract] `status` prints a ticket's `change` exactly as the file holds it, control characters included; print `repr` or strip them for a terminal

scripts/sdlc.py:12314: `status` prints a ticket's `change` exactly as the file holds it, control characters included; print `repr` or strip them for a terminal

Evidence: scripts/sdlc.py:12314
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security
