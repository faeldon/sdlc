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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the reflow leaves a dangling `and` on a line of its own, "give, and".

plugins/factory/README.md:98: the reflow leaves a dangling `and` on a line of its own, "give, and". Rewrap the paragraph.

Evidence: plugins/factory/README.md:98
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] No test pins that the rerun after a failed commit (`_commit_failed()`) rebuilds the same `impact=`/`proposed=` trailer.

tests/test_land.py: No test pins that the rerun after a failed commit (`_commit_failed()`) rebuilds the same `impact=`/`proposed=` trailer. The plan says both runs pass it.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F3. [nit] [correctness] Only the person's `none` impact over an approver's part is untested.

tests/test_train.py: Only the person's `none` impact over an approver's part is untested. `IMPACTS` includes `none`, but every stored-impact test uses `major`, `minor` or `patch`.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [important] [context] This describes the `Sdlc-Landed` trailer and its fields, and it now omits that the line carries `impact=<yours> proposed=<theirs>` when the person changed the impact at the landing (the diff adds `impact=` and `proposed=` before any `unreviewed=`).

docs/REFERENCE.md:1736: This describes the `Sdlc-Landed` trailer and its fields, and it now omits that the line carries `impact=<yours> proposed=<theirs>` when the person changed the impact at the landing (the diff adds `impact=` and `proposed=` before any `unreviewed=`). Add after "…`unreviewed=unknown`… never in a trailer." a sentence along these lines: "A change whose impact the person changed at the landing says so on the same line, `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, before any `unreviewed=`; a landing without them shipped the approver's impact." `scripts/metrics.py`'s docstring already says this, but REFERENCE.md is the host-facing contract for the trailer.

Evidence: docs/REFERENCE.md:1736
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] the edit left a line break in the middle of the sentence ("or the one you give, and" on its own short line), and the wrapped text is uneven.

plugins/factory/README.md:98-99: the edit left a line break in the middle of the sentence ("or the one you give, and" on its own short line), and the wrapped text is uneven. Reflow it.

Evidence: plugins/factory/README.md:98-99
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] the edit leaves a long line ("the unreviewed count to `Sdlc-Totals` …") next to short ones; rewrap the paragraph.

docs/REFERENCE.md:1741: the edit leaves a long line ("the unreviewed count to `Sdlc-Totals` …") next to short ones; rewrap the paragraph.

Evidence: docs/REFERENCE.md:1741
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] no test stores or lands a person's `none` impact over an approver's part.

tests/test_train.py: no test stores or lands a person's `none` impact over an approver's part. `IMPACTS` includes `none`, but every stored-impact test uses `major`, `minor` or `patch`.

Evidence: tests/test_train.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F8. [nit] [context] the bullet now breaks after "or the one you give, and" and leaves a short dangling line, so it reads awkwardly; reflow it.

plugins/factory/README.md:98: the bullet now breaks after "or the one you give, and" and leaves a short dangling line, so it reads awkwardly; reflow it.

Evidence: plugins/factory/README.md:98
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
