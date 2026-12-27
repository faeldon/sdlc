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

## F1. [important] [correctness] `_core` decides `measured` by `f.get("few")`, but `sdlc.py tune`'s rows never carry `few`.

plugins/factory/scripts/tuning.py:166: `_core` decides `measured` by `f.get("few")`, but `sdlc.py tune`'s rows never carry `few`. `retro._tune_row` returns only `figure`, `value`, `n`, `of`, or `unmeasured`, and no other code in `scripts/retro.py` sets it. A row over 1 or 2 changes therefore counts as measured, so the skill's end line names a key whose only figure is below `TUNE_FEW`. That breaks the intent's "not `unmeasured`, not `few`". Fix: count a row as measured only when `value is not None`, `"unmeasured" not in f` and `f.get("n", 0) >= TUNE_FEW`. The `few` flag stays as an extra check, since it does no harm.

Evidence: plugins/factory/scripts/tuning.py:166
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] the `FEW` fixture is built with `"few": True`, a flag the real `sdlc.py tune` never emits, so the test passes without covering the real shape.

tests/test_factory_tune.py:516: the `FEW` fixture is built with `"few": True`, a flag the real `sdlc.py tune` never emits, so the test passes without covering the real shape. Rebuild it as a real row, `{"figure": ..., "value": 1, "n": 3, "of": "changes"}` with no `few`. The test then fails until `_core` is fixed as above. Add one case for a row with `n` exactly at the `TUNE_FEW` threshold.

Evidence: tests/test_factory_tune.py:516
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the first-line fallback in `_core` builds a `why` that reads `printed no JSON: <first line>` only when the exit is 0, and uses the bare first line otherwise.

plugins/factory/scripts/tuning.py:146: the first-line fallback in `_core` builds a `why` that reads `printed no JSON: <first line>` only when the exit is 0, and uses the bare first line otherwise. A short comment or a single format would make the two cases read the same.

Evidence: plugins/factory/scripts/tuning.py:146
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] the tune entry is long, and the new clause could be a separate sentence.

docs/FEATURES.md:126: the tune entry is long, and the new clause could be a separate sentence.

Evidence: docs/FEATURES.md:126
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
