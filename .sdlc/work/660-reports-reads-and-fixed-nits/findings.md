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

## F1. [nit] [correctness] `_outside_file()` compares `real` (resolved) with `here` (possibly not resolved, as on macOS `/tmp`).

plugins/factory/scripts/factory.py:11110: `_outside_file()` compares `real` (resolved) with `here` (possibly not resolved, as on macOS `/tmp`). An in-checkout file can then read as outside and be set aside. This does no harm, since an in-checkout read is free anyway. Resolving `here` once would make the intent clearer.

Evidence: plugins/factory/scripts/factory.py:11110
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `patch_fixed_nits()` reads the worktree's unvouched `findings.md`, so a builder that renumbers a section can make the person's `F<n>` mark another reviewer nit fixed; read it as `carry` last wrote it

plugins/factory/scripts/factory.py:5393: `patch_fixed_nits()` reads the worktree's unvouched `findings.md`, so a builder that renumbers a section can make the person's `F<n>` mark another reviewer nit fixed; read it as `carry` last wrote it

Evidence: plugins/factory/scripts/factory.py:5393
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [context] the shots sentence (each image removed before its command runs) is correct.

plugins/factory/README.md:1360: the shots sentence (each image removed before its command runs) is correct. Its line now wraps short, and it sits in a change about reports, reads and nits. Cost S, value low.

Evidence: plugins/factory/README.md:1360
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
