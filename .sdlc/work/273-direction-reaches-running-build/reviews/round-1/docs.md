VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:~408: the "never asked again" paragraph says the builder is "told the answer by the `direct` step". The table row says `direct` is also the step for a fresh direction. This is consistent, but a reader scanning the table might miss the answered-again case. {docs S low}
- Done well: the diff updates the factory README (step table, a new ledger section, the records list), the build SKILL (the `direct` step and the person-words section) and AGENTS.md (the `verdicts` read-set). I found no stale claim. The README's old "restart --words" text isn't contradicted, and the root docs (REFERENCE, CONTRIBUTING and README) don't cover this factory-internal behaviour.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, and the diffs of AGENTS.md, the factory README, the build SKILL and board.py. I ran grep only, no gate.
