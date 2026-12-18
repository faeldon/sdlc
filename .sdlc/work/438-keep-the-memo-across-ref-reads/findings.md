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

## F1. [nit] [correctness] plugins/factory/scripts/factory.py:~698: a `grep` with a pattern, a path and no `--` (`git grep pat file`) is kept, because the path is read as a revision.

plugins/factory/scripts/factory.py:~698: a `grep` with a pattern, a path and no `--` (`git grep pat file`) is kept, because the path is read as a revision. That would serve a stale working-tree answer. The scripts never call it that way, and the docstring says so. Rejecting a second plain argument that isn't a ref would close it, but that costs a `rev-parse` call.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] scripts/sdlc.py:~823: the new `_TAG_LISTING` and `_GREP_FLAGS` constants are copies pinned to `factory.py`.

scripts/sdlc.py:~823: the new `_TAG_LISTING` and `_GREP_FLAGS` constants are copies pinned to `factory.py`. The `_git_class` docstring names the pinning test, but the constants' comment doesn't. Adding the name there would make the pin easier to find.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
