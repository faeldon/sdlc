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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-31-6

## F1. [nit] [correctness] `cmd_readiness` reads the guide files twice, once through `guide_passage(root)` and again inside `passage_unasked(root)`.

scripts/sdlc.py:16639: `cmd_readiness` reads the guide files twice, once through `guide_passage(root)` and again inside `passage_unasked(root)`. Compute `unasked` from the dict already in hand.

Evidence: scripts/sdlc.py:16639
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] uninstall's `mentions` reads only `docs.policy` and `docs.context`, so a passage in an imported guide such as `docs/GUIDE.md` is never listed.

scripts/sdlc.py:17975: uninstall's `mentions` reads only `docs.policy` and `docs.context`, so a passage in an imported guide such as `docs/GUIDE.md` is never listed. The builder already flagged this in `notes.md`. Reading `guide_passage()`'s `present` and `target` would close it.

Evidence: scripts/sdlc.py:17975
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F3. [nit] [correctness] `IMPORT_RE` is `@(\S+)`, so an import line with a trailing comment is not treated as an import-only file.

scripts/sdlc.py:16403: `IMPORT_RE` is `@(\S+)`, so an import line with a trailing comment is not treated as an import-only file. That is acceptable, since it errs towards "holds content".

Evidence: scripts/sdlc.py:16403
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] the uninstall sentence ("the passage's lines among them") now wraps awkwardly, and a very long line follows the reflow.

docs/REFERENCE.md:1358: the uninstall sentence ("the passage's lines among them") now wraps awkwardly, and a very long line follows the reflow. Rewrap it.

Evidence: docs/REFERENCE.md:1358
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the "guide has it" sentence runs long and is hard to follow.

docs/REFERENCE.md:1121: the "guide has it" sentence runs long and is hard to follow. Splitting it into two sentences would help.

Evidence: docs/REFERENCE.md:1121
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
