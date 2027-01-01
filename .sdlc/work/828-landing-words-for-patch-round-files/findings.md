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

## F1. [important] [correctness] An `auto` landing at stage test whose patch rounds can't be read no longer gets the specific ROUNDS_UNREAD refusal.

plugins/factory/scripts/landing.py:3558: An `auto` landing at stage test whose patch rounds can't be read no longer gets the specific ROUNDS_UNREAD refusal. `_land_readiness()` now passes `round_owners()` into `land_signals()`, which adds ROUNDS_UNREAD as a signal. The `by == "auto" and signals` check then returns 'the gate is the person's: ...' first, so the `_land_step()` refusal for this case can no longer be reached by an auto landing. Fix: check `owners is None` in `_land_readiness()` at stage test or after a failed commit and return ROUNDS_UNREAD as the refusal, or confirm the new wording is intended. Failure scenario: The autopilot lands a change at stage test whose round tree git can't read. The refusal changes from ROUNDS_UNREAD, through `_land_refused` with its board plain line and record, to a plain signals refusal. Anything that keys on that refusal or plain line now sees a different outcome.

Evidence: plugins/factory/scripts/landing.py:3558
Class: code review, round 1
Disposition: intentional
Reason: this is what the intent's Approach 1 and Outcome 1 ask for. An unread reading is now a signal, and every signal under `auto` is refused this way. The refusal still carries ROUNDS_UNREAD's words and comes before any write. The train reads `_land_readiness()` itself (train.py:1530) and ejects on its refusal, so the change is still put back, and now before a train starts on it (O6). A put-back's ROUNDS_UNREAD already went out this plain way, through `unmade_refusal()`.
By: code

## F2. [important] [correctness] At a first landing, a file that was untracked before a patch round and that the round then changed is still refused in 733's stray words ('not in the build's snapshot').

plugins/factory/scripts/landing.py:3787: At a first landing, a file that was untracked before a patch round and that the round then changed is still refused in 733's stray words ('not in the build's snapshot'). Those words give no way out that keeps the round's edit. `_ship_args()` never reads the new `owners["before"]`, so the wording fix only reaches a put-back. Fix: where a stray is in `owners["before"]`, word it with `BEFORE_SAID`/`BEFORE_WAY` at a first landing too, or state in the README that this gap is deliberate. Failure scenario: At stage test, scratch.txt is untracked, then patch round 1 opens and edits it. `land` refuses with 'untracked outside the change's folder, not in the build's snapshot: scratch.txt'. The usual cure for a stray is to delete it, and the person who does that loses round 1's reviewed edit. This is the outcome O2 says must never happen.

Evidence: plugins/factory/scripts/landing.py:3787
Class: code review, round 1
Disposition: intentional
Reason: the intent limits the new words to the put-back. Its Constraints say "Only the words for one case change", and its Problem and Outcome name that case. The first landing's plain line (UNSNAPPED) also already offers a way that keeps the edit ("or stage it with git add"). Widening the words to the first landing would be a new change, not this round's.
By: code

## F3. [important] [correctness] The new `BEFORE_WAY` words tell the person to remove the file and 'have a patch round add it back'.

plugins/factory/scripts/landing.py:3907: The new `BEFORE_WAY` words tell the person to remove the file and 'have a patch round add it back'. A patch round's opening shows them (`patch_round._unmade_named()`, via patch-round.md, 'the round opens all the same') only after that round's ask has recorded the file in `UNTRACKED:`. If the person follows the words inside the round that showed them, `_rounds_made()` puts the file in that round's `there`, so the round never makes it, and the landing refuses it again as `before` that round. Fix: say the file must be removed before the next round is opened, and have a round that opens with such a file refuse, or ask first, before it records its ask. Failure scenario: On a put-back, the person runs `factory.py patch 001`. Round 2 opens and records UNTRACKED: scratch.txt, then shows 'there before patch round 1 opened...: keep a copy..., remove it here and have a patch round add it back'. The person removes scratch.txt and lets round 2 write it back. `land` refuses 'there before patch round 2 opened, and changed by it', and the loop never converges. The new test only passes because it removes the file before round 2 opens.

Evidence: plugins/factory/scripts/landing.py:3907
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] The test for "before the landing commit" here is `stage == "test" or _commit_failed(...)`.

plugins/factory/scripts/landing.py:3558: The test for "before the landing commit" here is `stage == "test" or _commit_failed(...)`. `_unreviewed_at_test()` says the same thing as `stage == "test" or (stage == "shipped" and _commit_failed(...))`. The two readings of one rule could drift apart. A shared predicate may not work, since the builder says a helper broke the stage-lifecycle tests, but matching the wording would help

Evidence: plugins/factory/scripts/landing.py:3558
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] When `_land_readiness()` passes an `owners` of `None` (rounds read but unread), `owners or round_owners(...)` reads the rounds a second time.

plugins/factory/scripts/landing.py:2024: When `_land_readiness()` passes an `owners` of `None` (rounds read but unread), `owners or round_owners(...)` reads the rounds a second time. It only happens on the unread path, just before `land` refuses anyway. Testing `owners is None and not read` would save the repeat read

Evidence: plugins/factory/scripts/landing.py:2024
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [contract] if `round_owners()` returns None, a first landing reads it again here when `owners` is None, though git's answers are usually cached for the call

plugins/factory/scripts/landing.py:2024: if `round_owners()` returns None, a first landing reads it again here when `owners` is None, though git's answers are usually cached for the call

Evidence: plugins/factory/scripts/landing.py:2024
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F7. [nit] [context] the closing clause "as on a put-back" is terse, so a reader may not see it means the unread-records signal.

plugins/factory/README.md:1195: the closing clause "as on a put-back" is terse, so a reader may not see it means the unread-records signal.

Evidence: plugins/factory/README.md:1195
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F8. [nit] [correctness] A round that opens with such a file still there could say so in its own opening, so the person learns it before finishing the round.

plugins/factory/scripts/landing.py:3910: A round that opens with such a file still there could say so in its own opening, so the person learns it before finishing the round. `patch-round.md` does this only in prose

Evidence: plugins/factory/scripts/landing.py:3910
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [correctness] the edited sentence now runs past the line width, so rewrap it

plugins/factory/skills/build/patch-round.md:38: the edited sentence now runs past the line width, so rewrap it

Evidence: plugins/factory/skills/build/patch-round.md:38
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [context] "as on a put-back" still doesn't say it means the unread-records signal, so a reader has to guess what `land-check` names.

plugins/factory/README.md:1196: "as on a put-back" still doesn't say it means the unread-records signal, so a reader has to guess what `land-check` names.

Evidence: plugins/factory/README.md:1196
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
