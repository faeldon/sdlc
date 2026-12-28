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

## F1. [nit] [correctness] plugins/factory/scripts/machine_pool.py:~689: the CPU branch calls `_live_holds(where)` on every poll that reaches it.

plugins/factory/scripts/machine_pool.py:~689: the CPU branch calls `_live_holds(where)` on every poll that reaches it. It could reuse the `MEMORY_POLL` throttle that `slots_wait` uses.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [important] [context] The Machine-strip description says a Gate queue row shows "its place, change number, kind, cause and wait".

docs/REFERENCE.md:2033: The Machine-strip description says a Gate queue row shows "its place, change number, kind, cause and wait". The diff changed the row to kind and step, then which wait it is, with the cause's words only as a fallback. The same diff rewrote the `status` description at line ~1997 and MACHINE.md's matching paragraph. Edit it to "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and folder on hover". Also change the example `1. 003 gate · memory pressure · waited 2m` to include the step, as MACHINE.md's own example does, or leave it as is if you keep that shorthand.

Evidence: docs/REFERENCE.md:2033
Class: docs review, round 1
Disposition: fixed
By: docs

## F3. [nit] [context] the memory-veto case says the ticket "says `memory pressure`".

plugins/factory/MACHINE.md:269: the memory-veto case says the ticket "says `memory pressure`". For the hand gate it now reads `memory pressure (whose can't be read)`.

Evidence: plugins/factory/MACHINE.md:269
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] "an agent's `slots full` wait can be checked against it" still holds, but the wait now reads `agents' room full: n of n held` or `slots full: …`.

plugins/factory/MACHINE.md:177: "an agent's `slots full` wait can be checked against it" still holds, but the wait now reads `agents' room full: n of n held` or `slots full: …`.

Evidence: plugins/factory/MACHINE.md:177
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] plugins/factory/scripts/machine_pool.py:~713: the CPU branch calls `_live_holds(where)` on every poll that reaches it.

plugins/factory/scripts/machine_pool.py:~713: the CPU branch calls `_live_holds(where)` on every poll that reaches it. It could reuse the `MEMORY_POLL` throttle that `slots_wait` uses.

Evidence: reviews/round-2/code.md
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [context] the example `1.

docs/REFERENCE.md:2032: the example `1. 003 gate · memory pressure · waited 2m` leaves out the step. The prose now says "kind and step", but I read the example as shorthand that still works.

Evidence: docs/REFERENCE.md:2032
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
