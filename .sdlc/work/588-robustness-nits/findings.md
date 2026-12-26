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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-26-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] D2 says the remote gate ran no steps (the Actions minutes may be spent).

`.sdlc/work/588-robustness-nits/decisions.md`: D2 says the remote gate ran no steps (the Actions minutes may be spent). That matches the memory note on GitHub billing; nothing to change in this diff.

Evidence: .sdlc/work/588-robustness-nits/decisions.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `keep_times()` prunes the times file every worktree shares down to the running tree's suite, so a gate on a branch missing a test file drops a time another branch still splits by; keeping entries only `found` or present in this suite avoids this, but so would accepting the re-measurement

tests/remote_gate.py:620: `keep_times()` prunes the times file every worktree shares down to the running tree's suite, so a gate on a branch missing a test file drops a time another branch still splits by; keeping entries only `found` or present in this suite avoids this, but so would accepting the re-measurement

Evidence: tests/remote_gate.py:620
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] the `moved` case simulates "not close's own push" by popping the `unfinished` key, not by actually moving the base.

tests/test_land_pr.py: the `moved` case simulates "not close's own push" by popping the `unfinished` key, not by actually moving the base. The real-base-move case is covered only on the `closing` side, in `test_pull_request.py`.

Evidence: tests/test_land_pr.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "a file the tree's suite no longer has dropped (588)" reads awkwardly.

docs/CONTRIBUTING.md:188: "a file the tree's suite no longer has dropped (588)" reads awkwardly. "drops a file the tree no longer has" is clearer.

Evidence: docs/CONTRIBUTING.md:188
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
