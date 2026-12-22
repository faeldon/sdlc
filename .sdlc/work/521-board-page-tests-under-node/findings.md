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

## F1. [pre-existing] [correctness] `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws.

scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`.

Evidence: scripts/board.html:1940
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug.

tests/test_board.py:6781: `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug. Have it check that the error is the `replaceChildren` of null thrown in `paintDeploy`

Evidence: tests/test_board.py:6781
Class: code review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: code

## F3. [nit] [context] the browser paragraph says what skips without Chromium, but no doc says the board page's behaviour tests (`needs_node`) need `node` on `PATH` and skip without it, so `./check.sh` stays green.

docs/CONTRIBUTING.md:152: the browser paragraph says what skips without Chromium, but no doc says the board page's behaviour tests (`needs_node`) need `node` on `PATH` and skip without it, so `./check.sh` stays green. More of the page's coverage now depends on it. One sentence after this line would cover it.

Evidence: docs/CONTRIBUTING.md:152
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
