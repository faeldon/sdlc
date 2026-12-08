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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-08-3
Fresh review: skipped, the factory's rounds stand in

## F1. [pre-existing] [correctness] `_run_check()`'s docstring still calls it "the one place this script runs a host's command".

plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build.

Evidence: plugins/factory/scripts/factory.py:5528
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] the reflow leaves a very short line ("below 1.

docs/REFERENCE.md:233: the reflow leaves a very short line ("below 1. With") in the middle of the paragraph

Evidence: docs/REFERENCE.md:233
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [contract] `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README and REFERENCE.md.

plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README and REFERENCE.md. `_run_setup()` and `shots()` also run host commands.

Evidence: plugins/factory/scripts/factory.py:5528
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [contract] reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

plugins/factory/scripts/factory.py:5528: reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

Evidence: plugins/factory/scripts/factory.py:5528
Class: security review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: security

## F5. [nit] [correctness] the `retro.indicators` check greps a several-word phrase on one line of a rewrappable comment, so a rewrap would fail it with the text still there; grep a short token such as `FILES`

.sdlc/work/314-docs-tell-the-truth/checks.md:38: the `retro.indicators` check greps a several-word phrase on one line of a rewrappable comment, so a rewrap would fail it with the text still there; grep a short token such as `FILES`

Evidence: .sdlc/work/314-docs-tell-the-truth/checks.md:38
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] `!

.sdlc/work/314-docs-tell-the-truth/checks.md:14: `! grep -q "the only$"` depends on where lines wrap anywhere in `landing.py`; the joined-text grep after it already proves the fix

Evidence: .sdlc/work/314-docs-tell-the-truth/checks.md:14
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [pre-existing] [correctness] `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script

plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script

Evidence: plugins/factory/scripts/factory.py:5528
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F8. [pre-existing] [correctness] says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept`

guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept`

Evidence: guide/process.md:292
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F9. [pre-existing] [context] `_run_check()`'s docstring still calls it "the one place this script runs a host's command".

plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script run host commands too. This is the same false sentence the change fixes in `landing.py`'s docstring.

Evidence: plugins/factory/scripts/factory.py:5528
Class: docs review, round 1
Disposition: recorded
By: docs

## F10. [pre-existing] [context] the `checks.md` entry says each block is one "ship reruns before it commits".

docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note.

Evidence: docs/FEATURES.md:166
Class: docs review, round 1
Disposition: recorded
By: docs
