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

## F1. [important] [correctness] the drawer now opens on Not taken.

scripts/board.html:1347: the drawer now opens on Not taken. When every open seed is held, it shows "no open seeds", though open seeds exist and the other pills have counts. Say "nothing free to start" there, and point to All to see what holds them. Keep "no open seeds" for the case where the register is empty.

Evidence: scripts/board.html:1347
Class: ux review, round 1
Disposition: fixed
By: ux

## F2. [nit] [context] the Seeds-button paragraph is now one long run-on sentence, and a hard-wrapped line breaks after "under `All`, a".

docs/REFERENCE.md:1905-1917: the Seeds-button paragraph is now one long run-on sentence, and a hard-wrapped line breaks after "under `All`, a". Splitting it into two sentences would help.

Evidence: docs/REFERENCE.md:1905-1917
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F3. [nit] [context] The Seeds-button paragraph is still one run-on block.

docs/REFERENCE.md:1905-1917: The Seeds-button paragraph is still one run-on block. It now spans the filters, per-seed rows and `Waiting`. Its Seeds-button sentence is also long, and a hard-wrapped line breaks after "under `All`, a". Splitting it into two or three sentences would help.

Evidence: docs/REFERENCE.md:1905-1917
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] The line is hard-wrapped unevenly: the "Not taken … the count the same" parenthetical runs past the usual width and is awkward to read.

docs/REFERENCE.md:1907-1909: The line is hard-wrapped unevenly: the "Not taken … the count the same" parenthetical runs past the usual width and is awkward to read.

Evidence: docs/REFERENCE.md:1907-1909
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
