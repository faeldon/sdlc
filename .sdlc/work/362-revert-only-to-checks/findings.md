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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-14-1

## F1. [pre-existing] [correctness] the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required.

plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause.

Evidence: plugins/factory/agents/reviewer-code.md:67
Class: code review, round 1
Disposition: recorded
By: code

## F2. [pre-existing] [correctness] "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves.

plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered.

Evidence: plugins/factory/agents/approver.md:55
Class: code review, round 1
Disposition: recorded
By: code

## F3. [nit] [correctness] the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements.

plugins/factory/agents/spec-writer.md:41: the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements. Say "the test or check that would fail without it".

Evidence: plugins/factory/agents/spec-writer.md:41
Class: code review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F4. [nit] [correctness] the inserted text leaves lines well past the file's wrap width (also `spec-writer.md:47` and `skills/spec/SKILL.md:101`).

plugins/factory/agents/builder.md:99: the inserted text leaves lines well past the file's wrap width (also `spec-writer.md:47` and `skills/spec/SKILL.md:101`). Reflow them, keeping each phrase `checks.md` greps intact once lines are joined.

Evidence: plugins/factory/agents/builder.md:99
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
