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

## F1. [nit] [correctness] some test docstrings still call a moved name "core's copy", as the builder's own notes say.

tests/test_modules.py: some test docstrings still call a moved name "core's copy", as the builder's own notes say. Reword them.

Evidence: tests/test_modules.py
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `held_approves()` and `ledger_line()` now live in `scripts/run_records.py`, and both scripts read through them to decide whether a build question or landing can approve itself.

.sdlc/config.toml:37: `held_approves()` and `ledger_line()` now live in `scripts/run_records.py`, and both scripts read through them to decide whether a build question or landing can approve itself. Consider adding the module to `[review] sensitive`, so a change to one rule there gets the deep review on both sides at once

Evidence: .sdlc/config.toml:37
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] `_bare()` re-parses `ast.unparse(n)` of a multi-target assignment, which then compares only its first statement `{tests S low}`

tests/test_modules.py:1702: `_bare()` re-parses `ast.unparse(n)` of a multi-target assignment, which then compares only its first statement `{tests S low}`

Evidence: tests/test_modules.py:1702
Class: test review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F4. [nit] [context] the rewrapped sentence runs "…and never written; an old `lands:` line…" far past the wrap width used around it.

docs/REFERENCE.md:2504: the rewrapped sentence runs "…and never written; an old `lands:` line…" far past the wrap width used around it. Rewrap it.

Evidence: docs/REFERENCE.md:2504
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] "through pinned copies; the change brought up…" is one overlong line.

plugins/factory/README.md:1495: "through pinned copies; the change brought up…" is one overlong line. It is still true, since it describes the gate lock, not run records. Rewrap it if you touch the paragraph.

Evidence: plugins/factory/README.md:1495
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
