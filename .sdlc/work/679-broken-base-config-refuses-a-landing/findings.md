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

## F1. [nit] [correctness] `_base_land()` still returns `local` for an unparsable config, and only the callers' `_base_land_refusal()` calls stop it.

scripts/sdlc.py:830: `_base_land()` still returns `local` for an unparsable config, and only the callers' `_base_land_refusal()` calls stop it. A new caller could forget the call. The docstring says so, so this is a known trade-off.

Evidence: scripts/sdlc.py:830
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_base_land` repeats the wording of `sdlc._land_unread()`.

plugins/factory/scripts/landing.py:1327: `_base_land` repeats the wording of `sdlc._land_unread()`. This is intended, since the factory never imports `sdlc.py`. Check that a test pins the two messages together.

Evidence: plugins/factory/scripts/landing.py:1327
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

scripts/closing.py:2239: `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Evidence: scripts/closing.py:2239
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [correctness] `_break_base` is defined in one test file and imported as `pr._break_base` by three others.

tests/test_pull_request.py:150: `_break_base` is defined in one test file and imported as `pr._break_base` by three others. A shared helper module would be tidier.

Evidence: tests/test_pull_request.py:150
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the new paragraph lists publish as refusing on an unparsable base config.

docs/REFERENCE.md:385: the new paragraph lists publish as refusing on an unparsable base config. `cmd_publish` refuses only when the repo is versioned (`if versioned and ...`). Say "publish, where it tags" or similar.

Evidence: docs/REFERENCE.md:385
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] a reader may take "close, drop" to cover every close.

docs/REFERENCE.md:385: a reader may take "close, drop" to cover every close. A close of a change whose merge already landed doesn't refuse (`not landed` guard in `_through_pr`). That is a corner case, so I'd leave it.

Evidence: docs/REFERENCE.md:385
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
