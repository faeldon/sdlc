VERDICT: PASS

## Notes
No nits.

**Done well**
- `plugins/factory/agents/approver.md:136-139` states the wrap format as `item_lines()` reads it: lines indented deeper, joined with single spaces, ending at a line that isn't deeper or that starts `- UNDONE:` or `- RECOVER:`. The agent is now asked for the same format the code accepts.
- The docstrings of `read_proposals()`, `item_lines()` and `read_recover()` match the diff, including the move from `UNDONE_RE` to any `- UNDONE:` line as the stop. They also cover unwrapping a line in one pair of backticks, which `read_proposals()` now does too.
- AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md needed no edit. My searches found no statement in them about how a `- UNDONE:` line is laid out, so the change makes nothing there false. The detail belongs in the agent doc and the docstrings, where it now is.

**What I read**
- **Change files:** `intent.md`. This is a Tier 1 change, so there is no `spec.md` or `plan.md`, and there is no `decisions.md`.
- **Diff:** `git status` and `git diff`. The test file's part of the output was truncated and I saw only its end, which doesn't affect the docs pass.
- **Docs:** AGENTS.md (given in full), and searches of README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and `plugins/factory/README.md` for undone, recover and `decision.md` wording, not full reads. I also read `approver.md` around the changed lines.
- **Code search:** I searched `plugins/factory/scripts`, `plugins/factory/agents` and `scripts` for other readers or descriptions of `- UNDONE:` and `- RECOVER:` lines.

I did not run the gate or any tests.
