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

## F1. [nit] [correctness] `_questions()` calls `change_records.questions_reading(reading)` outside any guard.

scripts/retro.py:4437: `_questions()` calls `change_records.questions_reading(reading)` outside any guard. If the backup or `own_only()` raised (a locked or corrupt reading), `retro` would stop, although R6 says a question never stops the retrospective. Catching `sqlite3.Error` there and marking every runnable question `failed` with the reason would close the gap.

Evidence: scripts/retro.py:4437
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `shown()` turns a failed `git show` (`_git` returns None) into empty bytes.

scripts/retro.py:4420: `shown()` turns a failed `git show` (`_git` returns None) into empty bytes. That question then reads as `off` with no word, when it should say it couldn't be read. Returning a `why` instead would fix it.

Evidence: scripts/retro.py:4420
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the edited list line is now longer than the paragraph's wrap width, so it needs a re-wrap.

docs/REFERENCE.md:3644: the edited list line is now longer than the paragraph's wrap width, so it needs a re-wrap.

Evidence: docs/REFERENCE.md:3644
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] the reflowed placeholder line now runs well past the wrapping of its neighbours.

docs/REFERENCE.md:3644: the reflowed placeholder line now runs well past the wrapping of its neighbours. Rewrap it.

Evidence: docs/REFERENCE.md:3644
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the same applies to "file, rebuilding it when stale, and `/sdlc:survey` reads it only while…".

docs/REFERENCE.md:3741: the same applies to "file, rebuilding it when stale, and `/sdlc:survey` reads it only while…".

Evidence: docs/REFERENCE.md:3741
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
