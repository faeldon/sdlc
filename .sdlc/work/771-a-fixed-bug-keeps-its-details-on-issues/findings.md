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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-31-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] an entry that exists but lacks a field, such as `Paths`, leaves that detail `unknown`.

scripts/retro.py:6449: an entry that exists but lacks a field, such as `Paths`, leaves that detail `unknown`. `fixed_bugs()` still doesn't count the bug in `unknown_details`, so the lower bound goes unsaid for it {robustness S low}.

Evidence: scripts/retro.py:6449
Class: code review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F2. [nit] [correctness] when GitHub can't be read but git history holds the entry, close records the details quietly.

scripts/closing.py:876: when GitHub can't be read but git history holds the entry, close records the details quietly. This is reasonable. Nothing in the report says GitHub failed {style S low}.

Evidence: scripts/closing.py:876
Class: code review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F3. [nit] [contract] catch a holder with no `comments` in the cached reading (`h.get("comments") or []`), so a damaged cache can't raise past `fix_trailers()` and stop a close

scripts/register_github.py:1708: catch a holder with no `comments` in the cached reading (`h.get("comments") or []`), so a damaged cache can't raise past `fix_trailers()` and stop a close

Evidence: scripts/register_github.py:1708
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [contract] the retrospective can list every holder up to three times, once per call to `fixed_bugs()` with a different set of ids; one read per command, keyed by the repo alone, would do

scripts/retro.py:4822: the retrospective can list every holder up to three times, once per call to `fixed_bugs()` with a different set of ids; one read per command, keyed by the repo alone, would do

Evidence: scripts/retro.py:4822
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [correctness] nothing proves the fill on the list `rework_splits()` reads (`fixed_bugs(home, every)` in `report_figures`), because the fixture stops short of the version horizon; removing that call goes unnoticed

tests/test_bugs.py:1: nothing proves the fill on the list `rework_splits()` reads (`fixed_bugs(home, every)` in `report_figures`), because the fixture stops short of the version horizon; removing that call goes unnoticed

Evidence: tests/test_bugs.py:1
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] the "each way of landing" test covers local, pr and direct, but not a train's landing, which the intent names

tests/test_register_github.py:810: the "each way of landing" test covers local, pr and direct, but not a train's landing, which the intent names

Evidence: tests/test_register_github.py:810
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] docs/REFERENCE.md:~3845: the edit to the `Sdlc-Fixes:` paragraph leaves a short orphaned line break before "a bug" and "retired without a fix".

docs/REFERENCE.md:~3845: the edit to the `Sdlc-Fixes:` paragraph leaves a short orphaned line break before "a bug" and "retired without a fix". The paragraph reads fine, but it could be reflowed.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] close's `fixes_unknown` report key is described only in `skills/close/SKILL.md` and `closing.fix_trailers`' docstring.

docs/REFERENCE.md: close's `fixes_unknown` report key is described only in `skills/close/SKILL.md` and `closing.fix_trailers`' docstring. REFERENCE.md has no list of close's report keys (`renumbered` isn't there either), so this is consistent with the existing pattern and needs no change.

Evidence: docs/REFERENCE.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
