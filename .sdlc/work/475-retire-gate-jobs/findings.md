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

## F1. [nit] [context] the hand-gate paragraph now has one very long line after the edit.

docs/REFERENCE.md:1281: the hand-gate paragraph now has one very long line after the edit. Re-wrap it.

Evidence: docs/REFERENCE.md:1281
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F2. [nit] [context] the edits left some lines ragged, one very short and one long.

plugins/factory/README.md:348-355: the edits left some lines ragged, one very short and one long. Re-wrap them.

Evidence: plugins/factory/README.md:348-355
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [correctness] `HAND_TWO` hard-codes a `gate_jobs: 2` machine that no config can produce now, so it only keeps `_hand_slot()`'s multi-turn path covered

tests/test_hand_gate.py:611: `HAND_TWO` hard-codes a `gate_jobs: 2` machine that no config can produce now, so it only keeps `_hand_slot()`'s multi-turn path covered

Evidence: tests/test_hand_gate.py:611
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F4. [nit] [context] the edit left the "A hand gate that finds too few slots free…" sentence on the same long line as the changed text.

docs/REFERENCE.md:1281: the edit left the "A hand gate that finds too few slots free…" sentence on the same long line as the changed text. It is correct as it stands, so this only affects how the line reads.

Evidence: docs/REFERENCE.md:1281
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
