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

## F1. [nit] [correctness] `assert_gone` kills the grandchild on failure with a bare `os.kill(pid, 9)`.

tests/orphans.py:30: `assert_gone` kills the grandchild on failure with a bare `os.kill(pid, 9)`. Use `signal.SIGKILL`, or guard it with `contextlib.suppress(ProcessLookupError)`, in case the process exits between the `alive()` check and the kill.

Evidence: tests/orphans.py:30
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `_run_check` group-kill tests have no explicit `skipif` for Windows, unlike `test_accept_timing_out_ends_its_whole_tree`.

tests/test_factory_gate.py:1140: the `_run_check` group-kill tests have no explicit `skipif` for Windows, unlike `test_accept_timing_out_ends_its_whole_tree`. They are safe only because they aren't marked `portable`.

Evidence: tests/test_factory_gate.py:1140
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] the `gate` row's `GATE_TIMEOUT` could add that a timeout now ends the check's whole process tree, as REFERENCE.md:196 does for a scope.

plugins/factory/README.md:675: the `gate` row's `GATE_TIMEOUT` could add that a timeout now ends the check's whole process tree, as REFERENCE.md:196 does for a scope.

Evidence: plugins/factory/README.md:675
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
