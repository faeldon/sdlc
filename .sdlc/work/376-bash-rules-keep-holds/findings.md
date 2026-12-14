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

## F1. [nit] [correctness] "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any `claude` below `COMMAND_SLOTS_FROM` (the same 2.1.346) already falls back whatever its rules.

docs/REFERENCE.md:314: "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any `claude` below `COMMAND_SLOTS_FROM` (the same 2.1.346) already falls back whatever its rules. The same clause is in `plugins/factory/README.md` (around line 390) and in `command_slots()`'s docstring ("and before it, any Bash rule does"). Cut it to "a `claude` older than 2.1.346" in all three; `RULES_MATCH_FROM` only starts to matter if the two constants diverge.

Evidence: docs/REFERENCE.md:314
Class: code review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F2. [nit] [correctness] `mode = load_config(root)[0]["mode"] if where is not None else None` uses a `None` mode to stand for "no pool".

plugins/factory/scripts/factory.py:7595: `mode = load_config(root)[0]["mode"] if where is not None else None` uses a `None` mode to stand for "no pool". An early `if where is None: return None` followed by a plain `mode = ...` reads directly.

Evidence: plugins/factory/scripts/factory.py:7595
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

tests/test_machine.py:1786: no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

Evidence: tests/test_machine.py:1786
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F4. [nit] [correctness] every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

tests/test_machine.py:2136: every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

Evidence: tests/test_machine.py:2136
Class: test review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test

## F5. [nit] [correctness] under D1 the "project's" (`deny`) and "managed" (`ask`) cases fall back whatever the finding, so their two `unfound` variants prove nothing about R7; only the user's `allow` case does, along with the first half of the main-checkout test

tests/test_machine.py:2035: under D1 the "project's" (`deny`) and "managed" (`ask`) cases fall back whatever the finding, so their two `unfound` variants prove nothing about R7; only the user's `allow` case does, along with the first half of the main-checkout test

Evidence: tests/test_machine.py:2035
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" reads as if the `allow` rule adds a condition.

docs/REFERENCE.md:314: "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" reads as if the `allow` rule adds a condition. Every session on an older `claude` already falls back, rule or not (`COMMAND_SLOTS_FROM`). Cut it to "a `claude` older than 2.1.346".

Evidence: docs/REFERENCE.md:314
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] "which no finding covers, so a Bash `allow` rule would fall back there too" has the same redundancy.

plugins/factory/README.md:390: "which no finding covers, so a Bash `allow` rule would fall back there too" has the same redundancy. End the clause at "older than 2.1.346".

Evidence: plugins/factory/README.md:390
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command.

plugins/factory/README.md:372: "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command. Say that they are taken to match the same way until the capture is rerun with the recipe in the fixture's `how`. The `factory.py` comment only calls the version a lower bound, and `notes.md` already records the drift risk for `allow` rules under `auto`.

Evidence: plugins/factory/README.md:372
Class: docs review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: docs
