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

## F1. [nit] [correctness] Landing's `rebase and ship again` mark still shows for a shipped change with no need.

`scripts/sdlc.py:15968`: Landing's `rebase and ship again` mark still shows for a shipped change with no need. The builder's note says the mark is already dropped once a need exists, so this only matters if a begin stop is somehow unread.

Evidence: scripts/sdlc.py:15968
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] no test runs begin twice to show the second reason replaces the first, as the intent's open question recommends

tests/test_land.py:5297: no test runs begin twice to show the second reason replaces the first, as the intent's open question recommends

Evidence: tests/test_land.py:5297
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] no test asserts that the Landing pointer for a shipped change with a begin stop omits `rebase and ship again`

scripts/sdlc.py:15968: no test asserts that the Landing pointer for a shipped change with a begin stop omits `rebase and ship again`

Evidence: scripts/sdlc.py:15968
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] it says `landing stopped at <step>` and doesn't mention the `begin: <why>` form added at line 1584.

docs/REFERENCE.md:1737: it says `landing stopped at <step>` and doesn't mention the `begin: <why>` form added at line 1584. The line already points to the Needs-you wording, so this is optional.

Evidence: docs/REFERENCE.md:1737
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the edit left a short ragged line ("moved.

docs/REFERENCE.md:1581-1587: the edit left a short ragged line ("moved. An open finding is never among them: it asks nothing, so a change"). This is only a reflow.

Evidence: docs/REFERENCE.md:1581-1587
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] `.replace(", ", "; ").replace(",", ";")` could be one `.replace(",", ";")` that keeps spaces as they are, since `, ` becomes `; `, so the first call only adds `;` plus a space.

`scripts/sdlc.py:8887`: `.replace(", ", "; ").replace(",", ";")` could be one `.replace(",", ";")` that keeps spaces as they are, since `, ` becomes `; `, so the first call only adds `;` plus a space. The two calls give the same result either way, because the second only sees bare commas.

Evidence: scripts/sdlc.py:8887
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F7. [nit] [correctness] no test runs begin twice for the same change to check that the newest stop replaces the first (the build's F2).

`tests/test_land.py`: no test runs begin twice for the same change to check that the newest stop replaces the first (the build's F2).

Evidence: tests/test_land.py
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [correctness] no test runs begin twice to show the second stop replaces the first

tests/test_land.py:5452: no test runs begin twice to show the second stop replaces the first

Evidence: tests/test_land.py:5452
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F9. [nit] [correctness] no test asserts the Landing pointer drops `rebase and ship again` for a begin stop

tests/test_board.py:3651: no test asserts the Landing pointer drops `rebase and ship again` for a begin stop

Evidence: tests/test_board.py:3651
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F10. [nit] [context] "One that `fresh` refuses for another reason" is a little loose.

plugins/factory/README.md:199: "One that `fresh` refuses for another reason" is a little loose. `begin` also leaves a change out when `resolve --abort` fails, not only when `fresh` refuses.

Evidence: plugins/factory/README.md:199
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
