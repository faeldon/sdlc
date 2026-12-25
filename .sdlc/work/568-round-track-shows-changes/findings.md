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

## F1. [nit] [correctness] `tests/test_board.py` (the `_tones` helper): its docstring says "by its text", and nothing else is wrong with it.

`tests/test_board.py` (the `_tones` helper): its docstring says "by its text", and nothing else is wrong with it. A `Todo` cell and a `rework` cell both fall out of the `step ` prefix filter correctly, so this is only a naming point.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] "as the table's cells do" doesn't say which table.

docs/REFERENCE.md:1543: "as the table's cells do" doesn't say which table. It means the drawer's rounds table, which the diff also tones. Say "as the drawer's rounds table does" {docs S low}.

Evidence: docs/REFERENCE.md:1543
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F3. [nit] [context] the new sentence is about build and landing rows.

docs/REFERENCE.md:1543: the new sentence is about build and landing rows. `patchRow()`'s reviews cell takes the tone too. Add "and a patch round's reviews cell" {docs S low}.

Evidence: docs/REFERENCE.md:1543
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F4. [pre-existing] [correctness] `tests/test_feature_map.py::test_agents_md_architecture_stays_a_map` and `test_agents_md_fits_100_columns` fail.

AGENTS.md:325: `tests/test_feature_map.py::test_agents_md_architecture_stays_a_map` and `test_agents_md_fits_100_columns` fail. Architecture is 402 lines against a limit of 400, and lines 325 and 327 are over 100 columns. This change's diff doesn't touch AGENTS.md, so the failures come from main. They appear in `build/land-1.gate.md` as the bisect attempt.

Evidence: AGENTS.md:325
Class: behaviour review, landing round 2
Disposition: recorded
By: behaviour
