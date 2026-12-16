VERDICT: PASS

I found nothing to change. I ran the change's own tests for the two new rules, and all of them passed. I didn't run the full suite, which is the gate's job.

## Notes
- The intent describes no command a person would run. The nearest end-to-end path is `evidence_problems()`, driven by the change's tests from a captured stream of a real hook refusal, `tests/fixtures/stream-hook-refusal.jsonl`.
- A doubled-backslash citation that matches a real run is judged against that run. One that matches nothing either way is still a problem.
- A hook-refused call cited with `! ` passes. The same call cited plainly gets the new `CITED_HOOK_REFUSED` wording.
- `factory.py` and `scripts/factory_records.py` both carry the new `hook-refused` mend cause, so the two copies stay in step.
- `builder.md`, `resolver.md` and `reviewer-behaviour.md` now tell the agent to cite commands in a fenced block as typed.
- The gate record for round 1, `build/round-1.gate.md`, ends with "Validation passed". I did not rerun the gate.
- There is no `checks.md` in this change, so there were no acceptance checks to read.

## Evidence

$ uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py -k "evidence or hook or backslash or mend"
