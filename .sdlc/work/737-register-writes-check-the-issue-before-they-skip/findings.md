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

## F1. [nit] [correctness] the comment `# Each issue read directly this run, until the run writes to it.` only restates the code and the `once()` docstring.

scripts/register_github.py:733: the comment `# Each issue read directly this run, until the run writes to it.` only restates the code and the `once()` docstring. Remove it.

Evidence: scripts/register_github.py:733
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the comment `# A rename's rerun is this edit's to finish, as a filing a stop cut short is (`skipped`).` restates what `_renaming()`'s docstring already says.

scripts/register_github.py:541: the comment `# A rename's rerun is this edit's to finish, as a filing a stop cut short is (`skipped`).` restates what `_renaming()`'s docstring already says. Consider removing it.

Evidence: scripts/register_github.py:541
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the comment `# A rename's rerun files nothing: …` restates the lines under it.

scripts/register_github.py:1007: the comment `# A rename's rerun files nothing: …` restates the lines under it.

Evidence: scripts/register_github.py:1007
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] docs/REFERENCE.md:~1541: "…cleared by one retire.

docs/REFERENCE.md:~1541: "…cleared by one retire. A reading is cached in `sdlc-register.json` there too: …" runs past the file's wrapped line width, because the edit joined two paragraph lines. Re-wrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
