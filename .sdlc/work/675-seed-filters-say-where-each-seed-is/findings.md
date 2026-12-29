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

## F1. [nit] [correctness] the edited line runs past the doc's wrap width, so the paragraph is badly wrapped.

docs/REFERENCE.md:1540: the edited line runs past the doc's wrap width, so the paragraph is badly wrapped.

Evidence: docs/REFERENCE.md:1540
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] scripts/sdlc.py (`print_status`, `--all` waiting lines): a waiting seed that a draft holds prints `waits on <ids>` in `status --all`.

scripts/sdlc.py (`print_status`, `--all` waiting lines): a waiting seed that a draft holds prints `waits on <ids>` in `status --all`. This matches R15's wording and its test register. The board says `held by` for the same row, so the two surfaces word it differently.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] docs/REFERENCE.md:~1540: the edited paragraph now has a very long line (`and a \`Priority:\` on a nit, whose \`Cost:\` and \`Value:\` rank it), and an \`Origin: host\` line…`).

docs/REFERENCE.md:~1540: the edited paragraph now has a very long line (`and a \`Priority:\` on a nit, whose \`Cost:\` and \`Value:\` rank it), and an \`Origin: host\` line…`). Re-wrap it like the rest of the file.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:~1570: the new "Status's first line under `■ Next up`…" paragraph sits between the candidate list and "An entry with no `Priority:` line…".

docs/REFERENCE.md:~1570: the new "Status's first line under `■ Next up`…" paragraph sits between the candidate list and "An entry with no `Priority:` line…". It reads as part of the ranking rules, so it would sit better after that paragraph or just before the list.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
