VERDICT: PASS

The change does what the intent's Outcome says, and I found nothing to send back.

- The builder and resolver briefs each have the new sentence after the unpiped-command instruction. It says to run each cited command as its own call, or join them with `&&`, never `;`, and to cite each exactly as it ran.
- The chained-part refusal in `evidence_problems()` now ends "run it on its own, or join it with `&&`". Its logic is unchanged.
- `test_the_evidence_prompts_ask_for_citations` fails if either brief drops the sentence, and `test_a_cited_part_has_no_better_exit_than_the_call_s` pins the refusal's words. Both pass.
- D1 in `decisions.md` leaves the behaviour reviewer's brief out of 259 and files its cited-but-never-run `cat` as its own bug. That matches the intent's Outcome, so I raised no decision.

## Notes
- The intent names no end-to-end command, so I ran the two tests that exercise the changed brief and refusal wording.
- `checks.md` does not exist for this Tier 1 change, so there are no acceptance checks to read.
- The gate record shows `GATE: PASS` for round 1, with exit 0 on `./check.sh`. I read it with Read and did not rerun the gate.

## Evidence
$ uv run --group dev pytest tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s -q -p no:cacheprovider
