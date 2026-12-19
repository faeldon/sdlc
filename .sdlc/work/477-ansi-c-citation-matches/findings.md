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

## F1. [nit] [correctness] the intent names `tests/test_evidence.py` but the new tests went into `test_evidence_record.py`, where the sibling evidence-key tests are.

tests/test_evidence_record.py:2300: the intent names `tests/test_evidence.py` but the new tests went into `test_evidence_record.py`, where the sibling evidence-key tests are. This is only a mismatch with the intent's wording.

Evidence: tests/test_evidence_record.py:2300
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the new tests build their replies by hand.

tests/test_evidence_record.py:2300: the new tests build their replies by hand. This change reads command text, not agent reply prose, so I don't count it a finding. Even so, a case copied from #474's real recorded call would pin the field shape.

Evidence: tests/test_evidence_record.py:2300
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the docstring's "(477)" tag matches the file's existing convention of tagging by change number.

`plugins/factory/scripts/evidence.py`: the docstring's "(477)" tag matches the file's existing convention of tagging by change number. I read it only as a check on consistency, and it needs no action.

Evidence: plugins/factory/scripts/evidence.py
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
