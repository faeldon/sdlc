VERDICT: PASS

Both changes kept from round 1 were made. The README, the build skill and the refusal text in `factory.py` now agree.

- **Whether an answer is written.** They agree on one rule. The supervisor writes no answer once a decision is in. An answer that was already written stays in `decisions.md`, unbuilt. The README (line ~682), SKILL.md (~721) and `decided_after_decision()` all say this.
- **Where `decide` asks the line.** All three name the same point and the same ESCALATE route. `/sdlc-factory:decide NNN` records and asks the line after handback, and an ESCALATE goes back to build with `/sdlc-factory:build NNN`.

## Notes
- NIT: plugins/factory/README.md:638: the "A builder report written after the approver's decision is a `stop` too" paragraph still sits after the steps table with no row for it. A `stop` row or a pointer from the table would be easier to find. {docs S low}
- Done well: the refusal text builds its options from the decision actually read. It leaves out `/sdlc:ship` for an ESCALATE and the build route for a READY. That keeps it true to the three docs.
- I read the round's diff for the README and SKILL.md, and `decided_after_decision()` in `factory.py`. The other docs the prompt names don't mention this behaviour, and I didn't open them. I ran no commands beyond reading.
