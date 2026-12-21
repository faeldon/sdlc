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

## F1. [nit] [correctness] `rewrite_spec` re-derives the block's end with its own scan.

plugins/factory/scripts/factory.py:3449: `rewrite_spec` re-derives the block's end with its own scan. It repeats the loop `amend_spec` and `requirement_items` use for "lines after the item". A shared helper would keep the three in step

Evidence: plugins/factory/scripts/factory.py:3449
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] `.sdlc/deprecations.toml`:1: `intent.md` says the retired skill gets an entry there.

`.sdlc/deprecations.toml`:1: `intent.md` says the retired skill gets an entry there. The file has no such entry and the diff doesn't touch it. The file's header says it lists code shims and says a removed path kept for good has no entry, so a retired skill may not belong there. That is for the spec or the builder to settle, not a doc error.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [nit] [context] `docs/REFERENCE.md`:1022: the re-wrapped `runs/owed.md` writers line runs past the paragraph's wrap width.

`docs/REFERENCE.md`:1022: the re-wrapped `runs/owed.md` writers line runs past the paragraph's wrap width.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
