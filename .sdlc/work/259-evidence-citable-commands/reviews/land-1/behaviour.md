VERDICT: PASS

The change does what the intent's Approach says. Both briefs and the refusal wording carry the new text, and the two tests that pin it pass.

- **Briefs:** `builder.md` and `resolver.md` each add one sentence to their `## Evidence` instruction. It says to run each cited command as its own call, or join them with `&&`, never `;`, and to cite each exactly as it ran.
- **Refusal wording:** the chained-part refusal in `evidence_problems()` now ends "run it on its own, or join it with `&&`". The logic around it is unchanged.
- **Tests:** `test_the_evidence_prompts_ask_for_citations` checks both briefs for the new words. `test_a_cited_part_has_no_better_exit_than_the_call_s` asserts the new refusal text.
- **Gate:** `round-1.gate.md` records `GATE: PASS` with exit 0.

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there are no acceptance checks to read.
- The intent's open question, whether the behaviour reviewer's brief should get the same line, isn't answered by the diff. `reviewer-behaviour.md` is untouched. That is within the intent's stated scope, so I didn't raise it.

## Evidence
$ cat .sdlc/work/259-evidence-citable-commands/build/round-1.gate.md
$ uv run --group dev pytest tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s -q -p no:xdist
