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

## F1. [nit] [correctness] `unbuilt_answers()`'s docstring was re-wrapped, leaving a ragged line ("a vouched answered record" followed by a short line).

`plugins/factory/scripts/factory.py:4648`: `unbuilt_answers()`'s docstring was re-wrapped, leaving a ragged line ("a vouched answered record" followed by a short line).

Evidence: plugins/factory/scripts/factory.py:4648
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the rule takes any `D<n>` anywhere in the question's text.

`plugins/factory/scripts/factory.py:4640`: the rule takes any `D<n>` anywhere in the question's text. The intent's open question recommended a `D<m>` before the first ` → `. The question text is already cut before the arrow, so this is equivalent. A prose "D1" that names something else could still match, but it needs a builder line with that id to be followed, so the risk is low.

Evidence: plugins/factory/scripts/factory.py:4640
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] this passage covers an *open* default that "no later builder round says it built".

`plugins/factory/README.md:1916`: this passage covers an *open* default that "no later builder round says it built". It could say that an open one echoing a followed builder default isn't counted. That depends on whether the escalation check reads `unbuilt_answers()`, and I did not trace it, so it may not apply.

Evidence: plugins/factory/README.md:1916
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] "an answer no builder report says BUILT for" is still true as a rule.

`plugins/factory/README.md:1029`: "an answer no builder report says BUILT for" is still true as a rule. A short mention of the echo exception would help, but one is already at line 182.

Evidence: plugins/factory/README.md:1029
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
