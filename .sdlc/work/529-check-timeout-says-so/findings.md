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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-22-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `CHECK_LIMIT_RE` matches only the exact spelling `Timeout:` at the start of a line.

scripts/sdlc.py:1933: `CHECK_LIMIT_RE` matches only the exact spelling `Timeout:` at the start of a line. `timeout: 600` is silently ignored, so the check runs under the repo's default. Matching case-insensitively, or warning on a near miss, would show the mistake.

Evidence: scripts/sdlc.py:1933
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] a `Timeout:` line above the first `## ` check is dropped without a word, while an `sh` block in the same place is reported as a problem.

scripts/sdlc.py:1987: a `Timeout:` line above the first `## ` check is dropped without a word, while an `sh` block in the same place is reported as a problem. The spec covers only lines inside a section, and the builder's report already notes this.

Evidence: scripts/sdlc.py:1987
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] a `Timeout:` line above the first `## ` check is silently ignored, though an `sh` block there is reported as a problem; report it the same way, so an author doesn't believe a file-wide limit applies

scripts/sdlc.py:1975: a `Timeout:` line above the first `## ` check is silently ignored, though an `sh` block there is reported as a problem; report it the same way, so an author doesn't believe a file-wide limit applies

Evidence: scripts/sdlc.py:1975
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [important] [correctness] section *The skills name a timeout* greps the several-word phrase `timed out and at what limit` as one line of `plugins/factory/skills/build/SKILL.md` (now line 695), so a rewrap fails the check while the text is still there.

.sdlc/work/529-check-timeout-says-so/checks.md: section *The skills name a timeout* greps the several-word phrase `timed out and at what limit` as one line of `plugins/factory/skills/build/SKILL.md` (now line 695), so a rewrap fails the check while the text is still there. `Timed out: <name>` in `plugins/factory/README.md` has the same weakness. Grep a short token, or join the file's lines and squeeze its spaces first, for example `tr '\n' ' ' < plugins/factory/skills/build/SKILL.md | tr -s ' ' | grep -q 'timed out and at what limit'`.

Evidence: .sdlc/work/529-check-timeout-says-so/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F5. [nit] [correctness] the existing stacked-failure test asserts only `acceptance checks failed` and the record's path, so R11's "a real failure keeps today's sentence word for word" isn't pinned; dropping `: ship it by hand` from the accept-failure reason looks like it would pass.

tests/test_train.py:1469: the existing stacked-failure test asserts only `acceptance checks failed` and the record's path, so R11's "a real failure keeps today's sentence word for word" isn't pinned; dropping `: ship it by hand` from the accept-failure reason looks like it would pass. Assert the whole sentence in a test

Evidence: tests/test_train.py:1469
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F6. [nit] [context] "stops at … checks to run again as stacked (… or they changed since the yes)" leaves out that changed checks stop the train only when the read-only list and the approver haven't both cleared them.

docs/REFERENCE.md:1247: "stops at … checks to run again as stacked (… or they changed since the yes)" leaves out that changed checks stop the train only when the read-only list and the approver haven't both cleared them. Add "and weren't cleared", as `plugins/factory/README.md` does.

Evidence: docs/REFERENCE.md:1247
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] "failed, or ran out of time, which it never runs again" can read as covering failed checks too.

plugins/factory/README.md:1544: "failed, or ran out of time, which it never runs again" can read as covering failed checks too. `land_batch()` in `autopilot.py` skips the rerun only for a recorded timeout, and runs `accept` again on a recorded failure. Splitting it into "failed, or ran out of time (which it never runs again)" would fix that.

Evidence: plugins/factory/README.md:1544
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
