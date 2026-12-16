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

## F1. [nit] [correctness] the fallback's condition `undone[2:4] != (None, None) or undone[5] is not None` is hard to read as an index expression; unpack the tuple into names.

`plugins/factory/scripts/evidence.py:1050`: the fallback's condition `undone[2:4] != (None, None) or undone[5] is not None` is hard to read as an index expression; unpack the tuple into names.

Evidence: plugins/factory/scripts/evidence.py:1050
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the parenthetical list of rules the check applies names a run the harness refused.

plugins/factory/README.md:580: the parenthetical list of rules the check applies names a run the harness refused. It leaves out the two new rules: a call a hook refused (judged as a run, passed by a `! ` citation) and doubled backslashes read once. Both are in `evidence.py`'s docstring, which the list points to, so the list is illustrative. Add them only if you want the list to be complete.

Evidence: plugins/factory/README.md:580
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] the `by_cause` examples don't name the new `hook-refused` cause.

docs/REFERENCE.md:1764: the `by_cause` examples don't name the new `hook-refused` cause. The list ends with "and the rest", so this is not false.

Evidence: docs/REFERENCE.md:1764
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
