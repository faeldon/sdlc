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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-20-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [contract] show kept deploy output in `status` with control characters escaped, so a deploy's relayed output can't send escape sequences to the terminal

scripts/sdlc.py:14185: show kept deploy output in `status` with control characters escaped, so a deploy's relayed output can't send escape sequences to the terminal

Evidence: scripts/sdlc.py:14185
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F2. [nit] [context] the "A host's `SDLC-OWED:` lines are no longer read…" sentence runs far past the file's wrapped width, and so does the line at :1112 ("holding the deploys waiting on the person…").

docs/REFERENCE.md:179: the "A host's `SDLC-OWED:` lines are no longer read…" sentence runs far past the file's wrapped width, and so does the line at :1112 ("holding the deploys waiting on the person…"). Rewrap both.

Evidence: docs/REFERENCE.md:179
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] the old-record sentence is easy to miss in the deploy paragraph.

docs/REFERENCE.md:179: the old-record sentence is easy to miss in the deploy paragraph. A short pointer to the `older-deploy-record` shim in `.sdlc/deprecations.toml` would help a reader find where it goes away (3.1.0).

Evidence: docs/REFERENCE.md:179
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [correctness] the last `owed|pending` grep in "The docs say two states" is scoped to a single line, so a doc that later wraps a sentence could dodge it

`checks.md`: the last `owed|pending` grep in "The docs say two states" is scoped to a single line, so a doc that later wraps a sentence could dodge it

Evidence: checks.md
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F5. [nit] [context] this line (the `SDLC-OWED:` note) runs past the wrapped column width the rest of the paragraph keeps, so rewrap it.

docs/REFERENCE.md:179: this line (the `SDLC-OWED:` note) runs past the wrapped column width the rest of the paragraph keeps, so rewrap it.

Evidence: docs/REFERENCE.md:179
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F6. [nit] [context] "holding the deploys waiting on the person, then Needs you cards" is also longer than the surrounding wrap.

docs/REFERENCE.md:1117: "holding the deploys waiting on the person, then Needs you cards" is also longer than the surrounding wrap.

Evidence: docs/REFERENCE.md:1117
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
