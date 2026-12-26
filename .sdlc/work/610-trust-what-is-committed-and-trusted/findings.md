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

## F1. [nit] [correctness] `plugins/factory/scripts/train.py`, in `pushed_leaks()`: the list of changed paths is now computed twice, once against the working tree and once against `HEAD`.

`plugins/factory/scripts/train.py`, in `pushed_leaks()`: the list of changed paths is now computed twice, once against the working tree and once against `HEAD`. One call that diffs `fork` against the working tree and one that diffs `fork` against `HEAD` is needed, but a short comment saying why would help.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `dirty` case's dirty text is an f-string with no placeholder (`f"# Guide\nSeen.\n{TERM}\n"` is the other branch, so the first is a plain string), which ruff may accept but reads oddly.

tests/test_train.py:5629: the `dirty` case's dirty text is an f-string with no placeholder (`f"# Guide\nSeen.\n{TERM}\n"` is the other branch, so the first is a plain string), which ruff may accept but reads oddly. The `"# Guide\nSeen first.\n"` / f-string pair could be spelled as plain strings.

Evidence: tests/test_train.py:5629
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F3. [nit] [correctness] no test covers a path deleted in the working tree but committed (`HEAD` blob present, file gone).

tests/test_train.py: no test covers a path deleted in the working tree but committed (`HEAD` blob present, file gone). The code handles it, since each text is read independently.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "in the text its commit holds … and in the working tree's" reads a little dense, but it is accurate.

docs/REFERENCE.md:823: "in the text its commit holds … and in the working tree's" reads a little dense, but it is accurate.

Evidence: docs/REFERENCE.md:823
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
