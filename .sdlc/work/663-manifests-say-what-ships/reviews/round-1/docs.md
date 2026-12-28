VERDICT: PASS

No doc is made false by this diff. The changes are two `description` strings and one retired phrasing in `tests/test_feature_map.py`.

- The sdlc manifest now says a change's artifacts live in `.sdlc/work/NNN-slug/`, which matches README.md lines 110 and 135.
- The factory manifest's agent list covers all 15 files in `plugins/factory/agents/`: spec-writer, builder, the seven reviewers (code, security, test, behaviour, docs, ui, ux), arbiter, approver, marshal, resolver, autopilot-planner and intent-writer.
- Nothing in AGENTS.md, CONTRIBUTING.md or REFERENCE.md describes the manifest wording, so none needs an edit.
- The new retired phrasing is covered by a fixture line in `test_no_doc_uses_a_retired_phrasing`. I didn't run the test, as the gate is the script's.

## Notes
- NIT: plugins/factory/.claude-plugin/plugin.json:6: the description is a long single sentence with a nested list. A marketplace card may truncate it, and the "Install it only where…" sentence is the part a person most needs. {docs M low}
- Done well: the old "work/" wording was fixed at the source, and the test now stops it coming back. The factory description's "by kind" grouping stays accurate.
- I read the intent, the diff, the factory README's opening, README.md's `work/` mentions, and the `agents/` listing. I did not read the remaining docs line by line, since none mentions manifest text.
