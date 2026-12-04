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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

## F1. [nit] [correctness] the line "it escalates, and with it the change.

plugins/factory/skills/build/SKILL.md:67: the line "it escalates, and with it the change. The landing's question shows them all, and `/sdlc-factory:decide NNN`" now runs over the ~100-column wrap the rest of the paragraph keeps; rewrap it

Evidence: plugins/factory/skills/build/SKILL.md:67
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [important] [context] the diagram quotes the supervisor's report as `"ready to ship"`.

plugins/factory/README.md:60: the diagram quotes the supervisor's report as `"ready to ship"`. The diff changes Step 4's wording to `ready to land`. Edit the quote to `"ready to land"`.

Evidence: plugins/factory/README.md:60
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [important] [context] it says the supervisor "says it's ready to ship", and that "ready" lists the changes "in the order to ship them".

plugins/factory/README.md:72: it says the supervisor "says it's ready to ship", and that "ready" lists the changes "in the order to ship them". Both now describe wording the diff replaced. Edit the first to "ready to land" and the second to "the order to land them". This paragraph also ends "The supervisor never ships: you land them.", which is fine to keep.

Evidence: plugins/factory/README.md:72
Class: docs review, round 1
Disposition: fixed
By: docs

## F4. [nit] [context] this paragraph still leads with `/sdlc:ship` as the way a factory change goes forward, with land as the "Or".

plugins/factory/README.md:39: this paragraph still leads with `/sdlc:ship` as the way a factory change goes forward, with land as the "Or". The new build skill puts land first. Consider reordering.

Evidence: plugins/factory/README.md:39
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] "the changes ready to ship and their order (`ready`)" is a description of the `ready` command, not a quote of the report.

plugins/factory/README.md:752: "the changes ready to ship and their order (`ready`)" is a description of the `ready` command, not a quote of the report. It is optional to change.

Evidence: plugins/factory/README.md:752
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [context] the edited line is now longer than the roughly 100-column wrap of its neighbours.

plugins/factory/skills/build/SKILL.md:67: the edited line is now longer than the roughly 100-column wrap of its neighbours.

Evidence: plugins/factory/skills/build/SKILL.md:67
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [important] [correctness] the same "ready to ship" wording the diff replaced elsewhere remains here: "the changes ready to ship and their order (`ready`)".

plugins/factory/README.md:752: the same "ready to ship" wording the diff replaced elsewhere remains here: "the changes ready to ship and their order (`ready`)". Edit it to "ready to land" so the README is consistent with the lines changed at 60 and 72.

Evidence: plugins/factory/README.md:752
Class: code review, round 2
Disposition: recorded
By: code

## F8. [nit] [correctness] the line "it escalates, and with it the change.

plugins/factory/skills/build/SKILL.md:107: the line "it escalates, and with it the change. The landing's question shows them all, and `/sdlc-factory:decide NNN`" runs over the ~100-column wrap the rest of the paragraph keeps; rewrap it

Evidence: plugins/factory/skills/build/SKILL.md:107
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [context] "the changes ready to ship and their order (`ready`)" describes the `ready` command, not a quote of the report.

plugins/factory/README.md:752: "the changes ready to ship and their order (`ready`)" describes the `ready` command, not a quote of the report. It is optional to change.

Evidence: plugins/factory/README.md:752
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
