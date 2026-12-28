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

## F1. [nit] [correctness] `templates/checks.md:7`, and its copy in `plugins/factory/agents/builder.md`: the edited lines run past the 100-column wrap used in the rest of the paragraph.

`templates/checks.md:7`, and its copy in `plugins/factory/agents/builder.md`: the edited lines run past the 100-column wrap used in the rest of the paragraph. Re-wrapping them would match.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the added clause leaves a very long line that was previously wrapped.

`plugins/factory/agents/builder.md:340`: the added clause leaves a very long line that was previously wrapped.

Evidence: plugins/factory/agents/builder.md:340
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the edited paragraph now runs past the wrapped width, with the line `this way; ...

docs/REFERENCE.md:2042: the edited paragraph now runs past the wrapped width, with the line `this way; ... from 1 to` overlong. Re-wrap it.

Evidence: docs/REFERENCE.md:2042
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] plugins/factory/agents/builder.md:117 and 128–130, and templates/checks.md:7–9: the new text leaves long lines in the wrapped prose.

plugins/factory/agents/builder.md:117 and 128–130, and templates/checks.md:7–9: the new text leaves long lines in the wrapped prose. Re-wrap.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the sentence about a `none` or `n/a` reason sits in the middle of an already long line.

plugins/factory/agents/builder.md:340: the sentence about a `none` or `n/a` reason sits in the middle of an already long line.

Evidence: plugins/factory/agents/builder.md:340
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
