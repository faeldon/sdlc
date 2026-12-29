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

## F1. [nit] [correctness] the regex matches the script name as a word anywhere in the command text, so a command that merely mentions `sdlc.py` in an `echo` would be refused.

tests/in_process.py:100: the regex matches the script name as a word anywhere in the command text, so a command that merely mentions `sdlc.py` in an `echo` would be refused. It only runs in test code, and the intent's open question accepts this trade-off.

Evidence: tests/in_process.py:100
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] The intent's Outcome says "each of the two tests fails when its `real_processes` mark is removed".

tests/test_land.py:415: The intent's Outcome says "each of the two tests fails when its `real_processes` mark is removed". Only the spike test is pinned. `test_open_seed_writes_the_approved_intent` still passes with its mark removed (1 passed). The new `sh -c` refusal doesn't reach whatever real launch it makes. Either find what that test starts and extend the guard to cover it, or restate the Outcome and Approach so only the spike test is claimed. Add a test for whichever the change settles on.

Evidence: tests/test_land.py:415
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F3. [nit] [context] the guard paragraph could say that an `sh -c` command naming either script is refused too {docs S low}.

docs/CONTRIBUTING.md:134: the guard paragraph could say that an `sh -c` command naming either script is refused too {docs S low}. The code docstring on `_script_argv` already says this, so it is optional.

Evidence: docs/CONTRIBUTING.md:134
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
