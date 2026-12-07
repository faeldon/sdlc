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

## F1. [nit] [correctness] `depends_ids()` reads `depends_on: [288] # why` as the ids `288`, `#`, `why`, because the `DEP_ID_RE` scan has no comment cut.

plugins/factory/scripts/factory.py:1731: `depends_ids()` reads `depends_on: [288] # why` as the ids `288`, `#`, `why`, because the `DEP_ID_RE` scan has no comment cut. The junk ids come out as `unknown` warnings and would be written into `depends_on:` by a hold. Cut the value at ` #` before scanning.

Evidence: plugins/factory/scripts/factory.py:1731
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `held_question()` lowercases the first letter of the original question (`body[:1].lower()`) to join it after "Or".

plugins/factory/scripts/factory.py:1604: `held_question()` lowercases the first letter of the original question (`body[:1].lower()`) to join it after "Or". That would damage a question that opens with an identifier or a proper noun. Today's wording starts with "Build", so it's fine.

Evidence: plugins/factory/scripts/factory.py:1604
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `waits_on()` runs `_changed_paths()` once for every other open change on each `start`.

plugins/factory/scripts/factory.py:1693: `waits_on()` runs `_changed_paths()` once for every other open change on each `start`. It only does so when the drafts name a tracked path. This is cheap at today's scale, so nothing to fix now.

Evidence: plugins/factory/scripts/factory.py:1693
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `test_hold_writes_depends_on_in_place_and_starts_nothing` only checks that `SINCE:` starts with `20`, not that it is a UTC stamp.

tests/test_factory.py:340: `test_hold_writes_depends_on_in_place_and_starts_nothing` only checks that `SINCE:` starts with `20`, not that it is a UTC stamp. A format check would be tighter.

Evidence: tests/test_factory.py:340
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the new paragraph says the hold-first question appears "on a change no builder has started".

plugins/factory/README.md:45: the new paragraph says the hold-first question appears "on a change no builder has started". For a seed it appears whenever anything is waited on, because a seed has no builder yet. This is correct as written, but it would be clearer to add "(a seed always)" {docs S low}.

Evidence: plugins/factory/README.md:45
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
