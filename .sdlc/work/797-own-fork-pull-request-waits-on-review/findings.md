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

## F1. [nit] [correctness] the reflowed paragraph leaves one line far past the wrap width the file uses ("reads as anyone's).

docs/CONTRIBUTING.md:689: the reflowed paragraph leaves one line far past the wrap width the file uses ("reads as anyone's). A tracker that leaves forks out, …"). REFERENCE.md:1951 has the same problem.

Evidence: docs/CONTRIBUTING.md:689
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the check for a github.com-type host (`github.com`, `localhost`, `*.ghe.com`) is written inline.

scripts/trackers/github.py:528: the check for a github.com-type host (`github.com`, `localhost`, `*.ghe.com`) is written inline. A named constant beside `HOST_TOKENS` would keep that rule next to the tokens it picks.

Evidence: scripts/trackers/github.py:528
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] the reflowed line `reads as anyone's).

docs/CONTRIBUTING.md:689: the reflowed line `reads as anyone's). A tracker that leaves forks out, or gives none of these keys, still works: …` runs well past the file's wrap width; rewrap the paragraph

Evidence: docs/CONTRIBUTING.md:689
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [contract] the line ending `…Anyone else's in the repo, the person's own included, is information alone:` runs past the wrap width; rewrap the paragraph

docs/REFERENCE.md:1951: the line ending `…Anyone else's in the repo, the person's own included, is information alone:` runs past the wrap width; rewrap the paragraph

Evidence: docs/REFERENCE.md:1951
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [context] the reflowed paragraph leaves one line far past the others, where the rewrap stopped.

docs/CONTRIBUTING.md:688-689: the reflowed paragraph leaves one line far past the others, where the rewrap stopped.

Evidence: docs/CONTRIBUTING.md:688-689
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the same, one long line in the paragraph.

docs/REFERENCE.md:1948-1951: the same, one long line in the paragraph.

Evidence: docs/REFERENCE.md:1948-1951
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
