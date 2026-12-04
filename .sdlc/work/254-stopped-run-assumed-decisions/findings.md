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

Skill evals: ran, 1 of 3; environment: ship, ship-open-finding; run: .sdlc/reports/cases-2026-12-04-6

## F1. [nit] [correctness] `_tick_confirmed` reads the ledger back from disk after `open_ledger` has already parsed it.

scripts/sdlc.py:4343: `_tick_confirmed` reads the ledger back from disk after `open_ledger` has already parsed it. The ledger could change between the two reads, so `lines[i]` might no longer be the default line. It's a small window, but a check that `lines[i]` still matches `LEDGER_RE` as an open default would stop a wrong-line tick.

Evidence: scripts/sdlc.py:4343
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] docs/REFERENCE.md:~947: the new `decisions` sentence is one long run-on, and the line before `tracked edits and its own folder` is now over-wide.

docs/REFERENCE.md:~947: the new `decisions` sentence is one long run-on, and the line before `tracked edits and its own folder` is now over-wide. Splitting the `decisions` part into its own sentence would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [correctness] `_tick_confirmed` uses `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line.

scripts/sdlc.py:4343: `_tick_confirmed` uses `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line. That is fine if the landing's tick does the same, and a pinning test asserts they match.

Evidence: scripts/sdlc.py:4343
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F4. [nit] [context] docs/REFERENCE.md:~960: the new `decisions` sentence runs into "`sdlc.py ship` stages the change's…" on one long line, so the paragraph is harder to scan than before.

docs/REFERENCE.md:~960: the new `decisions` sentence runs into "`sdlc.py ship` stages the change's…" on one long line, so the paragraph is harder to scan than before. Start a new sentence on its own line or split the paragraph.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F5. [nit] [correctness] `_tick_confirmed` builds the tick with `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line.

scripts/sdlc.py:4343: `_tick_confirmed` builds the tick with `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line. The pinning test asserts it matches the landing's tick for the same input.

Evidence: scripts/sdlc.py:4343
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F6. [nit] [context] docs/REFERENCE.md:~955-960: the new `decisions` sentences leave a very long line before "`sdlc.py ship` stages…"; rewrapping would help.

docs/REFERENCE.md:~955-960: the new `decisions` sentences leave a very long line before "`sdlc.py ship` stages…"; rewrapping would help.

Evidence: reviews/land-2/docs.md
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
