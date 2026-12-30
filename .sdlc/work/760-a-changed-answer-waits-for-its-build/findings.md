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

## F1. [nit] [correctness] the `cmd_restart()` docstring rewraps awkwardly, with a stub line "only the change's" after the addition.

plugins/factory/scripts/factory.py:9843: the `cmd_restart()` docstring rewraps awkwardly, with a stub line "only the change's" after the addition. Rewrap the paragraph.

Evidence: plugins/factory/scripts/factory.py:9843
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `unbuilt_answers()` now carries `changed_default()`'s test twice, once in the `why` computation and once in the guard.

plugins/factory/scripts/factory.py:4796: `unbuilt_answers()` now carries `changed_default()`'s test twice, once in the `why` computation and once in the guard. This is harmless but easy to drift apart. It could branch on `why == "changed" and d["kind"] == "default"` as core does.

Evidence: plugins/factory/scripts/factory.py:4796
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the new sentence is long.

plugins/factory/README.md:1086: the new sentence is long. "only a builder the record shows had your answer clears it, one the loop sent it to, a done patch round sent it, or, after a restart…" runs together and is hard to parse. Splitting it into a short list would read better.

Evidence: plugins/factory/README.md:1086
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
