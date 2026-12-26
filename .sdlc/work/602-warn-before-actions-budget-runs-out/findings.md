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

## F1. [nit] [correctness] `log_billed()` calls `now()` twice, once for the row and once for the prune cutoff.

tests/remote_gate.py:1094: `log_billed()` calls `now()` twice, once for the row and once for the prune cutoff. Reusing one value would keep the two consistent

Evidence: tests/remote_gate.py:1094
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `machine_use()` docstring reflow leaves a short, ragged line at "lock is opened read-only"

scripts/sdlc.py:5257: the `machine_use()` docstring reflow leaves a short, ragged line at "lock is opened read-only"

Evidence: scripts/sdlc.py:5257
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [contract] `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`.

plugins/factory/scripts/factory.py:14609: `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`. If someone edits a `base` to begin with `-`, for example `--output=<path>`, git reads it as an option and writes a file. R17 is guarding against exactly that kind of `state.json` edit, but this change doesn't touch the base. Fix: check `base` against a full hex object id before using it, or put `--end-of-options` before the range.

Evidence: plugins/factory/scripts/factory.py:14609
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [contract] `log_billed()`'s read-then-replace of `BILLED_FILE` can lose a row when two gates finish at once; an append-only write (`O_APPEND`, trimmed only on a later rewrite) would avoid it

tests/remote_gate.py:1004: `log_billed()`'s read-then-replace of `BILLED_FILE` can lose a row when two gates finish at once; an append-only write (`O_APPEND`, trimmed only on a later rewrite) would avoid it

Evidence: tests/remote_gate.py:1004
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [context] plugins/factory/README.md:~480: the new `SDLC-REMOTE-WARN` sentence runs into "A bisect's red next to a green ejects" on one overlong line, so the paragraph reflows badly.

plugins/factory/README.md:~480: the new `SDLC-REMOTE-WARN` sentence runs into "A bisect's red next to a green ejects" on one overlong line, so the paragraph reflows badly.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] docs/REFERENCE.md:~860: the new `SDLC-REMOTE-WARN` paragraph sits mid-paragraph, between the remote-rule text and `commands.build`, with no break.

docs/REFERENCE.md:~860: the new `SDLC-REMOTE-WARN` paragraph sits mid-paragraph, between the remote-rule text and `commands.build`, with no break. A blank line would make it easier to find.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] the `machine_use()` docstring has a short, ragged line after "(598 R9): `agents`," left by the conflict merge.

scripts/sdlc.py:5309: the `machine_use()` docstring has a short, ragged line after "(598 R9): `agents`," left by the conflict merge. Reflowing it would read better

Evidence: scripts/sdlc.py:5309
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [correctness] `log_billed()` calls `now()` twice, once for the row and once for the prune cutoff.

tests/remote_gate.py:1094: `log_billed()` calls `now()` twice, once for the row and once for the prune cutoff. One value would keep the two consistent

Evidence: tests/remote_gate.py:1094
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F9. [nit] [context] plugins/factory/README.md:~488: the new `SDLC-REMOTE-WARN` sentence runs the line past the wrapped width, right before "A bisect's red…".

plugins/factory/README.md:~488: the new `SDLC-REMOTE-WARN` sentence runs the line past the wrapped width, right before "A bisect's red…". Re-wrap it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F10. [nit] [context] docs/REFERENCE.md:~861: the new `SDLC-REMOTE-WARN` paragraph starts directly after the "…each step's switch." line with no break.

docs/REFERENCE.md:~861: the new `SDLC-REMOTE-WARN` paragraph starts directly after the "…each step's switch." line with no break. It's readable as is, but it is a new topic.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
