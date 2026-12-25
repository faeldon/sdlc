VERDICT: PASS

The diff changes only the evidence paragraph in `builder.md` and `resolver.md`, plus the test that pins it. I found no doc in the prompt's list that this makes false or that needs an addition.

- `README.md` and `AGENTS.md` don't mention the evidence record's tail or `pipefail`.
- `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't mention them either. The only "last 20" hits in `docs/REFERENCE.md` are unrelated: line 188 is a command's printed tail, and lines 621 and 1561 are other counts. I didn't open line 188, so I'm assuming it describes a different record.
- `plugins/factory/README.md` line 769 already says where the evidence rules live (the exit a chain tells, `set -o pipefail`, the `! ` citation). It isn't in my docs list, but the new text doesn't contradict it.

## Notes
- NIT: plugins/factory/agents/builder.md:331: the new sentence runs long and mixes three facts (the record, the pipe, the `;`). Splitting it would read better. {docs S low}
- Done well: the change stays within the intent. It adds only fact, changes no rule or code, and the two agents' paragraphs match word for word.
- Read: the intent, `git diff`, and a grep of the four listed docs, plus the factory README, for `EVIDENCE_TAIL`, `pipefail` and "last 20". I didn't read `spec.md` or `plan.md`, since this is a Tier 1 change.
