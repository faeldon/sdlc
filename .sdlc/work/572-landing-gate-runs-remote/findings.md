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

## F1. [nit] [correctness] `REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)` folds two conditions into one dictionary key.

`plugins/factory/scripts/factory.py:7107`: `REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)` folds two conditions into one dictionary key. A short comment naming the `"land"` pseudo-scope is already above it, and a named local would read more easily.

Evidence: plugins/factory/scripts/factory.py:7107
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `scripts/run_records.py` (the `pipeline_counts` docstring): the rewrap left a short orphan line (`` `LAND_STEP` exists, ``).

`scripts/run_records.py` (the `pipeline_counts` docstring): the rewrap left a short orphan line (`` `LAND_STEP` exists, ``).

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] read `SDLC_FAILED_IDS` only where no `SDLC_RED_GATE` is set (the runner), so a variable left in a local environment can't override the red record

tests/conftest.py:119: read `SDLC_FAILED_IDS` only where no `SDLC_RED_GATE` is set (the runner), so a variable left in a local environment can't override the red record

Evidence: tests/conftest.py:119
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the three `bisect_remote` tests the spec lists under `tests/test_train.py` sit in `test_factory_gate.py`, so the next reader of the spec won't find them where it says

tests/test_factory_gate.py: the three `bisect_remote` tests the spec lists under `tests/test_train.py` sit in `test_factory_gate.py`, so the next reader of the spec won't find them where it says

Evidence: tests/test_factory_gate.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] this is the older `round_remote` paragraph.

docs/REFERENCE.md:753-760: this is the older `round_remote` paragraph. It could point to the new `land_remote` and `bisect_remote` paragraph at line 783, so a reader of one finds the other.

Evidence: docs/REFERENCE.md:753-760
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] plugins/factory/scripts/factory.py:~7167: `REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)` folds two conditions into one dict key.

plugins/factory/scripts/factory.py:~7167: `REMOTE_PAIRS.get("land" if land and not build and scope == "full" else scope)` folds two conditions into one dict key. A named local would read more easily.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F7. [nit] [correctness] scripts/run_records.py (the `pipeline_counts` docstring): the rewrap left a short orphan line, `` `LAND_STEP` exists, ``.

scripts/run_records.py (the `pipeline_counts` docstring): the rewrap left a short orphan line, `` `LAND_STEP` exists, ``.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F8. [nit] [correctness] the three `bisect_remote` tests that spec R3 and R5 list under `tests/test_train.py` sit here, so a reader of the spec won't find them where it says

tests/test_factory_gate.py: the three `bisect_remote` tests that spec R3 and R5 list under `tests/test_train.py` sit here, so a reader of the spec won't find them where it says

Evidence: tests/test_factory_gate.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F9. [nit] [context] `plugins/factory/README.md`:803: "the check every landing runs first" is still true, since `land_remote` runs first and falls back to `check`.

`plugins/factory/README.md`:803: "the check every landing runs first" is still true, since `land_remote` runs first and falls back to `check`. It could name `land_remote` for completeness.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
