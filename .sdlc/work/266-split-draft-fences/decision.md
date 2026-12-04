DECISION: READY

**Why:** The intent's outcome is met. The cause is found from the two raw replies and named in `notes.md`: both writers wrapped the draft in a fence opened in the preamble, which `split_draft()` never saw. `_wrapped_end()` fixes it, and the new tests cover both recorded shapes plus two edge cases. All three reviewers returned PASS, the gate was green, and there is no `decisions.md`, so no defaults are open.

**Open items:**
- The code reviewer raised one low NIT: a wrapped draft holding a closing fence line followed by a bare `---` rule would end early. It is rare and the reviewer suggested only a docstring line, so nothing blocks the change.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `_wrapped_end()` and its call in `split_draft()` in `plugins/factory/scripts/factory.py`, then the tests in `tests/test_factory_agent.py`.
- Autopilot's intent-writer uses the same function, so it gets the fix too.
- No published interface is touched.
- Neither the builder nor the behaviour reviewer ran the old code to confirm the new tests fail without the fix. The builder reports three of the four cases failed before the fix.
- The behaviour reviewer could not re-run the real 240 and 246 replies, because the session transcripts aren't in the tree. The 301/34 and 239/9 line counts are the builder's own.

- IMPACT: patch — the spec-writer's reply now splits correctly when the draft is wrapped in a fence, so no recheck run is needed.

- UNDONE: The spec-writer's prompt could ask for an unwrapped draft. Both writers wrapped it, and 240's person had to ask for the fence to go. → seed: Ask the spec-writer for an unwrapped draft
