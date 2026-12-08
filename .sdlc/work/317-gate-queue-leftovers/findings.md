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

## F1. [nit] [correctness] the head keeps the slot locked while it reads memory (a `sysctl` subprocess on macOS), so a gate behind that probes at that instant counts 0 free, prints the busy-slot line and, if its wait expires on that poll, raises `SlotWaitExpired` instead of the memory one.

plugins/factory/scripts/factory.py:5367: the head keeps the slot locked while it reads memory (a `sysctl` subprocess on macOS), so a gate behind that probes at that instant counts 0 free, prints the busy-slot line and, if its wait expires on that poll, raises `SlotWaitExpired` instead of the memory one. The window is a few milliseconds and the next poll corrects it. `_hand_slot()` has the same window. I got this from reading the code and did not reproduce it.

Evidence: plugins/factory/scripts/factory.py:5367
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the added sentence leaves this line well past the paragraph's wrap width; rewrap it.

docs/REFERENCE.md:251: the added sentence leaves this line well past the paragraph's wrap width; rewrap it.

Evidence: docs/REFERENCE.md:251
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] both grace tests (also `tests/test_hand_gate.py`) drop the ticket ahead from a thread that polls every 50 ms.

tests/test_gate_queue.py:460: both grace tests (also `tests/test_hand_gate.py`) drop the ticket ahead from a thread that polls every 50 ms. If that drop lands before the gate first reads the queue, the test passes even with no grace. Dropping the ticket from a wrapper around the first queue read would make it deterministic.

Evidence: tests/test_gate_queue.py:460
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] "reads it too, and waits on memory rather than on a slot" leaves out the condition that the README states, "while the machine reports pressure".

docs/REFERENCE.md:251: "reads it too, and waits on memory rather than on a slot" leaves out the condition that the README states, "while the machine reports pressure". The preceding sentence implies it, but this one alone reads as if every gate behind the head waits on memory. Line 252 also wasn't re-wrapped after the insertion.

Evidence: docs/REFERENCE.md:251
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
