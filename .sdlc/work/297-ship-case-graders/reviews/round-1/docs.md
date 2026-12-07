VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:142: "what a run wrote is judged by an `llm` grader on its trace" is gone, but the `llm` grader's `focus: trace` paragraph below it still stands. Both are true. {docs S low}
- Done well: the diff updates the one doc that states the grader rule (CONTRIBUTING, *The skills' cases*). It names the file-target `regex` form and says why a judge's trace can miss a write.
- Read: the diff, `intent.md`, AGENTS.md and CONTRIBUTING's grader section. I grepped README.md, REFERENCE.md and CONTRIBUTING for mentions of the changed graders and found none. The grader's `target: {source: file, ...}` and `focus: trace` usage matches how I read the paragraph. I did not check it against the harness itself. `tests/test_evals.py` is not a doc, so I did not review it beyond the name the grader cites.
