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

## F1. [pre-existing] [contract] `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`).

tests/test_skills.py:896: `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`). A push written as `sdlc._git(c.main, "push", …)` or `_git(self.root, "push", …)` would get past the "only the named steps push" guard without a word. No current push is written that way, so nothing gets through today. The fix is to widen the first argument to `[\w.]+,` (or match any argument up to a top-level comma) and add a planted case written with an attribute argument. The builder found and noted this in `notes.md`. It is not this change's code.

Evidence: tests/test_skills.py:896
Class: security review, round 1
Disposition: recorded
By: security

## F2. [nit] [correctness] the push guard's regex misses a push written `sdlc._git(c.main, "push", …)`.

tests/test_skills.py: the push guard's regex misses a push written `sdlc._git(c.main, "push", …)`. It was already there, and the builder noted it for `notes.md`.

Evidence: tests/test_skills.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the *Closing* paragraph names `_through_pr()` and `_undroppable()` without saying they now live in `land_change.py`.

`AGENTS.md:154`: the *Closing* paragraph names `_through_pr()` and `_undroppable()` without saying they now live in `land_change.py`. The later paragraphs do say it, so it costs a reader little.

Evidence: AGENTS.md:154
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
