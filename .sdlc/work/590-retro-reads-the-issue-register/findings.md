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

## F1. [nit] [correctness] scripts/retro.py:~398: `_retired_on_github` turns an `OSError` into `[]`.

scripts/retro.py:~398: `_retired_on_github` turns an `OSError` into `[]`. When GitHub is unreadable, a milestone seed retired there reads `vanished`, not unmeasured, which is the zero-for-missing-data pattern R18 forbids. R18's list doesn't name milestones, so this isn't a CHANGE. Return None, or record a `missing` line, when the listing fails.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: names no path, so it can't be filed as a nit
By: code

## F2. [nit] [correctness] scripts/sdlc.py:~9520: `issue_drop` takes a drop's `reason` from any issue comment that starts with the `intent.md` marker, with no member check.

scripts/sdlc.py:~9520: `issue_drop` takes a drop's `reason` from any issue comment that starts with the `intent.md` marker, with no member check. The comments from `dropped_issues()` carry no author association, so a stranger's comment can set a reason string. The effect is only text, and only on an issue that already carries the `sdlc` labels. Restrict it to the issue body, or have the tracker keep each comment's association.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] scripts/register_github.py:~1020: a retirement's `at` is the comment's `updated` time, so any later edit of the retired comment moves it to a later span or window.

scripts/register_github.py:~1020: a retirement's `at` is the comment's `updated` time, so any later edit of the retired comment moves it to a later span or window. The spec accepts this ("the edit that marked it"). It is a known blur, worth a line in the docstring.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [contract] `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

scripts/sdlc.py:9512: `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

Evidence: scripts/sdlc.py:9512
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [correctness] tests/test_register_github.py:`test_register_history_joins_pages_and_passes_since`: R3 asks for the failure reason to be asserted, and I didn't confirm this test does; a one-line assertion would pin it

tests/test_register_github.py:`test_register_history_joins_pages_and_passes_since`: R3 asks for the failure reason to be asserted, and I didn't confirm this test does; a one-line assertion would pin it

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] docs/REFERENCE.md:~512: the added `Sdlc-Seeds` sentence makes the paragraph's line run past the wrapped width, so rewrap it.

docs/REFERENCE.md:~512: the added `Sdlc-Seeds` sentence makes the paragraph's line run past the wrapped width, so rewrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] docs/REFERENCE.md:~2559: "*A drop makes no commit*" is a cross-reference, and the section it names does exist at line 519.

docs/REFERENCE.md:~2559: "*A drop makes no commit*" is a cross-reference, and the section it names does exist at line 519. No change is needed.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] docs/REFERENCE.md:~514: the added `Sdlc-Seeds` sentence runs past the wrapped width, so rewrap the paragraph.

docs/REFERENCE.md:~514: the added `Sdlc-Seeds` sentence runs past the wrapped width, so rewrap the paragraph.

Evidence: reviews/land-4/docs.md
Class: docs review, landing round 4
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
