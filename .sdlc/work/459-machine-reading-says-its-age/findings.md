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

## F1. [nit] [correctness] the strip says `stale` but `status`'s `■ Machine` line only gives an age, with no `stale` word.

scripts/board.html:1215: the strip says `stale` but `status`'s `■ Machine` line only gives an age, with no `stale` word. The spec asks only for the age there, so this is minor.

Evidence: scripts/board.html:1215
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] the sentence runs `mem ok · 3m ago` and `status says the same age` close together, which could read as if `status` also goes stale.

docs/REFERENCE.md:1256: the sentence runs `mem ok · 3m ago` and `status says the same age` close together, which could read as if `status` also goes stale. It doesn't: it only prints the age.

Evidence: docs/REFERENCE.md:1256
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F3. [important] [correctness] `dur()` still has no unit above hours, so a long wait still reads `751h 12m`.

scripts/board.html:736: `dur()` still has no unit above hours, so a long wait still reads `751h 12m`. The intent's Outcome says it gives days past 48 hours (`31d 7h`), and the Approach says to test it at 59s, 59m, 47h and 49h. The diff doesn't touch `dur()`, and no test covers it. The new `· <dur(age)> ago` text also depends on it: a reading 3 days old would print `72h 0m ago`.

Evidence: scripts/board.html:736
Class: behaviour review, landing round 1
Disposition: wrong
Reason: The person's R1 direction in `decisions.md` says to leave `dur()` and nit 2026-12-19-14 to 457 and not change `dur()` in this change. The builder followed it, so the unchanged `dur()` is intended. The stale `intent.md` Outcome line is the leftover. The `72h 0m ago` case is only a long-wait display, and 457 owns the fix.
By: behaviour
