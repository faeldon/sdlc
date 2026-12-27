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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-27-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] scripts/trackers/github.py:~455: `_requires_pr` reads `reviews is not None` as "reviews required".

scripts/trackers/github.py:~455: `_requires_pr` reads `reviews is not None` as "reviews required". That is right only if `_read` returns None on every non-200 reply. I checked this from the tests passing, not from `_read` itself.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `test_pr_check_for_setup_reads_the_facts_and_recommends` rebuilds the 90-day `since` from the clock, so it could flake at a UTC midnight boundary; a frozen clock would fix that

tests/test_pull_request.py:3180: `test_pr_check_for_setup_reads_the_facts_and_recommends` rebuilds the 90-day `since` from the clock, so it could flake at a UTC midnight boundary; a frozen clock would fix that

Evidence: tests/test_pull_request.py:3180
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [important] [context] This passage says `status` names `.sdlc/setup.json` when the record is older than the plugin "and `drift` finds something setup would draft (the same rule that makes `readiness` say `complete: false`)".

docs/REFERENCE.md:1049-1052: This passage says `status` names `.sdlc/setup.json` when the record is older than the plugin "and `drift` finds something setup would draft (the same rule that makes `readiness` say `complete: false`)". It then says "after a release that changed nothing under your setup there is no nudge". That is now false on a repo tracked on GitHub with `[git] land` unset. `setup_nudge()` and `complete` also fire on `land_unchosen()`. Edit: after "setup would draft", add "or, on a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked (*Landing through a pull request*, To switch)". Then qualify the next sentence: "So after a release that changed nothing under your setup, and with the landing question answered or the repo tracked locally, there is no nudge".

Evidence: docs/REFERENCE.md:1049-1052
Class: docs review, round 1
Disposition: fixed
By: docs

## F4. [nit] [context] docs/REFERENCE.md:104 `{docs S low}`: the `land` comment now ends "; setup asks on GitHub".

docs/REFERENCE.md:104 `{docs S low}`: the `land` comment now ends "; setup asks on GitHub". It could say "unset on GitHub = setup asks once", which makes clear that the question is asked while the key is unset.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F5. [nit] [context] the `land` comment now ends "; setup asks on GitHub".

docs/REFERENCE.md:107: the `land` comment now ends "; setup asks on GitHub". It could say "unset on GitHub = setup asks once", which makes clear that the question is asked while the key is unset.

Evidence: docs/REFERENCE.md:107
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
