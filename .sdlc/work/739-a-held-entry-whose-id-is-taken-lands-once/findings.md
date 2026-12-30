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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-31-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `_direct_steps()` has a comment but no docstring, unlike its neighbour `_finish_steps()`.

`scripts/land_change.py:1503`: `_direct_steps()` has a comment but no docstring, unlike its neighbour `_finish_steps()`. The comment does carry a requirement pointer, so it is acceptable.

Evidence: scripts/land_change.py:1503
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] add a case to `test_another_clone_finishes_a_renamed_entry_once` where the matching comment's `association` is `NONE`, and expect a fresh id rather than the match

tests/test_register_github.py:916: add a case to `test_another_clone_finishes_a_renamed_entry_once` where the matching comment's `association` is `NONE`, and expect a fresh id rather than the match

Evidence: tests/test_register_github.py:916
Class: security review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: security

## F3. [nit] [contract] `_entry_texts()` is a copy of `register_github._chunks()`.

scripts/closing.py:1018: `_entry_texts()` is a copy of `register_github._chunks()`. Two parsers of one format can drift apart, so call one from the other

Evidence: scripts/closing.py:1018
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [context] docs/REFERENCE.md:1387-1393 docs {cost S, value low}: the paragraph now ends mid-block and "Every entry there is a seed…" starts a short orphan line.

docs/REFERENCE.md:1387-1393 docs {cost S, value low}: the paragraph now ends mid-block and "Every entry there is a seed…" starts a short orphan line. It reads fine, but the reflow is uneven.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F5. [nit] [correctness] the merged line is longer than the file's wrapping; reflow it

docs/REFERENCE.md:1573: the merged line is longer than the file's wrapping; reflow it

Evidence: docs/REFERENCE.md:1573
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F6. [nit] [contract] add a case where the comment with matching text has `association` `NONE`, and expect a fresh id rather than the match, so the member-only rule behind the text match is tested where it's relied on

tests/test_register_github.py:916: add a case where the comment with matching text has `association` `NONE`, and expect a fresh id rather than the match, so the member-only rule behind the text match is tested where it's relied on

Evidence: tests/test_register_github.py:916
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F7. [nit] [contract] `_entry_texts()` duplicates `register_github._chunks()`, so two parsers of one format can drift apart; call one from the other

scripts/closing.py:1018: `_entry_texts()` duplicates `register_github._chunks()`, so two parsers of one format can drift apart; call one from the other

Evidence: scripts/closing.py:1018
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F8. [nit] [context] docs/REFERENCE.md:1396-1410 {docs S low}: the reflow leaves "Every entry there is a seed…" as a short line that starts mid-paragraph.

docs/REFERENCE.md:1396-1410 {docs S low}: the reflow leaves "Every entry there is a seed…" as a short line that starts mid-paragraph. Line 1573 also has a long line that wraps unevenly.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
