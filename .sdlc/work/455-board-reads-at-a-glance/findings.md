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

## F1. [nit] [correctness] `waited()` formats `created`-based waits with `Math.floor(c.waited / 86400)d`, so a change created today shows `0d`.

scripts/board.html:1263: `waited()` formats `created`-based waits with `Math.floor(c.waited / 86400)d`, so a change created today shows `0d`. Showing `<1d` or nothing would read better.

Evidence: scripts/board.html:1263
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] Requirements has two items numbered 31, the R31 docs requirement and the added R32 line

`.sdlc/work/455-board-reads-at-a-glance/spec.md`: Requirements has two items numbered 31, the R31 docs requirement and the added R32 line

Evidence: .sdlc/work/455-board-reads-at-a-glance/spec.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the `Landing` wording now covers a change that is "being shipped, or committed".

docs/FEATURES.md:166: the `Landing` wording now covers a change that is "being shipped, or committed". I didn't check that against `column()`.

Evidence: docs/FEATURES.md:166
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
