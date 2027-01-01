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

## F1. [nit] [correctness] `scripts/change_records.py` (`_authorize`): the authorizer also refuses recursive CTEs (`SQLITE_RECURSIVE`) and every `PRAGMA`.

`scripts/change_records.py` (`_authorize`): the authorizer also refuses recursive CTEs (`SQLITE_RECURSIVE`) and every `PRAGMA`. That matches R4's "writing `PRAGMA`" refusal, though it is stricter than the spec says. It may surprise a person who tries `WITH RECURSIVE`, so the REFERENCE entry could mention it.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [pre-existing] [correctness] none found.

none found.

Evidence: reviews/round-1/behaviour.md
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F3. [nit] [context] docs/REFERENCE.md:~3717: the new `records` section is the only place that says `sdlc-retro-cases.json` feeds `records`' `failed_test` rows.

docs/REFERENCE.md:~3717: the new `records` section is the only place that says `sdlc-retro-cases.json` feeds `records`' `failed_test` rows. A one-line pointer from the `retro.test_times` section would help a reader who is looking for that file.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F4. [nit] [correctness] the read-only guard also refuses recursive CTEs (`WITH RECURSIVE`), which the entry's list of refusals doesn't say, so a person who tries one may be surprised.

docs/REFERENCE.md:3745: the read-only guard also refuses recursive CTEs (`WITH RECURSIVE`), which the entry's list of refusals doesn't say, so a person who tries one may be surprised. It is still true, so I'm raising it again word for word.

Evidence: docs/REFERENCE.md:3745
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [context] docs/REFERENCE.md:~3717: the round 1 nit (no pointer from `retro.test_times` to `sdlc-retro-cases.json`) is mostly settled.

docs/REFERENCE.md:~3717: the round 1 nit (no pointer from `retro.test_times` to `sdlc-retro-cases.json`) is mostly settled. The `retro.test_times` section, at line 3217, now names the file and says it feeds `tests.failures`. The `records` section still doesn't name it. It says only "the day of the test names it matched by". A short "(`sdlc-retro-cases.json`)" there would close it.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
