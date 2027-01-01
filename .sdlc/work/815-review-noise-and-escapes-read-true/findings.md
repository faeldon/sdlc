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

## F1. [nit] [correctness] the `agent_findings` docstring sentence now runs "...`same C<k>` whatever C<k> was given; a pre-existing problem `recorded`", which reads as if the semicolon belonged to the drop clause.

plugins/factory/scripts/factory.py:5680: the `agent_findings` docstring sentence now runs "...`same C<k>` whatever C<k> was given; a pre-existing problem `recorded`", which reads as if the semicolon belonged to the drop clause. Rephrase it.

Evidence: plugins/factory/scripts/factory.py:5680
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the edit leaves a stray `and` on its own line, and the sentence wraps unevenly ("…before as it ended, then saying what that one reads with every bug reported since.

docs/REFERENCE.md:2945-2955: the edit leaves a stray `and` on its own line, and the sentence wraps unevenly ("…before as it ended, then saying what that one reads with every bug reported since. And `important`…"). Rewrapping it would read better.

Evidence: docs/REFERENCE.md:2945-2955
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] the scorecard-rows list is now one long line after the edit.

docs/REFERENCE.md:3576-3582: the scorecard-rows list is now one long line after the edit. It needs a rewrap only.

Evidence: docs/REFERENCE.md:3576-3582
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
