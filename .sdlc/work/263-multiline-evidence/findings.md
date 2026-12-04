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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

## F1. [nit] [correctness] the inserted sentence left the line well over the wrapping the file uses, and the next sentence now starts mid-line.

plugins/factory/agents/reviewer-behaviour.md:98: the inserted sentence left the line well over the wrapping the file uses, and the next sentence now starts mid-line. Rewrap that paragraph.

Evidence: plugins/factory/agents/reviewer-behaviour.md:98
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] under `set -o pipefail`, a non-zero call exit is read as the cited stage's exit even if another stage caused it.

plugins/factory/scripts/factory.py:2288: under `set -o pipefail`, a non-zero call exit is read as the cited stage's exit even if another stage caused it. Say so in `_part_exit()`'s docstring.

Evidence: plugins/factory/scripts/factory.py:2288
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the new sentence was spliced in mid-paragraph, leaving one line far over the wrap width.

plugins/factory/agents/reviewer-behaviour.md:98-99: the new sentence was spliced in mid-paragraph, leaving one line far over the wrap width. Re-wrap it.

Evidence: plugins/factory/agents/reviewer-behaviour.md:98-99
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
