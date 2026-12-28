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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-28-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] "a GitHub close can't reach" is garbled.

skills/close/SKILL.md:69: "a GitHub close can't reach" is garbled. "a GitHub that close can't reach" would read correctly.

Evidence: skills/close/SKILL.md:69
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_no_gh` is a copy of the `shutil.which` patch in tests/test_pull_request.py, and the two could share a conftest helper.

tests/test_archive.py:318: `_no_gh` is a copy of the `shutil.which` patch in tests/test_pull_request.py, and the two could share a conftest helper.

Evidence: tests/test_archive.py:318
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] the field comment ("why there is no archive: past `_close_target()`, `none`'s") is cramped.

scripts/closing.py:1280: the field comment ("why there is no archive: past `_close_target()`, `none`'s") is cramped. Saying it is non-`None` only when the target is `none` would make the leftover `c.unavailable` branches easier to follow

Evidence: scripts/closing.py:1280
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the `shutil.which` patch is the same as `_no_gh` in `tests/test_archive.py`, written out a second time

tests/test_pull_request.py:812: the `shutil.which` patch is the same as `_no_gh` in `tests/test_archive.py`, written out a second time

Evidence: tests/test_pull_request.py:812
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the refusal text says "gh is on this process's PATH", and the doc doesn't name that cause.

`docs/REFERENCE.md:2239`: the refusal text says "gh is on this process's PATH", and the doc doesn't name that cause. This is optional.

Evidence: docs/REFERENCE.md:2239
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
