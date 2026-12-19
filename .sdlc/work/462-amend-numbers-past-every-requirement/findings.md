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

## F1. [nit] [correctness] the nit shapes are the ones the intent and issue describe, not text copied from a real spec's `Nits taken in:` requirements.

tests/test_factory_loop.py:2649: the nit shapes are the ones the intent and issue describe, not text copied from a real spec's `Nits taken in:` requirements. They are plausible, but a real spec-writer sample would pin the reader better.

Evidence: tests/test_factory_loop.py:2649
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `REQ_ID_RE` also matches a continuation line that starts with a bare `R<n>` followed by a space, such as prose reading "R2 is…".

plugins/factory/scripts/factory.py:432: `REQ_ID_RE` also matches a continuation line that starts with a bare `R<n>` followed by a space, such as prose reading "R2 is…". That is rare, and the failure is only a skipped number, never a duplicate.

Evidence: plugins/factory/scripts/factory.py:432
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] "`<k>` the next number" could say "one past the highest `R<n>` id in `## Requirements`, in any shape".

plugins/factory/README.md:839: "`<k>` the next number" could say "one past the highest `R<n>` id in `## Requirements`, in any shape". The bug came from the vague wording, so the exact rule is worth stating.

Evidence: plugins/factory/README.md:839
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
