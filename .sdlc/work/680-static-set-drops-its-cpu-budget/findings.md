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

## F1. [important] [context] It says `tests/test_static_gate.py` "holds the set's run under 5 s".

docs/CONTRIBUTING.md:213: It says `tests/test_static_gate.py` "holds the set's run under 5 s". The diff removes that assertion and `BUDGET_S`, so the line is now false. Replace the end of the sentence: "A test in the set takes no fixture (`static_gate.offenders()` refuses one), which is what keeps the set small, and `tests/test_static_gate.py` checks that its run passes exactly the tests `STATIC` names."

Evidence: docs/CONTRIBUTING.md:213
Class: docs review, round 1
Disposition: fixed
By: docs

## F2. [nit] [context] check.sh:91 / docs/CONTRIBUTING.md:207: docs: both give a timing ("about 2 s").

check.sh:91 / docs/CONTRIBUTING.md:207: docs: both give a timing ("about 2 s"). This is an expectation, not an asserted budget, and the docstring in `static_gate.py` says about 1.5 s, so the figures differ.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F3. [nit] [context] it says the static tests take "about 2 s", while `check.sh:91` also says "about 2 s" and the `tests/static_gate.py` docstring says "about 1.5 s".

docs/CONTRIBUTING.md:207: it says the static tests take "about 2 s", while `check.sh:91` also says "about 2 s" and the `tests/static_gate.py` docstring says "about 1.5 s". The figures differ and this is only an expectation, not an asserted budget.

Evidence: docs/CONTRIBUTING.md:207
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
