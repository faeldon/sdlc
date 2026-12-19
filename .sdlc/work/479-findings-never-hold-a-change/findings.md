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

## F1. [nit] [correctness] `_see_findings` rewrites `decisions.md` through `splitlines()` and a joined `"\n"`.

plugins/factory/scripts/landing.py:2390: `_see_findings` rewrites `decisions.md` through `splitlines()` and a joined `"\n"`. A file with CRLF line endings, or one with no final newline, would change on lines other than the ticked ones. The spec says every other line stays byte for byte. In practice the factory writes the file with `\n` and a final newline, so this is cosmetic.

Evidence: plugins/factory/scripts/landing.py:2390
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] a finding whose words contain ` → decided: ` is listed cut short at the landing, because the ledger parse splits on the marker; escape or reject it when the finding is filed

plugins/factory/scripts/landing.py:712: a finding whose words contain ` → decided: ` is listed cut short at the landing, because the ledger parse splits on the marker; escape or reject it when the finding is filed

Evidence: plugins/factory/scripts/landing.py:712
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F3. [nit] [correctness] `test_findings_are_listed_and_named_in_the_question` carries a long fixture-building tail that could be split into a second test for readability

tests/test_land.py: `test_findings_are_listed_and_named_in_the_question` carries a long fixture-building tail that could be split into a second test for readability

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the edit left a very long line, "`status` reads the board's reading of a landing…", on the end of the rewrapped paragraph.

docs/REFERENCE.md:1033-1042: the edit left a very long line, "`status` reads the board's reading of a landing…", on the end of the rewrapped paragraph. It reads awkwardly but isn't wrong.

Evidence: docs/REFERENCE.md:1033-1042
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the finding bullet now covers where a finding shows, who ticks it, and the landing.

docs/REFERENCE.md:2457-2466: the finding bullet now covers where a finding shows, who ticks it, and the landing. It is long, but it holds the rule once and README.md and the skills point to it.

Evidence: docs/REFERENCE.md:2457-2466
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
