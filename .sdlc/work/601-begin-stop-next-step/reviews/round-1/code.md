VERDICT: PASS

The change does what the intent asks. A stopped landing whose `after` is `run_records.BEGIN_AFTER` now gets a next step with no `by hand`. Every other stop keeps its words, and the new test checks both cases.

- **Requirement:** a begin stop's next step has no `by hand`. `scripts/board.py:1461` branches on `after == BEGIN_AFTER`. The branch uses the stop's first problem, and `/sdlc-factory:land NNN` is added unless the problem already names it.
- **Requirement:** with no problem recorded, begin's own way on is used. The fallback string comes from the Approach.
- **Requirement:** another stop keeps its hand way. The `gate` stop in the test still ends `by hand`.
- **D1:** I reviewed against the builder's default. The prefix is `the landing stopped at begin:`, the same words as the need, not the Approach's `the train left it out at begin:`. The decision is open and unticked, and the builder's reasoning holds: begin's problem already opens with `left out of the train:`.

## Notes
- NIT: `scripts/board.py:1465`: the card quotes the first problem with its commas. `needs_of()` swaps them for `;` because `status` joins needs with commas. The card has no such join, and the intent said "the whole first problem". So this is intended, and the two wordings differ only in punctuation. {style S low}
- NIT: `docs/REFERENCE.md:1747`: the added sentence makes a line much longer than its neighbours. Rewrap it. {docs S low}
- Done well: the begin case is told apart by the recorded `after` rather than removing the hand way everywhere. One parametrised test covers the problem, no-problem, problem-names-landing and other-stop cases. It runs for both `test` and `shipped` stages.
- Checks: I read `build/round-1.gate.md` (PASS, `--round` scope) and ran no tests myself.
