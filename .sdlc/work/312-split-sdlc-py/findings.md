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

## F1. [nit] [correctness] `FILES` doesn't list `scripts/updates.py`, `scripts/ci_reading.py` or `scripts/upstream.py`, so the moved functions drop out of the retrospective's function hotspots.

.sdlc/function-heat.py:33: `FILES` doesn't list `scripts/updates.py`, `scripts/ci_reading.py` or `scripts/upstream.py`, so the moved functions drop out of the retrospective's function hotspots. Add the three, and check that `tests/test_function_heat.py`'s output limit still holds with the extra rows.

Evidence: .sdlc/function-heat.py:33
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] the R13 check passes without the change.

.sdlc/work/312-split-sdlc-py/checks.md: the R13 check passes without the change. If `scripts/sdlc.py` has no diff, `git diff --numstat` prints nothing, so awk's only rule never runs and it exits 0. Decide in `END` so that empty input fails, e.g. `awk '{ n = $2 - $1 } END { exit !(n >= 600) }'`.

Evidence: .sdlc/work/312-split-sdlc-py/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F3. [nit] [correctness] the docstring of `test_every_core_module_is_a_windows_script` says the glob test above would miss a module's absence, but that test asserts `found - set(SCRIPTS)` is empty, so correct or drop that clause

tests/test_windows.py:354: the docstring of `test_every_core_module_is_a_windows_script` says the glob test above would miss a module's absence, but that test asserts `found - set(SCRIPTS)` is empty, so correct or drop that clause

Evidence: tests/test_windows.py:354
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] `base_ci()` is named with no file; adding `scripts/ci_reading.py` would help someone writing a tracker find it

docs/CONTRIBUTING.md:257: `base_ci()` is named with no file; adding `scripts/ci_reading.py` would help someone writing a tracker find it

Evidence: docs/CONTRIBUTING.md:257
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
