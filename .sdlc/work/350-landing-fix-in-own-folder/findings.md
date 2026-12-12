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

## F1. [nit] [correctness] the records-only refusal case writes nothing under `reviews/`, one of the record folders the plan says never counts; add one file there

tests/test_land.py:5542: the records-only refusal case writes nothing under `reviews/`, one of the record folders the plan says never counts; add one file there

Evidence: tests/test_land.py:5542
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] the new line runs past the file's wrap width ("…goes to the approver before it runs.

plugins/factory/README.md:184: the new line runs past the file's wrap width ("…goes to the approver before it runs. Your words for it go into the change's")

Evidence: plugins/factory/README.md:184
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

tests/test_land.py:5528: no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

Evidence: tests/test_land.py:5528
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F4. [nit] [correctness] the order assertion stops at `review` and never places `accept` after `checks`, or shows that `accept` ran again on the shortened file; assert that too, for example from the second attempt in `build/land-accept.md`

tests/test_train.py:3735: the order assertion stops at `review` and never places `accept` after `checks`, or shows that `accept` ran again on the shortened file; assert that too, for example from the second attempt in `build/land-accept.md`

Evidence: tests/test_train.py:3735
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the new sentence about `checks.md` now sits just before "Your words for it go into…", so "it" reads as `checks.md`, not the fix; say "Your words for the fix" and rewrap the long line

plugins/factory/README.md:185: the new sentence about `checks.md` now sits just before "Your words for it go into…", so "it" reads as `checks.md`, not the fix; say "Your words for the fix" and rewrap the long line

Evidence: plugins/factory/README.md:185
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] "a `checks.md` it changed goes through `checks` before any `accept`" (and README.md:185, "goes to the approver before it runs") leaves out one case: a changed command that isn't on the read-only list stops at `accept` without reaching the approver (`checks_clearance()`).

plugins/factory/skills/land/SKILL.md:295: "a `checks.md` it changed goes through `checks` before any `accept`" (and README.md:185, "goes to the approver before it runs") leaves out one case: a changed command that isn't on the read-only list stops at `accept` without reaching the approver (`checks_clearance()`). Nothing runs unapproved, and the `checks` and `accept` entries already say this, so adding "when read-only, else the loop stops" would be enough

Evidence: plugins/factory/skills/land/SKILL.md:295
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
