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

## F1. [nit] [correctness] `_read_by_name` is a one-use helper beside `_kept`, so fold it into `_kept`

`scripts/closing.py:1750`: `_read_by_name` is a one-use helper beside `_kept`, so fold it into `_kept`

Evidence: scripts/closing.py:1750
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_batch` treats a non-zero git exit as None for every spec, which is indistinguishable from "missing" for a caller.

`scripts/sdlc.py:1326`: `_batch` treats a non-zero git exit as None for every spec, which is indistinguishable from "missing" for a caller. This is the same as `_git()`'s contract, so it is fine, but one line in the docstring saying so would help

Evidence: scripts/sdlc.py:1326
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] no test asserts a spec naming a tree or holding a newline goes through `_git show`, beyond the single `dir` case

tests/test_retro.py:8529: no test asserts a spec naming a tree or holding a newline goes through `_git show`, beyond the single `dir` case

Evidence: tests/test_retro.py:8529
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the "one walk" claim still holds, so no edit is needed.

AGENTS.md:187: the "one walk" claim still holds, so no edit is needed.

Evidence: AGENTS.md:187
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
