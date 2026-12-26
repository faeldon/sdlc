VERDICT: PASS

No doc is made false by the diff, and none needs a new line.

The diff only edits two agent prompts (`plugins/factory/agents/builder.md`, `plugins/factory/agents/reviewer-code.md`) and adds one test in `tests/test_skills.py`. I grepped AGENTS.md, CONTRIBUTING.md and the factory README for "comment". Every hit is about GitHub issue comments or YAML comments. None describes how the builder or the code reviewer treats code comments. The new rule is stated once, in the prompts the agents read, which is where it belongs.

## Notes
- Done well: the rule sits in the two prompts alone, and the test pins both. The test covers the three kinds allowed, the `DECISION` and `notes.md` route, and that the reviewer asks for removal as a `CHANGE` line and judges only the comments the diff adds.
- Read: `intent.md`, the diff, and the four docs the prompt names (read as grep hits for "comment", not line by line), plus `plugins/factory/README.md` on the same grep. I ran no command that writes and did not run the gate.
