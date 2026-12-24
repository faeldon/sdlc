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

## F1. [important] [correctness] the builder's rule now passes a command that never ran.

plugins/factory/scripts/evidence.py:929: the builder's rule now passes a command that never ran. When a citation of several commands in a row sits inside a longer call, only the last command's exit is checked (`_part_exit(parts, last, …)`).

Evidence: plugins/factory/scripts/evidence.py:929
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] a citation with two leading `cd`s (`cd a && cd b && X && Y`) is never read as its commands.

plugins/factory/scripts/evidence.py:1010: a citation with two leading `cd`s (`cd a && cd b && X && Y`) is never read as its commands. The form left after dropping one `cd` still matches `LEADING_CD_RE`, so `_chain` is skipped, although R4 and the Design say a non-leading `cd` is a command like any other. It only refuses, never passes wrongly.

Evidence: plugins/factory/scripts/evidence.py:1010
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] The new readings for R4 (chain split), R5 (inside an unsplit call) and R6 (backslashes) are asserted only on invented replies and calls.

tests/test_evidence_record.py:2323: The new readings for R4 (chain split), R5 (inside an unsplit call) and R6 (backslashes) are asserted only on invented replies and calls. A change to what reads agent-written text needs tests built from real ones, several shapes of each, and `replay.py` only prints the never-ran verdicts without failing on them. The older 248 and 327 fixtures cover parts and a leading `cd`, not these three. Add one test of citation and call pairs copied from history, in neutral form. Take them from the committed `runs/never-ran.jsonl` lines that now pass (the builder reports all 30 do), including shapes for chain, inside-a-call and backslashes where history has them, plus 274's `;` chain run as separate calls. Assert that each gives no problem.

Evidence: tests/test_evidence_record.py:2323
Class: test review, round 1
Disposition: wrong
Reason: each of the three already has a suite test over several shapes that was seen red, and the spec answers the real-reply rule with R12's replay of every committed record (the `checks.md` section *The committed records replay*), which fails on a new false refusal
By: test

## F4. [nit] [correctness] `NOT_INSIDE` and `INSIDE` have no `$((…))` case, so nothing pins the arithmetic branch of `_nested()` (`command[i : i + 2] != "(("`)

tests/test_evidence_record.py:2398: `NOT_INSIDE` and `INSIDE` have no `$((…))` case, so nothing pins the arithmetic branch of `_nested()` (`command[i : i + 2] != "(("`)

Evidence: tests/test_evidence_record.py:2398
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F5. [nit] [correctness] the leading-`cd` test tries `&&` and `;`, never the newline form that `LEADING_CD_RE` also drops

tests/test_evidence_record.py:2272: the leading-`cd` test tries `&&` and `;`, never the newline form that `LEADING_CD_RE` also drops

Evidence: tests/test_evidence_record.py:2272
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
