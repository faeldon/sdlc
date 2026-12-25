VERDICT: PASS

The change matches the intent and plan, and it makes no code change. Two things checked out:
- `builder.md` and `resolver.md` carry the same new sentence word for word.
- The "last 20 lines" wording matches `EVIDENCE_TAIL = 20` in `evidence.py`.

I read the gate record `build/round-1.gate.md`: attempt 1 (`./check.sh`) and attempt 2 (`./check.sh --round --remote`) both passed. I did not rerun the gate or any test.

## Notes
- NIT: plugins/factory/agents/builder.md:332: the `pipefail` clause ("earlier in the same call") leaves out that `_pipefail()` ignores it once it has been turned off since. This matches the intent's wording, and it's a rare case. {docs S low}
- Done well: `test_the_evidence_prompts_ask_for_citations` ties the "20 lines" figure to `factory.evidence.EVIDENCE_TAIL`, so a changed tail fails the test until the prompts follow.
- Not checked: whether the wording actually cuts the pipe refusals. That's for the next retrospective's `SHAPE_PIPE` counts, as the intent's open question says.
