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

## F1. [nit] [correctness] `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`.

plugins/factory/scripts/factory.py:2540: `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`. They differ when a build's next run has rounds and no restart. `FABLE: 3` is then written while the reader looks for `FABLE: 1`, and the builder stays off Fable after a question that said Fable. This looks unreachable today, because reask, upgrade and `stage: build` are all refused. Derive the record's round from `next_first()` when there is no restart, so the two can't diverge.

Evidence: plugins/factory/scripts/factory.py:2540
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F2. [nit] [correctness] `touches_sensitive()` runs `git ls-files` and the diff walk once per builder entry in `run_models()`, so twice at the two depths.

plugins/factory/scripts/factory.py:1415: `touches_sensitive()` runs `git ls-files` and the diff walk once per builder entry in `run_models()`, so twice at the two depths. `start` and `_run_fields()` both call it. Compute it once per call, or memoise it per root and folder.

Evidence: plugins/factory/scripts/factory.py:1415
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `record_session_start()` re-reads and re-vouches the whole file on every new session.

plugins/factory/scripts/factory.py:5440: `record_session_start()` re-reads and re-vouches the whole file on every new session. That is fine at this size, but the file grows with each reask and landing round.

Evidence: plugins/factory/scripts/factory.py:5440
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `test_autopilot_never_runs_fable` only exercises a new `review` session.

tests/test_autopilot.py:1963: `test_autopilot_never_runs_fable` only exercises a new `review` session. The spec's "start or resume" resume path has no assertion.

Evidence: tests/test_autopilot.py:1963
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] `test_a_resumed_session_keeps_its_model_and_effort` bundles four scenarios in one test (resume, edited row, unvouched refusal).

tests/test_factory_agent.py:300: `test_a_resumed_session_keeps_its_model_and_effort` bundles four scenarios in one test (resume, edited row, unvouched refusal). A failure in a later one is harder to read.

Evidence: tests/test_factory_agent.py:300
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] "since 454 it also covers…" cites a change number in a user-facing doc, and the sentence is stuck on mid-clause.

plugins/factory/README.md:66: "since 454 it also covers…" cites a change number in a user-facing doc, and the sentence is stuck on mid-clause. Say "the digest also covers each role's effort and the builder's Fable" with no number.

Evidence: plugins/factory/README.md:66
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] the reflow leaves `` `Issue:` `` alone on a short line.

AGENTS.md:454: the reflow leaves `` `Issue:` `` alone on a short line. This is cosmetic.

Evidence: AGENTS.md:454
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
