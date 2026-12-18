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

## F1. [nit] [correctness] `inColumn` is defined inside `render()` and builds the whole column filter a second time, beside `cols`' own filter.

scripts/board.html:1111: `inColumn` is defined inside `render()` and builds the whole column filter a second time, beside `cols`' own filter. `cols` could take its cards from it.

Evidence: scripts/board.html:1111
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch.

tests/test_board_browser.py:541: the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch. R10's "failed copy says so" has no test that forces a rejected `writeText`.

Evidence: tests/test_board_browser.py:541
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F3. [nit] [context] docs/REFERENCE.md:~1105: the new Seeds-drawer sentence runs into "A seed group `/sdlc-factory:build <register id>` is drafting…" with no paragraph break, so the paragraph is now hard to scan.

docs/REFERENCE.md:~1105: the new Seeds-drawer sentence runs into "A seed group `/sdlc-factory:build <register id>` is drafting…" with no paragraph break, so the paragraph is now hard to scan.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:~1123: a very long line holds the Machine strip description, plus the existing "A card whose change has a step…" sentence.

docs/REFERENCE.md:~1123: a very long line holds the Machine strip description, plus the existing "A card whose change has a step…" sentence. Splitting it would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] The landing's own addition of deploys to `inColumn`, which sets the header state-link counts and the "in flow" count, has no test.

scripts/board.html:1131: The landing's own addition of deploys to `inColumn`, which sets the header state-link counts and the "in flow" count, has no test. Dropping `...(key === "needs-you" ? deploys : [])` would pass every test I found. Add an assertion that the Needs you link's count includes an open deploy, either as a script-text check or in the browser test with a deploy fixture.

Evidence: scripts/board.html:1131
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F6. [nit] [correctness] The browser tests never render a deploy card, so `deployCard` and the `.cards` wrapper are checked only by script-text greps.

tests/test_board_browser.py: The browser tests never render a deploy card, so `deployCard` and the `.cards` wrapper are checked only by script-text greps. A fixture with an owed deploy would show whether the card renders inside the redesigned column.

Evidence: tests/test_board_browser.py
Class: test review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F7. [nit] [context] docs/REFERENCE.md:~1138: the line "A seed group `/sdlc-factory:build <register id>` is drafting before" is now much longer than the file's wrap width after the rewritten sentence above it.

docs/REFERENCE.md:~1138: the line "A seed group `/sdlc-factory:build <register id>` is drafting before" is now much longer than the file's wrap width after the rewritten sentence above it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
