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

## F1. [important] [correctness] Once `runs/unrun` has been vouched, the stop for an edited note can no longer be cleared by following its own instructions.

plugins/factory/scripts/factory.py:2509: Once `runs/unrun` has been vouched, the stop for an edited note can no longer be cleared by following its own instructions. `UNRUN_FORGED` says "remove it, then rerun". After the person removes it, `ever_vouched()` is true, so `unrun_replies()` returns `UNRUN_FORGED` again on every rerun. `_note_unrun()` (line 2529) also leaves every later note unvouched, so another reviewer run doesn't clear it either. A note deleted outside a builder session has no `.before` copy, and the message tells the person to remove a file that is already gone. Fix: give the stop a remedy that works and pin it with a test that follows it. For example, have the message say to restore the version the script wrote and name where to get it, or keep a person-run clearing path the ledger records. Keep the factory's and `factory_records.py`'s wording in step. This replaces D1's default of reusing the wording unchanged.

Evidence: plugins/factory/scripts/factory.py:2509
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] a vouched `runs/unrun` that was deleted returns `{}` with no problem, so the board shows the unrun reply's PASS with no warning while `verdicts` holds the run as forged; add `UNRUN_FORGED` when the ledger holds a script row for the note

scripts/factory_records.py:359: a vouched `runs/unrun` that was deleted returns `{}` with no problem, so the board shows the unrun reply's PASS with no warning while `verdicts` holds the run as forged; add `UNRUN_FORGED` when the ledger holds a script row for the note

Evidence: scripts/factory_records.py:359
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] the board's wiring (`board.py` passing the ledger path to `card_reading()`) has no test; dropping the argument would silently lose the forged problem on the card

tests/test_unrun.py:519: the board's wiring (`board.py` passing the ledger path to `card_reading()`) has no test; dropping the argument would silently lose the forged problem on the card

Evidence: tests/test_unrun.py:519
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] `UNRUN_FORGED` says "remove it, then rerun", but after this change removing a `runs/unrun` the ledger ever vouched for reads as `UNRUN_FORGED` again (`unrun_replies()`, line 2509).

plugins/factory/scripts/factory.py:2475: `UNRUN_FORGED` says "remove it, then rerun", but after this change removing a `runs/unrun` the ledger ever vouched for reads as `UNRUN_FORGED` again (`unrun_replies()`, line 2509). A person whose note was edited follows the message and gets the same stop on every rerun, and a person whose note is already gone is told to remove nothing. When `ever_vouched()` is true, for both the edited and the missing note, say to restore `runs/unrun` to the last version the script wrote and then rerun. Keep "remove it" only for a note the ledger never vouched for, and keep `factory_records.py`'s pinned copy (line 186) in step.

Evidence: plugins/factory/scripts/factory.py:2475
Class: ux review, round 1
Disposition: fixed
By: ux

## F5. [important] [context] it says the factory's `start --for build` "on an approving hold that doesn't start" adds `RELEASED:` to `runs/held.md`.

AGENTS.md:133-134: it says the factory's `start --for build` "on an approving hold that doesn't start" adds `RELEASED:` to `runs/held.md`. After this diff, `cmd_start()` leaves the hold unspent when its only reason is that it still waits on its changes (`only_waiting()`), and such a hold doesn't start either. Edit it to "on an approving hold that doesn't start for a reason other than still waiting on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`, …" and keep the rest of the sentence.

Evidence: AGENTS.md:133-134
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [nit] [context] the inserted sentence leaves this line running well past the paragraph's wrap width, so rewrap it

plugins/factory/README.md:70: the inserted sentence leaves this line running well past the paragraph's wrap width, so rewrap it

Evidence: plugins/factory/README.md:70
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
