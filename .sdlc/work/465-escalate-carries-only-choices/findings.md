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

## F1. [nit] [correctness] `held_looks()` rebuilds its regex with `re.escape(...).replace(":", "")`.

`plugins/factory/scripts/landing.py:2281`: `held_looks()` rebuilds its regex with `re.escape(...).replace(":", "")`. A plain prefix match plus a `(\d+):` capture would be easier to read and wouldn't depend on how `re.escape` treats colons.

Evidence: plugins/factory/scripts/landing.py:2281
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `tests/test_factory_decisions.py` (shown and risk shape tests): no real approver reply carries `- SHOWN:` or `- RISK:` yet, so the shapes are builder-invented.

`tests/test_factory_decisions.py` (shown and risk shape tests): no real approver reply carries `- SHOWN:` or `- RISK:` yet, so the shapes are builder-invented. After the first factory run that uses them, copy a real `decision.md` into the fixtures.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: names no path, so it can't be filed as a nit
By: code

## F3. [nit] [contract] `_dispose()` decides whether a look is already held by searching for its `look_mark()` anywhere in the `entries.md` text.

plugins/factory/scripts/landing.py:2283: `_dispose()` decides whether a look is already held by searching for its `look_mark()` anywhere in the `entries.md` text. A look's own text (the approver's) that quotes another look's mark would make a later rerun skip that filing. The trailing colon keeps `D1` from matching `D10`, and a first run writes everything in one go. Matching the mark only at the start of a body line would close this gap

Evidence: plugins/factory/scripts/landing.py:2283
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [context] `look = 2` stays in the sample config as an "unused" key.

plugins/factory/README.md:1209: `look = 2` stays in the sample config as an "unused" key. A reader may wonder whether to remove it. A short pointer to whether `[autopilot.debt_weights]` still accepts it would help.

Evidence: plugins/factory/README.md:1209
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the sentence that lists the `decide D<n>` and `restart` outcomes runs to one very long parenthetical.

docs/REFERENCE.md:1000-1013: the sentence that lists the `decide D<n>` and `restart` outcomes runs to one very long parenthetical. Splitting it into a short list would be easier to scan.

Evidence: docs/REFERENCE.md:1000-1013
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] it is not obvious that `look` in `debt_weights` and the "a look is yours alone" rule are the same change.

plugins/factory/README.md:1297-1303: it is not obvious that `look` in `debt_weights` and the "a look is yours alone" rule are the same change.

Evidence: plugins/factory/README.md:1297-1303
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [contract] `ESCALATION_NEEDS` (from 457, brought in by the rebase) still lists `"acknowledge "`, which `needs_of()` no longer emits since this change.

scripts/board.py:702: `ESCALATION_NEEDS` (from 457, brought in by the rebase) still lists `"acknowledge "`, which `needs_of()` no longer emits since this change. Drop it, and decide whether `"restart it: "` belongs there or in the `other` state on purpose

Evidence: scripts/board.py:702
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F8. [nit] [context] the "needs you" sentence is one very long run-on and hard to scan

docs/REFERENCE.md:1011-1024: the "needs you" sentence is one very long run-on and hard to scan

Evidence: docs/REFERENCE.md:1011-1024
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
