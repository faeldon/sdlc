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

## F1. [nit] [correctness] `plugins/factory/scripts/factory.py` `take_check()`: `row['untracked']` and `row['seconds']` are read unguarded, but `newest_check()` only checks the `check` key.

`plugins/factory/scripts/factory.py` `take_check()`: `row['untracked']` and `row['seconds']` are read unguarded, but `newest_check()` only checks the `check` key. A hand-edited row would raise a `KeyError` out of `snapshot`. Only the script writes the ledger, so this is unlikely.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] confirm that a test asserts the snapshot JSON has no `gate` key when the change has no check row (R13); I only saw tests for the key's two shapes.

tests/test_factory_gate.py: confirm that a test asserts the snapshot JSON has no `gate` key when the change has no check row (R13); I only saw tests for the key's two shapes.

Evidence: tests/test_factory_gate.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the added sentence runs past the other lines' wrap width in a re-wrapped paragraph.

docs/REFERENCE.md:2551: the added sentence runs past the other lines' wrap width in a re-wrapped paragraph.

Evidence: docs/REFERENCE.md:2551
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] plugins/factory/README.md:371 and agents/builder.md:262: the new text leaves one long line in each re-wrapped paragraph.

plugins/factory/README.md:371 and agents/builder.md:262: the new text leaves one long line in each re-wrapped paragraph.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the record-shape listing for `build/round-<N>.gate.md` doesn't mention the `From: check` attempt line.

plugins/factory/README.md:1145: the record-shape listing for `build/round-<N>.gate.md` doesn't mention the `From: check` attempt line. The line is described in the gate section, so a reader isn't misled.

Evidence: plugins/factory/README.md:1145
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
