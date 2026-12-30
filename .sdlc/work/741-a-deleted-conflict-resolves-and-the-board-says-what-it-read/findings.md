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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-31-1

## F1. [nit] [correctness] the reflowed paragraph now has lines over the repo's 100-column wrap.

docs/REFERENCE.md:1070: the reflowed paragraph now has lines over the repo's 100-column wrap. Rewrap it.

Evidence: docs/REFERENCE.md:1070
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] "Nothing of this session's reasoning goes in.

skills/ship/docs.md:14: "Nothing of this session's reasoning goes in. It reads, returns text and writes" now runs past 100 columns after the edit. Rewrap it.

Evidence: skills/ship/docs.md:14
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the edited line is well past the wrap width.

skills/ship/SKILL.md:206: the edited line is well past the wrap width. Rewrap it.

Evidence: skills/ship/SKILL.md:206
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] the edited sentence puts "a change can't take its own docs out of review" after "with any entries the checkout's adds", which reads a little oddly.

docs/REFERENCE.md:1070: the edited sentence puts "a change can't take its own docs out of review" after "with any entries the checkout's adds", which reads a little oddly. The new line is also longer than the paragraph's wrap, so the paragraph ends up ragged. Rewrap it.

Evidence: docs/REFERENCE.md:1070
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the `sdlc.py resolve` paragraph doesn't say that `--continue` now accepts a conflicted file deleted when one side had deleted it.

docs/REFERENCE.md:1346-1352: the `sdlc.py resolve` paragraph doesn't say that `--continue` now accepts a conflicted file deleted when one side had deleted it. It also doesn't say that `--continue` refuses a file both sides kept. `skills/ship/conflict.md` says both, so a reader of the reference wouldn't be misled. One clause would still help.

Evidence: docs/REFERENCE.md:1346-1352
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `context` part of `preflight` now carries a `reviewed` field.

docs/REFERENCE.md:2300-2303: the `context` part of `preflight` now carries a `reviewed` field. The list of parts doesn't name it. `skills/ship/docs.md` and the `docs.reviewed` entry do cover it, so this is optional.

Evidence: docs/REFERENCE.md:2300-2303
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] skills/ship/SKILL.md:206 and skills/ship/docs.md:14: the edited lines are longer than the neighbouring wrap, so rewrap them.

skills/ship/SKILL.md:206 and skills/ship/docs.md:14: the edited lines are longer than the neighbouring wrap, so rewrap them.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
