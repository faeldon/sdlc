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

## F1. [nit] [correctness] `remote_reason()` reads reasons only from output the remote itself printed.

plugins/factory/scripts/factory.py:7277: `remote_reason()` reads reasons only from output the remote itself printed. A reply from some other remote script that prints a different sentence gets `no reason printed`, which is honest but loses its text. Two tests (`test_a_remote_fallback_says_why`, `test_a_fallbacks_reason_names_no_path_here`) use invented one-line replies. They are enough for a line the repo's own `remote_gate.py` prints, so this is only worth revisiting if hosts supply their own remotes.

Evidence: plugins/factory/scripts/factory.py:7277
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] tests/test_factory_gate.py:~565: `test_a_remote_fallback_says_why` has no case where the reason is empty, such as "couldn't run: .

tests/test_factory_gate.py:~565: `test_a_remote_fallback_says_why` has no case where the reason is empty, such as "couldn't run: . The gate to run here". The code handles it, since `or "no reason printed"` catches it.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [context] `plugins/factory/README.md`:408: the sentence now has a short line break after "(600).

`plugins/factory/README.md`:408: the sentence now has a short line break after "(600). Each round attempt". The wording is fine, only the wrapping is uneven.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
