VERDICT: PASS

The change does what the intent asks, and I found nothing that needs rework.

- **Briefs:** `builder.md` and `resolver.md` each gain one sentence in `## Evidence`. It says to run each cited command as its own call, or join them with `&&`, never `;`, and to cite each exactly as it ran.
- **Refusal wording:** the chained-part refusal in `evidence_problems()` now ends "run it on its own, or join it with `&&`". The logic around it is unchanged.
- **Tests:** `test_the_evidence_prompts_ask_for_citations` checks both briefs for the new sentence. `test_a_cited_part_has_no_better_exit_than_the_call_s` checks the refusal's full text.
- **Other uses of the old wording:** nothing outside those two tests and `factory.py` quotes the old refusal text.

## Notes
- D1 (leave the behaviour reviewer's brief out and file its cited-but-never-run `cat` as its own bug) is an open default. I reviewed against it, and it holds: the intent's Outcome names only the builder and resolver briefs.
- Done well: the change is minimal and sits where the existing tests already pin the evidence wording.
- I read the gate record, `build/round-1.gate.md` (PASS). I ran no tests of my own.
