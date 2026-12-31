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

## F1. [nit] [correctness] `_sayings()` reads only plain `ast.Assign` constants, so a constant written as `X: str = ...` would escape the scan, with no test noting it.

tests/test_modules.py:3352: `_sayings()` reads only plain `ast.Assign` constants, so a constant written as `X: str = ...` would escape the scan, with no test noting it.

Evidence: tests/test_modules.py:3352
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] AGENTS.md:~131: the phrase "a plain `git grep` misses some" gives no count, and the intent says four of the 19.

AGENTS.md:~131: the phrase "a plain `git grep` misses some" gives no count, and the intent says four of the 19.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [correctness] `_sayings()` reads only plain `ast.Assign` constants, so a constant written as `X: str = ...` would escape the scan.

tests/test_modules.py:3352: `_sayings()` reads only plain `ast.Assign` constants, so a constant written as `X: str = ...` would escape the scan.

Evidence: tests/test_modules.py:3352
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F4. [nit] [context] AGENTS.md, *Writes before a WAIT*: the new wording says the test checks "the scripts' docstrings and comments".

AGENTS.md, *Writes before a WAIT*: the new wording says the test checks "the scripts' docstrings and comments". The reverse scan reads only top-level functions and constants, so a phrase in a method's docstring isn't seen.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
