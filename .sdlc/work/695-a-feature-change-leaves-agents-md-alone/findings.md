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

## F1. [nit] [correctness] `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists.

tests/test_modules.py:3280: `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists. A new write that carries the tag but isn't added to them passes silently, and a new write with no tag at all still fails nothing. Something that scans the sources for the tag and compares that set with the lists would make a new write fail the gate, as the old `AGENTS.md` list did.

Evidence: tests/test_modules.py:3280
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: M
Value: med
By: test

## F2. [nit] [correctness] the test is named for REFERENCE.md but also pins one `AGENTS.md` sentence, a phrase that goes stale when it is reworded.

tests/test_factory_docs.py:366: the test is named for REFERENCE.md but also pins one `AGENTS.md` sentence, a phrase that goes stale when it is reworded.

Evidence: tests/test_factory_docs.py:366
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] `if path.name == "README.md"` inside a loop over both files is clumsy.

tests/test_modules.py:1288: `if path.name == "README.md"` inside a loop over both files is clumsy. Splitting the `AGENTS.md` check from the README check would read better.

Evidence: tests/test_modules.py:1288
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "(AGENTS.md, *The factory*)" is still true, but the pinned-parsing sentence is now one clause in that section.

docs/CONTRIBUTING.md:400: "(AGENTS.md, *The factory*)" is still true, but the pinned-parsing sentence is now one clause in that section. A short pointer to the factory README would hold up better.

Evidence: docs/CONTRIBUTING.md:400
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
