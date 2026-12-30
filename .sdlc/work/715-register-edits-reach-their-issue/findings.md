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

## F1. [nit] [correctness] `scripts/register_github.py:~470`: `SETS` and `_supersede()` parse keys by splitting on `:`.

`scripts/register_github.py:~470`: `SETS` and `_supersede()` parse keys by splitting on `:`. A target containing a colon would break this silently, because only keys with exactly two colons count.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [important] [context] The new sentence reads "an idea or a bug left under another title or kind has its issue's title and summary rewritten too, but on an issue someone filed or a change has taken, whose words are theirs." The "but on" clause can be read as saying the rewrite happens on those issues.

docs/REFERENCE.md:1509-1511: The new sentence reads "an idea or a bug left under another title or kind has its issue's title and summary rewritten too, but on an issue someone filed or a change has taken, whose words are theirs." The "but on" clause can be read as saying the rewrite happens on those issues. The code (`_Run.retitle()`) does the opposite. It leaves a filer's issue, a change's issue and an issue whose body lacks this seed's marker alone. Reword it as "…rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs."

Evidence: docs/REFERENCE.md:1509-1511
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [nit] [context] `edit_holder(number, add, remove, body, title)` hides that all five are optional.

docs/CONTRIBUTING.md:634: `edit_holder(number, add, remove, body, title)` hides that all five are optional. The next line does say body and title are optional.

Evidence: docs/CONTRIBUTING.md:634
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [correctness] `SETS` and `_supersede()` parse keys by splitting on `:`.

scripts/register_github.py:489-494: `SETS` and `_supersede()` parse keys by splitting on `:`. A target containing a colon would break this silently, because only keys with exactly two colons count.

Evidence: scripts/register_github.py:489-494
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
