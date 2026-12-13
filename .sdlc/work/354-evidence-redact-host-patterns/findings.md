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

## F1. [important] [correctness] [correctness] Only the citations are redacted with the host's patterns (line 921).

plugins/factory/scripts/evidence.py:910: [correctness] Only the citations are redacted with the host's patterns (line 921). The recorded calls read from the record are not, because `_command_key()` applies only `SECRET_SHAPES`. A record written before `[evidence] redact` was set, or before a pattern was added, holds the raw command. The citation now becomes `<redacted>`, so it matches nothing and a reply that used to pass is reported "the session never ran it".

Evidence: plugins/factory/scripts/evidence.py:910
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `re.compile("a{4294967296}")` raises `OverflowError`, not `re.error`, so such a pattern crashes config load instead of warning; catch `(re.error, OverflowError, RecursionError)`

plugins/factory/scripts/factory.py:961: `re.compile("a{4294967296}")` raises `OverflowError`, not `re.error`, so such a pattern crashes config load instead of warning; catch `(re.error, OverflowError, RecursionError)`

Evidence: plugins/factory/scripts/factory.py:961
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] a zero-width pattern such as `\b` or `(?=x)` doesn't match `""`, so it passes the empty check and puts `<redacted>` into gaps all through a record; the docstring says such patterns are left out

plugins/factory/scripts/factory.py:961: a zero-width pattern such as `\b` or `(?=x)` doesn't match `""`, so it passes the empty check and puts `<redacted>` into gaps all through a record; the docstring says such patterns are left out

Evidence: plugins/factory/scripts/factory.py:961
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [context] the new `[evidence]` sentences were inserted mid-paragraph, so "`serve`, `shoot` and `paths` must all be set for a UI review…" now runs on from "The reply itself is the agent's text…" and reads as part of the redaction text; put a blank line before "`serve`, `shoot`"

plugins/factory/README.md:824: the new `[evidence]` sentences were inserted mid-paragraph, so "`serve`, `shoot` and `paths` must all be set for a UI review…" now runs on from "The reply itself is the agent's text…" and reads as part of the redaction text; put a blank line before "`serve`, `shoot`"

Evidence: plugins/factory/README.md:824
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F5. [nit] [context] "credentials redacted" is now only part of what a record redacts; "credentials and `[evidence] redact` matches redacted (*Configuration*)" would point a reader there

plugins/factory/README.md:433: "credentials redacted" is now only part of what a record redacts; "credentials and `[evidence] redact` matches redacted (*Configuration*)" would point a reader there

Evidence: plugins/factory/README.md:433
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
