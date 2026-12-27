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

## F1. [nit] [correctness] plugins/factory/scripts/train.py:~700: for a change left out over its cases, `said` already ends with `: <way>`.

plugins/factory/scripts/train.py:~700: for a change left out over its cases, `said` already ends with `: <way>`. `state["ejected"]` and the ejection row store that text. `_record_left_out()` then adds the same way again, so the `eject` line reads "left out of the train: …: /sdlc-factory:land N shows the result and asks: /sdlc-factory:land N shows the result and asks". Store the bare `left` reason in `ejected` and add the way only for display.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `unseen_cases()` matches result lines against the change's whole recorded block, not just the items under its `Skills' cases` head; restrict it with `block_items()`

plugins/factory/scripts/landing.py:2935: `unseen_cases()` matches result lines against the change's whole recorded block, not just the items under its `Skills' cases` head; restrict it with `block_items()`

Evidence: plugins/factory/scripts/landing.py:2935
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] the `assert not _shown_record(root).exists() or when != "unrecorded"` line is hard to read.

tests/test_train.py:9558: the `assert not _shown_record(root).exists() or when != "unrecorded"` line is hard to read. It could be split into a plain `if when == "unrecorded": assert not exists`

Evidence: tests/test_train.py:9558
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "at the landing's Step 3" describes `accept_stops` by where a person runs the check.

docs/REFERENCE.md:3019: "at the landing's Step 3" describes `accept_stops` by where a person runs the check. If the landing skill's Step 3 was renumbered or reworded, the pointer may be stale. I didn't read the new `SKILL.md` step numbering to settle it.

Evidence: docs/REFERENCE.md:3019
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
