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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] a file listed at `--ask` that the builder then edits in place is refused as a stray, although the builder wrote the edit.

plugins/factory/scripts/landing.py:1896: a file listed at `--ask` that the builder then edits in place is refused as a stray, although the builder wrote the edit. That is the safe direction and it is undocumented, so one docstring sentence would do.

Evidence: plugins/factory/scripts/landing.py:1896
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] the untracked list is newline-separated, so a path containing a newline escapes the stray check; NUL-separated would be exact

plugins/factory/scripts/landing.py:1939: the untracked list is newline-separated, so a path containing a newline escapes the stray check; NUL-separated would be exact

Evidence: plugins/factory/scripts/landing.py:1939
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] no test for the new `git status couldn't be read` refusal in `cmd_land_fix` at `--ask` and `--commit`

tests/test_land.py:3081: no test for the new `git status couldn't be read` refusal in `cmd_land_fix` at `--ask` and `--commit`

Evidence: tests/test_land.py:3081
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
