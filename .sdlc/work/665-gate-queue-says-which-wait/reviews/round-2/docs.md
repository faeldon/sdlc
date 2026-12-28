REFERENCE.md now says "kind and step, which wait it is", so the kept change was made. The two nits are unchanged and still true.

VERDICT: PASS

## Notes
- NIT: plugins/factory/MACHINE.md:269: the memory-veto case says the ticket "says `memory pressure`". For the hand gate it now reads `memory pressure (whose can't be read)`. {docs S low}
- NIT: plugins/factory/MACHINE.md:177: "an agent's `slots full` wait can be checked against it" still holds, but the wait now reads `agents' room full: n of n held` or `slots full: …`. {docs S low}
- NIT: docs/REFERENCE.md:2032: the example `1. 003 gate · memory pressure · waited 2m` leaves out the step. The prose now says "kind and step", but I read the example as shorthand that still works. {docs S low}

Done well: REFERENCE.md's `status` and Machine-strip descriptions now match MACHINE.md's wording.

I read docs/REFERENCE.md around lines 1997–2035 and plugins/factory/MACHINE.md at lines 158–177 and 266–271. I did not re-read AGENTS.md, README.md or CONTRIBUTING.md this round, because the rework touched only REFERENCE.md.
