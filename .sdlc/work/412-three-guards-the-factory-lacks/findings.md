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

## F1. [nit] [correctness] the `cmd_open_seed()` docstring's remaining mention of `_seed_nits()` may be stale.

`plugins/factory/scripts/factory.py:11493`: the `cmd_open_seed()` docstring's remaining mention of `_seed_nits()` may be stale. `start` now reads the nits through `beyond_refusals()`, and `_seed_nits()` is still used at line 10926.

Evidence: plugins/factory/scripts/factory.py:11493
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the docstring rewrap leaves "setup" alone on its own line.

`plugins/factory/scripts/factory.py:11531`: the docstring rewrap leaves "setup" alone on its own line.

Evidence: plugins/factory/scripts/factory.py:11531
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] The `open-seed` description lists what the yes checks.

plugins/factory/README.md:38: The `open-seed` description lists what the yes checks. It doesn't say that a nit taken in beyond the group is re-checked at the yes (412). The `shown` line at :894 says the same. A clause such as "refusing a nit its drafts take in that another change has since claimed" would cover it.

Evidence: plugins/factory/README.md:38
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] AGENTS.md (the `verdicts` paragraph in the factory section): It lists the state `verdicts` reads and says it decides "from the rounds alone".

AGENTS.md (the `verdicts` paragraph in the factory section): It lists the state `verdicts` reads and says it decides "from the rounds alone". `run_state.py` now also reads git for the register (`register_problems()`). The module docstring was updated, so this is a pointer-level gap. Add it only if you want the map exact.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
