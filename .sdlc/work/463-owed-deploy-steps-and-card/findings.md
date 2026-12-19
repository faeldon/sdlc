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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-19-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] scripts/board.html:~1075: `OWED_HINT` is a plain string shared by the card and the drawer, so the two can't drift.

scripts/board.html:~1075: `OWED_HINT` is a plain string shared by the card and the drawer, so the two can't drift. It is fine as it stands.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] scripts/closing.py:~1685: the refused-push outcome is built under `# fmt: skip`, which hides the shape from the formatter.

scripts/closing.py:~1685: the refused-push outcome is built under `# fmt: skip`, which hides the shape from the formatter. A small helper would read better.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `_tail()` and the `SDLC-OWED:` step parse keep control characters, so ANSI escapes in a deploy's output reach `status` and close's report raw; dropping `\x00-\x1f` (but tab) and `\x7f` would keep the terminal clean

scripts/closing.py:1088: `_tail()` and the `SDLC-OWED:` step parse keep control characters, so ANSI escapes in a deploy's output reach `status` and close's report raw; dropping `\x00-\x1f` (but tab) and `\x7f` would keep the terminal clean

Evidence: scripts/closing.py:1088
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] the repaint and focus wiring is asserted only by matching strings in the page script, not by running it

tests/test_board.py:5757: the repaint and focus wiring is asserted only by matching strings in the page script, not by running it

Evidence: tests/test_board.py:5757
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] `plugins/factory/README.md`:~199: the new line break leaves `sdlc.py` and `deployed <NNN>` split across two lines.

`plugins/factory/README.md`:~199: the new line break leaves `sdlc.py` and `deployed <NNN>` split across two lines. Reflowing it would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
