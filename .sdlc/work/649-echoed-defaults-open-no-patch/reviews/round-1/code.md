VERDICT: PASS

I found nothing Critical or Required. Each outcome bullet has a test that fails without the change, and the gate record is green.

**Requirements**
- **594's and 588's ledgers, confirmed, read built.** `test_a_reviewer_default_echoing_a_followed_builder_line_is_built` covers both, built from the real ledgers. It checks that `unbuilt_answers()` is empty and that `ask` says `ship`.
- **Defaults that still read `kept`.** In `ECHO_CASES`, D3 and D4 name no line, D5 names a builder line answered with an alternative, D6 names another reviewer's line, and D12 names a builder line that is still open. D13 names two builder lines, one of them changed, so the whole echo reads `kept`.
- **Changed answers.** D7, an echo answered with words, still reads `changed`.
- **Superseded lines.** D10 names D8, which D9 superseded. `echoes_followed_builder()` follows it to D9, which is kept, so D10 reads built. The test expects D10 to be absent from the unbuilt list.
- **Core's copy.** `run_records._echoes_followed_builder()` is a pinned copy of the factory's rule. `test_core_reads_an_echoed_builder_default_as_the_factory_does` compares the two over 594, 588 and the mixed cases, with the records ledger and without.

**Contract**
- No agent answers a decision. The rule only reads decided lines, and a changed answer is never skipped.
- The rule reads the ledger alone, as `unbuilt_answers()` does.
- The decide skill and README wording match what the code does.

**Notes**
- D1 and D2 in `decisions.md` are the builder's own defaults, and both follow the Outcome. D1 treats an echo of a builder line the person later changed as unbuilt. D2 treats an echo of a line that is still open as `kept`. I raise nothing further on either.
- NIT: `plugins/factory/scripts/factory.py:4648`: `unbuilt_answers()`'s docstring was re-wrapped, leaving a ragged line ("a vouched answered record" followed by a short line). {style S low}
- NIT: `plugins/factory/scripts/factory.py:4640`: the rule takes any `D<n>` anywhere in the question's text. The intent's open question recommended a `D<m>` before the first ` → `. The question text is already cut before the arrow, so this is equivalent. A prose "D1" that names something else could still match, but it needs a builder line with that id to be followed, so the risk is low. {robustness S low}
- Done well: the fixtures are the real 594 and 588 ledgers. The pin test shows the two readers agree. The helper stays beside `unbuilt_answers()`.
- I ran no tests. I read the gate record `build/round-1.gate.md`: `GATE: PASS` at `Scope: round`, exit 0.
