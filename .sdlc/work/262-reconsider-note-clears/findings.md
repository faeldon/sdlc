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

## F1. [nit] [correctness] `scripts/factory_records.py` and `factory.py` — `RECONSIDER_LOOK` and the first-sentence regex are duplicated across the two files.

`scripts/factory_records.py` and `factory.py` — `RECONSIDER_LOOK` and the first-sentence regex are duplicated across the two files. This is the repo's intended pinned-copy pattern, and the tests cover it.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the added parenthetical makes one very long line, so rewrap it.

plugins/factory/README.md:78: the added parenthetical makes one very long line, so rewrap it.

Evidence: plugins/factory/README.md:78
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [correctness] `scripts/sdlc.py` (`cli_status`): the `_park_deadline_at` read moved out of the loop, so every `status` now does one `git show` of the base config even with no change at `build`.

`scripts/sdlc.py` (`cli_status`): the `_park_deadline_at` read moved out of the loop, so every `status` now does one `git show` of the base config even with no change at `build`. Before, it ran only for a change at `build`. It is cheaper when several changes are at `build` and dearer when none are.

Evidence: reviews/land-2/code.md
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F4. [nit] [correctness] the `RECONSIDER_LOOK` and first-sentence regex copies are pinned by the parametrised test, so this is the intended pattern.

`scripts/factory_records.py`: the `RECONSIDER_LOOK` and first-sentence regex copies are pinned by the parametrised test, so this is the intended pattern.

Evidence: scripts/factory_records.py
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F5. [nit] [context] the new parenthetical in the status-text list is a long run-on that now covers both the section and the look it is filed as.

docs/REFERENCE.md:720: the new parenthetical in the status-text list is a long run-on that now covers both the section and the look it is filed as. Splitting it would help.

Evidence: docs/REFERENCE.md:720
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F6. [nit] [context] the added parenthetical makes the line overlong.

plugins/factory/README.md:89: the added parenthetical makes the line overlong. Wrapping it would help.

Evidence: plugins/factory/README.md:89
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
