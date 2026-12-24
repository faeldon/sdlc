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

## F1. [pre-existing] [correctness] `_release_question()` says "in place of `<sha>`, which an earlier release left there" only when there is no release record.

scripts/closing.py:4333: `_release_question()` says "in place of `<sha>`, which an earlier release left there" only when there is no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. The builder's `notes.md` records this too. I read it in the code and did not run it.

Evidence: scripts/closing.py:4333
Class: code review, round 1
Disposition: recorded
By: code

## F2. [pre-existing] [correctness] the release question names the leftover commit it replaces only when there is no release record, so a proposal stopped after its record and before its push, then asked again on another plan, replaces that commit without saying so.

scripts/closing.py:4334: the release question names the leftover commit it replaces only when there is no release record, so a proposal stopped after its record and before its push, then asked again on another plan, replaces that commit without saying so. The builder's `notes.md` records it too. I read this in the code and did not run it.

Evidence: scripts/closing.py:4334
Class: test review, round 1
Disposition: recorded
By: test
