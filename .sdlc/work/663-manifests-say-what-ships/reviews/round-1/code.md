VERDICT: PASS

The change meets all four outcomes in `intent.md`.

- **sdlc manifest** (`.claude-plugin/plugin.json`): the description now names `.sdlc/work/NNN-slug/` as where a change's intent, spec and plan live, on the change's own branch.
- **Factory manifest** (`plugins/factory/.claude-plugin/plugin.json`): the description lists the agents it ships. I checked it against `plugins/factory/agents/`. The spec-writer, builder, seven reviewers (code, security, test, behaviour, docs, ui, ux), arbiter, approver, marshal, resolver, autopilot-planner and intent-writer are all there.
- **Retired phrasing** (`tests/test_feature_map.py`): "artifacts under work/" is now refused in the retired-phrasings test, with a matching fixture line. The builder's evidence shows the test going red when the pattern is removed (`17 == 18`), so the new line can fail.
- **Gate**: `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round --remote`, exit 0). The builder also ran `claude plugin validate --strict` on both plugins.

Only `description` fields changed. There is no version bump, no named host project and no agent-as-author wording.

## Notes
- NIT: `plugins/factory/.claude-plugin/plugin.json:6`: the description runs to about 480 characters, against "a sentence or two" in the constraints. It is accurate, but the marketplace listing may truncate it. {style S low}
- The builder added the autopilot planner and intent-writer, which the Approach omitted, because `agents/` ships both. That is the right call.
- I ran no tests. I read the diff, the builder's report and evidence, and the gate record.
