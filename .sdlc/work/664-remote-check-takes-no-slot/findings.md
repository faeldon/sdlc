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

## F1. [nit] [correctness] the added lines are longer than the surrounding wrap, as are the README lines at `plugins/factory/README.md` ~590, ~3640 and ~3653

docs/REFERENCE.md:664: the added lines are longer than the surrounding wrap, as are the README lines at `plugins/factory/README.md` ~590, ~3640 and ~3653

Evidence: docs/REFERENCE.md:664
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the new lines run past the repo's usual wrap width, as do the edits at lines 3644 and 3653.

docs/REFERENCE.md:664: the new lines run past the repo's usual wrap width, as do the edits at lines 3644 and 3653.

Evidence: docs/REFERENCE.md:664
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] the "(664)" tag in the new prose follows the README's own habit of citing change numbers.

plugins/factory/README.md:680: the "(664)" tag in the new prose follows the README's own habit of citing change numbers. It's fine, but the sentence is dense.

Evidence: plugins/factory/README.md:680
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [correctness] the two added phrases ("or a remote check") make the lines run past the file's wrap width.

docs/REFERENCE.md:3649: the two added phrases ("or a remote check") make the lines run past the file's wrap width. Not a blocker.

Evidence: docs/REFERENCE.md:3649
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F5. [nit] [context] the edited lines run past the usual wrap width.

docs/REFERENCE.md:3646: the edited lines run past the usual wrap width.

Evidence: docs/REFERENCE.md:3646
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
