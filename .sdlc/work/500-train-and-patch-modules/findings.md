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

## F1. [nit] [correctness] `TOP` is lowered from 10 to 8, which leaves ~19 KB of the 20,000-byte limit.

`.sdlc/function-heat.py`: `TOP` is lowered from 10 to 8, which leaves ~19 KB of the 20,000-byte limit. That is very little headroom, so the next module added to `FILES` will probably break `test_function_heat.py` again.

Evidence: .sdlc/function-heat.py
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] the rewrap leaves `spec draft's split)` on a short line of its own, and the next line runs on unwrapped

.sdlc/REVIEW.md:72: the rewrap leaves `spec draft's split)` on a short line of its own, and the next line runs on unwrapped

Evidence: .sdlc/REVIEW.md:72
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [context] the paragraph says `land --close` is part of the landing's own code, but the `README.md` command table I didn't re-check may still list `train` and `resolve` as `landing.py`'s.

plugins/factory/README.md:1566-1580: the paragraph says `land --close` is part of the landing's own code, but the `README.md` command table I didn't re-check may still list `train` and `resolve` as `landing.py`'s. I found no other doc line naming `landing.py` for them.

Evidence: plugins/factory/README.md:1566-1580
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
