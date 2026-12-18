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

## F1. [nit] [correctness] `child.stdout.read()` runs on a daemon thread, so an exception inside it is lost and `printed` stays empty.

scripts/closing.py:1017: `child.stdout.read()` runs on a daemon thread, so an exception inside it is lost and `printed` stays empty. The report then reads as "exited N". That still fails safe.

Evidence: scripts/closing.py:1017
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] on the exception path `child.stdout` is never closed, and the daemon reader thread keeps the pipe until the process exits; closing it in the `finally` along with `stderr` would tidy it

scripts/closing.py:1050: on the exception path `child.stdout` is never closed, and the daemon reader thread keeps the pipe until the process exits; closing it in the `finally` along with `stderr` would tidy it

Evidence: scripts/closing.py:1050
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] the R7 test only shows a stub child that sleeps gets killed; it has no case where the stub never printed the line and the parent raises on another path {tests S low low}

tests/test_train.py:784: the R7 test only shows a stub child that sleeps gets killed; it has no case where the stub never printed the line and the parent raises on another path {tests S low low}

Evidence: tests/test_train.py:784
Class: test review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F4. [nit] [context] the *Closing* paragraph now reads a little heavy with two nested parentheticals.

AGENTS.md:146-150: the *Closing* paragraph now reads a little heavy with two nested parentheticals. Splitting the sentence would help a reader.

Evidence: AGENTS.md:146-150
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
