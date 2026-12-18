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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-18-4
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] if close dies after the `Close` commit but before `_write_deploy_record`, the `tracked` flag is false on the rerun, so no `pending` entry is ever written and the deploy is silently skipped.

scripts/closing.py:1500: if close dies after the `Close` commit but before `_write_deploy_record`, the `tracked` flag is false on the rerun, so no `pending` entry is ever written and the deploy is silently skipped. The window is tiny. Fix: on a landed rerun with no entry and a plan, say the deploy is owed.

Evidence: scripts/closing.py:1500
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_run_deploy` reads `stdout` and `stderr` only after the command exits.

scripts/closing.py:1616: `_run_deploy` reads `stdout` and `stderr` only after the command exits. A deploy that prints a lot can fill the pipe, but `capture_output` with `subprocess.run` drains both pipes, so this is only a memory cost. No change needed.

Evidence: scripts/closing.py:1616
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [contract] `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command.

scripts/closing.py:1330: `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command. Any key a later close runs from the landed config has the same gap.

Evidence: scripts/closing.py:1330
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [correctness] a deploy command that can't start (the spec's `OSError` path) has no test of its own.

tests/test_deploy.py: a deploy command that can't start (the spec's `OSError` path) has no test of its own. The timeout and non-zero exit paths are covered and share the failed branch.

Evidence: tests/test_deploy.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] D2 (a rerun that finds no `pending` entry reports `ran: false` and runs nothing) has no direct assertion.

tests/test_deploy.py: D2 (a rerun that finds no `pending` entry reports `ran: false` and runs nothing) has no direct assertion. `test_a_failed_deploy_never_runs_twice` shows the second rerun runs nothing, but not what that rerun reports.

Evidence: tests/test_deploy.py
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F6. [nit] [correctness] R2's "no stdin" and `host_env()` are not asserted.

tests/test_deploy.py: R2's "no stdin" and `host_env()` are not asserted. A stand-in could read stdin or print its environment.

Evidence: tests/test_deploy.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [pre-existing] [context] *Needs you* is described without the deploy entries.

docs/REFERENCE.md:978: *Needs you* is described without the deploy entries. I'm unsure it counts as stale, since REFERENCE.md:172 already covers them. Check whether the *Needs you* paragraph is meant to list every kind of entry.

Evidence: docs/REFERENCE.md:978
Class: docs review, round 1
Disposition: recorded
By: docs

## F8. [nit] [context] the new `commands.land_deploy` mention breaks the list's line wrap, leaving a short line.

docs/REFERENCE.md:126-130: the new `commands.land_deploy` mention breaks the list's line wrap, leaving a short line.

Evidence: docs/REFERENCE.md:126-130
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
