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

## F1. [nit] [correctness] the retry branch writes `retried`, `failed` and `failed_print` into the in-memory state during a reading.

plugins/factory/scripts/landing.py:3357: the retry branch writes `retried`, `failed` and `failed_print` into the in-memory state during a reading. If a later step in that reading returns without `write_train`, the clear is lost and the next reading retries again. That is harmless, because the retry is idempotent. A short comment saying so would help.

Evidence: plugins/factory/scripts/landing.py:3357
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_carry_fix` is called from `_train_eject` even when a fix was stored and `done: True`.

plugins/factory/scripts/landing.py:3643: `_carry_fix` is called from `_train_eject` even when a fix was stored and `done: True`. That matches R2. It also means a fix that landed and was then ejected on a later gate is carried again, which is the intended behaviour. The docstring could say so.

Evidence: plugins/factory/scripts/landing.py:3643
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `carried_fix()` matches a vouched file by content alone, so the same `R<n>` written again after `land-fix --commit` removed it reads as carried again.

plugins/factory/scripts/landing.py:3631: `carried_fix()` matches a vouched file by content alone, so the same `R<n>` written again after `land-fix --commit` removed it reads as carried again. Putting the train's `began` in the file would tie it to one put-back

Evidence: plugins/factory/scripts/landing.py:3631
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] R5 says `land-fix --commit` also removes the carried file on `FIX: ALREADY MADE`.

tests/test_train.py:3027: R5 says `land-fix --commit` also removes the carried file on `FIX: ALREADY MADE`. The end-to-end test only covers the case where the fix is made, and the existing already-made test (`test_a_train_fix_already_made_goes_on_to_the_gate`) has no carried file. Add a carried-then-already-made case that asserts the file is gone after the next record amend.

Evidence: tests/test_train.py:3027
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F5. [nit] [context] AGENTS.md:~560: the autopilot paragraph lists what autopilot holds (`hold_causes()`: guards, own paths, `CONTRACT`/`RELAX` lines) but not a carried landing fix.

AGENTS.md:~560: the autopilot paragraph lists what autopilot holds (`hold_causes()`: guards, own paths, `CONTRACT`/`RELAX` lines) but not a carried landing fix. The factory README says it, so this is optional.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
