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

## F1. [nit] [correctness] `_base_name_refusal` reports "isn't a branch name git accepts" when git itself is missing, because `_git` returns None.

`scripts/sdlc.py:870`: `_base_name_refusal` reports "isn't a branch name git accepts" when git itself is missing, because `_git` returns None. That is harmless, since nothing works without git, but the message would mislead.

Evidence: scripts/sdlc.py:870
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the resume test passes on today's code in the sense that no file is written (the builder says so).

`tests/test_factory_spike.py:792`: the resume test passes on today's code in the sense that no file is written (the builder says so). It still fails on the exit code, so it pins the behaviour. No change needed.

Evidence: tests/test_factory_spike.py:792
Class: code review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F3. [nit] [correctness] no test pins that a valid `git.base` still resolves to `("trunk", "config")` after the new check, except the once-only test's incidental assertion

tests/test_config_resolution.py:600: no test pins that a valid `git.base` still resolves to `("trunk", "config")` after the new check, except the once-only test's incidental assertion

Evidence: tests/test_config_resolution.py:600
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] The new text covers `git.base`.

docs/REFERENCE.md:329: The new text covers `git.base`. It says nothing about a spike's `state.json` `base` now being read only if it is a full object id. That is internal behaviour with no host-facing contract, so no line is needed.

Evidence: docs/REFERENCE.md:329
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
