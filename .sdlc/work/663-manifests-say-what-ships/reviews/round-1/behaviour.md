VERDICT: PASS

The spec names no command to run, so I checked the manifests against the READMEs and the agent list. Nothing in this change is a CHANGE or a DECISION.

## Notes
`checks.md` doesn't exist for this change, so there were no acceptance checks to read.

## Evidence
- **Diff:** only the two `description` strings and `tests/test_feature_map.py` changed. The test file gains the retired phrasing `\bartifacts under work/` and the fixture line "Numbered artifacts under work/."
- **sdlc manifest:** the new description names `.sdlc/work/NNN-slug/` and an idea-to-reviewed-commit pipeline. It also keeps the tier sizing, the approval at every stage that writes, and the policy from `.sdlc/config.toml`. The README's opening says the same.
- **Factory manifest:** `plugins/factory/agents/` holds the spec-writer, builder, approver, arbiter, marshal and resolver. It also holds the code, security, test, behaviour, docs, ui and ux reviewers, plus `autopilot-planner` and `intent-writer`. The description names all of them, and the factory README mentions the planner and intent-writer.
- **Retired-phrasing test:** `pytest tests/test_feature_map.py -k retired` passed (2 passed).
- **Manifest validation:** `claude plugin validate --strict` passed for both the root and `plugins/factory`.
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, Attempt 1, Scope round. I didn't run the gate again.
