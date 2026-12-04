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

## F1. [nit] [correctness] `_rounds_at_depth()` calls `_sensitive(root, base)` twice in `cmd_start()`'s path, once for the question and once for the preview, and again inside `_rounds_at_depth()`.

plugins/factory/scripts/factory.py:1893: `_rounds_at_depth()` calls `_sensitive(root, base)` twice in `cmd_start()`'s path, once for the question and once for the preview, and again inside `_rounds_at_depth()`. Binding it once in `cmd_start()` would tidy this.

Evidence: plugins/factory/scripts/factory.py:1893
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_a_light_run_with_its_docs_round_stays_within_max_runs` is arithmetic over `max_runs()` and the constants.

tests/test_factory_depth.py:933: `test_a_light_run_with_its_docs_round_stays_within_max_runs` is arithmetic over `max_runs()` and the constants. It never drives a run, so it would only fail if the formula or `GATE_FIXES` changed. That is acceptable, since the spec itself defines R12 as a count.

Evidence: tests/test_factory_depth.py:933
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the added passage is dense, and a short list of the three outcomes (docs round, exhaust, turns full) would read faster.

plugins/factory/README.md:342–351: the added passage is dense, and a short list of the three outcomes (docs round, exhaust, turns full) would read faster.

Evidence: plugins/factory/README.md:342–351
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
