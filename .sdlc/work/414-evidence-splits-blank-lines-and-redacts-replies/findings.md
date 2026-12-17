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

## F1. [nit] [correctness] `_blank_lines_dropped()` rewrites the whole `command` string on every newline, which is quadratic for a very long call.

plugins/factory/scripts/evidence.py:655: `_blank_lines_dropped()` rewrites the whole `command` string on every newline, which is quadratic for a very long call. Calls are short, so this is cosmetic.

Evidence: plugins/factory/scripts/evidence.py:655
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [context] The line says "The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand." The diff files a reply through `_host_redacted()`, so each `[evidence] redact` match is written as `<redacted>` in the reply too.

plugins/factory/README.md:1029: The line says "The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand." The diff files a reply through `_host_redacted()`, so each `[evidence] redact` match is written as `<redacted>` in the reply too. The `forbidden_lines()` check also names a match in a reply that has an evidence record, and `cmd_defuse` rewrites it. Replace the sentence with something like: "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."

Evidence: plugins/factory/README.md:1029
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [important] [context] The comment says "each match written as <redacted> in a record's commands, output and whys".

plugins/factory/README.md:959: The comment says "each match written as <redacted> in a record's commands, output and whys". It should now also say "and in the filed reply", so a host knows its replies are redacted too.

Evidence: plugins/factory/README.md:959
Class: docs review, round 1
Disposition: fixed
By: docs

## F4. [nit] [context] plugins/factory/README.md:~1023: docs: the blank-line split of a call has no mention in the README.

plugins/factory/README.md:~1023: docs: the blank-line split of a call has no mention in the README. `evidence.py`'s docstring covers it, and I found no README line on comment-only lines either, so I'd leave it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F5. [nit] [context] plugins/factory/README.md:~1023: the README doesn't mention the blank-line split of a call, or that comment-only lines are handled.

plugins/factory/README.md:~1023: the README doesn't mention the blank-line split of a call, or that comment-only lines are handled. `evidence.py`'s docstring covers both.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
