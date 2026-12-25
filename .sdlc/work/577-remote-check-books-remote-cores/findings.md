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

## F1. [nit] [correctness] the added sentence runs "Bash permission rules…" on the same line, and that line is now over 100 characters.

plugins/factory/README.md:520: the added sentence runs "Bash permission rules…" on the same line, and that line is now over 100 characters. Put it on its own line

Evidence: plugins/factory/README.md:520
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `cmd_command_run()` calls `command_kind()` twice for a `suite`.

plugins/factory/scripts/factory.py:9767: `cmd_command_run()` calls `command_kind()` twice for a `suite`. A comment saying the second call is there so a small command adds no git call would help the next reader

Evidence: plugins/factory/scripts/factory.py:9767
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] plugins/factory/README.md:~520: the new `remote` sentence runs on and leaves the following "Bash permission rules…" sentence on the same long line.

plugins/factory/README.md:~520: the new `remote` sentence runs on and leaves the following "Bash permission rules…" sentence on the same long line. Starting that sentence on its own line would make it easier to read.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
