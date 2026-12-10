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

## F1. [important] [correctness] Answer 3 does not set age aside, so its conclusion is unsupported.

.sdlc/work/328-escapes-read-against-reviews/notes.md:108: Answer 3 does not set age aside, so its conclusion is unsupported. No 1.12.0 change had 15 days of exposure by 2026-12-07: 48 of the 51 had 3 days or fewer. The "Within 15 days" column therefore compares older changes' 15 days with a few days for 1.12.0. With equal exposure of 3 days (only changes closed at least 3 days earlier, only bugs reported within 3 days of close), I get 1.10.0 2/36 (0.06), 1.11.0 1/26 (0.04), unrecorded 8/83 (0.10) and 1.12.0 7/36 (0.19). That reverses "aged alike … 0.10–0.13 to 0.14" and "not by version". The 3-day figure is biased the other way, because the 2026-12-04 filing sweep falls inside 1.12.0's first days and outside the older changes'. Fix: show both measures with their n, and say this data can't settle whether the rise follows the version unless a better comparison does. Then correct lines 119–132 to match, including "The cause, as far as this reading goes", so it no longer attributes most of the 0.39 to counting and the sweep as if the version had been ruled out. The landing's summary of the change should not repeat the old claim.

Evidence: .sdlc/work/328-escapes-read-against-reviews/notes.md:108
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] The bullet for the most frequent escape sends reviewers to the wrong place.

.sdlc/REVIEW.md:69: The bullet for the most frequent escape sends reviewers to the wrong place. It says "`factory.py` code that judges or parses an agent's reply", but the evidence citations it names first are read in `plugins/factory/scripts/evidence.py` (`cited_commands()`, `evidence_problems()`). `unrecovered()` and `read_proposals()` are in `landing.py`. A reviewer of a diff to either file could skip the class. Fix: say "code in `plugins/factory/scripts/` (`evidence.py`, `factory.py`, `landing.py`) that judges or parses an agent's reply".

Evidence: .sdlc/REVIEW.md:69
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] "Within each version the escapes are one or two changes" is contradicted by the same sentence, which lists three changes for 1.12.0 (244, 249 and 237); 237's escape is also on neither named subject

.sdlc/work/328-escapes-read-against-reviews/notes.md:123: "Within each version the escapes are one or two changes" is contradicted by the same sentence, which lists three changes for 1.12.0 (244, 249 and 237); 237's escape is also on neither named subject

Evidence: .sdlc/work/328-escapes-read-against-reviews/notes.md:123
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" is hard to act on; say what the reviewer should do, for example "raise it as a CHANGE, never as a nit"

.sdlc/REVIEW.md:76: "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" is hard to act on; say what the reviewer should do, for example "raise it as a CHANGE, never as a nit"

Evidence: .sdlc/REVIEW.md:76
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F5. [important] [context] the new bullet says the code that judges or parses an agent's reply is "`factory.py` code", and its first example is the evidence check's citations.

.sdlc/REVIEW.md:69: the new bullet says the code that judges or parses an agent's reply is "`factory.py` code", and its first example is the evidence check's citations. Those are read in `plugins/factory/scripts/evidence.py` (`cited_commands()`, `evidence_problems()`), and `- RECOVER:` items are read in `plugins/factory/scripts/landing.py`. A reviewer of a diff to either file could think the bullet doesn't apply. Edit: replace "`factory.py` code that judges or parses an agent's reply" with "Factory code (`factory.py`, `evidence.py`, `landing.py`) that judges or parses an agent's reply".

Evidence: .sdlc/REVIEW.md:69
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [important] [context] the new bullet names the board as a long-lived process that "keeps one version in memory while the steps it starts load another".

.sdlc/REVIEW.md:90: the new bullet names the board as a long-lived process that "keeps one version in memory while the steps it starts load another". A running board reloads `sdlc.py` and `board.py` from disk when a script beside them changes (the `scripts/board.py` docstring). It keeps the old pair only when the new one won't load, and says so in `reload_error`. Edit: drop "the board, " from the parenthesis, leaving "(autopilot's loop, a landing run from the base branch)".

Evidence: .sdlc/REVIEW.md:90
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" can be read as a rule the run already enforces, but `notes.md` files it as a recommendation still to be built.

.sdlc/REVIEW.md:69: "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" can be read as a rule the run already enforces, but `notes.md` files it as a recommendation still to be built. Wording such as "describes a stop: raise it as a CHANGE, never a nit" would say what a reviewer should do.

Evidence: .sdlc/REVIEW.md:69
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F8. [nit] [correctness] "under 10 escapes a row" is not true of the unrecorded row, which has 13 in the any-exposure column.

.sdlc/work/328-escapes-read-against-reviews/notes.md:140: "under 10 escapes a row" is not true of the unrecorded row, which has 13 in the any-exposure column. The conclusion that the data can't settle the question still holds.

Evidence: .sdlc/work/328-escapes-read-against-reviews/notes.md:140
Class: code review, round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code
