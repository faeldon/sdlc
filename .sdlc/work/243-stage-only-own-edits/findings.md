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

Skill evals: ran, 0 of 3; environment: ship, ship-behaviour, ship-open-finding; run: .sdlc/reports/cases-2026-12-04-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] when the working register is deleted (`work is None`) but `HEAD` still tracks it, the code takes the `else` branch and runs the plan on an empty string.

scripts/closing.py:696: when the working register is deleted (`work is None`) but `HEAD` still tracks it, the code takes the `else` branch and runs the plan on an empty string. It would then write a register that holds only close's entries. The spec doesn't name this case. Leaving the file as it was, with a `register_left` line, would be safer

Evidence: scripts/closing.py:696
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] docs/REFERENCE.md:517 and skills/ship/conflict.md:70: the added lines run past the wrapped width of their neighbours

docs/REFERENCE.md:517 and skills/ship/conflict.md:70: the added lines run past the wrapped width of their neighbours

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] stage the resolver's `outside` files with `git --literal-pathspecs … add -A -- f`, so a tracked filename shaped like a glob or a magic pathspec can't widen what gets staged

scripts/sdlc.py:5246: stage the resolver's `outside` files with `git --literal-pathspecs … add -A -- f`, so a tracked filename shaped like a glob or a magic pathspec can't widen what gets staged

Evidence: scripts/sdlc.py:5246
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [context] the new sentence made a very long line that runs past the wrap used in the rest of the paragraph.

docs/REFERENCE.md:517: the new sentence made a very long line that runs past the wrap used in the rest of the paragraph.

Evidence: docs/REFERENCE.md:517
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the edit made this line much longer than its neighbours.

skills/ship/conflict.md:70: the edit made this line much longer than its neighbours.

Evidence: skills/ship/conflict.md:70
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
