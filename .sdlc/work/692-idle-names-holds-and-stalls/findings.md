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

## F1. [nit] [correctness] `hold_spans()` returns `[]` for a plain hold with no later run start.

scripts/run_records.py:3379: `hold_spans()` returns `[]` for a plain hold with no later run start. That makes `idle_hold=0` rather than leaving the field out. The Constraints say a hold that can't be read leaves its field out, never 0. Returning None in that case, or saying in the docstring that 0 is meant, would settle it. In practice a built change always has a run after its hold.

Evidence: scripts/run_records.py:3379
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_idle_waits_read_a_holds_span` has no case for an unreadable `RELEASED:` on a hold with a readable `SINCE:`.

tests/test_modules.py: `test_idle_waits_read_a_holds_span` has no case for an unreadable `RELEASED:` on a hold with a readable `SINCE:`. The code falls back to the next run's start, and a reversion would go unseen.

Evidence: tests/test_modules.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the line "each with its count, and the report names them after the ready wait's.

docs/REFERENCE.md:3861: the line "each with its count, and the report names them after the ready wait's. A row of `runs/machine-waits.jsonl`…" runs far past the file's wrap width. Re-wrap it.

Evidence: docs/REFERENCE.md:3861
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] "A change built by hand, one with no events…" also runs past the wrap width after the edit.

docs/REFERENCE.md:3855: "A change built by hand, one with no events…" also runs past the wrap width after the edit. Re-wrap it with the same fix.

Evidence: docs/REFERENCE.md:3855
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
