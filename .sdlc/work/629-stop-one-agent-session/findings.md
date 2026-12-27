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

## F1. [nit] [contract] plugins/factory/scripts/factory.py:_stopped_figures: `event.get("type")` is evaluated even when `event` is valid JSON but not a dict (for example a bare number on stdout), so a stray line raises `AttributeError` after the stop.

plugins/factory/scripts/factory.py:_stopped_figures: `event.get("type")` is evaluated even when `event` is valid JSON but not a dict (for example a bare number on stdout), so a stray line raises `AttributeError` after the stop. The stop's cost row and record would then be lost. Test `isinstance(event, dict)` first

Evidence: reviews/round-1/security.md
Class: security review, round 1
Disposition: minor
Reason: names no path, so it can't be filed as a nit
By: security

## F2. [nit] [context] it says "`tell` and `instruct` are refused in an agent's session".

AGENTS.md:340: it says "`tell` and `instruct` are refused in an agent's session". `stop` and `rerun` are refused the same way now, so a pointer to the README's `stop` paragraph would complete the list.

Evidence: AGENTS.md:340
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] `plugins/factory/skills/build/words.md`, the new "Words to stop a change's agent" section: one line runs past the file's wrap width ("role when more than one of the change's sessions runs, as reviewers do.

`plugins/factory/skills/build/words.md`, the new "Words to stop a change's agent" section: one line runs past the file's wrap width ("role when more than one of the change's sessions runs, as reviewers do. No rule of this skill grants it, so the harness").

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
