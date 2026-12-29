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

## F1. [nit] [correctness] "keep a real `gh` process: only one can be timed out" is a garbled clause.

docs/CONTRIBUTING.md:89: "keep a real `gh` process: only one can be timed out" is a garbled clause. Reword it, for example "keep a real `gh` process, which is the only way to prove a timeout".

Evidence: docs/CONTRIBUTING.md:89
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] Verification says the `real_gh` set "collects to 16 items", but it collects to 18, as the builder noted.

.sdlc/work/669-fake-gh-in-process/spec.md: Verification says the `real_gh` set "collects to 16 items", but it collects to 18, as the builder noted. Fix the figure.

Evidence: .sdlc/work/669-fake-gh-in-process/spec.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `test_a_bad_argument_is_refused_as_a_process_would` calls the original through `stand_in.__wrapped__`, which depends on how the stand-in is wrapped

tests/test_fake_gh.py:119: `test_a_bad_argument_is_refused_as_a_process_would` calls the original through `stand_in.__wrapped__`, which depends on how the stand-in is wrapped

Evidence: tests/test_fake_gh.py:119
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "only one can be timed out" is terse.

docs/CONTRIBUTING.md:91: "only one can be timed out" is terse. It could say that a timeout or a hang needs a real process.

Evidence: docs/CONTRIBUTING.md:91
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] "only one can be timed out" is unclear.

docs/CONTRIBUTING.md:91: "only one can be timed out" is unclear. It means a fake in the test's own process can't be timed out, so those tests need a real process. Rewording would help.

Evidence: docs/CONTRIBUTING.md:91
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
