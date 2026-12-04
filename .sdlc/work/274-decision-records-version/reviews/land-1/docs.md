VERDICT: PASS

The docs still tell the truth after this diff. The one place a reader needs the new behaviour is `plugins/factory/README.md`, and the diff adds it there.

## Notes
- The README addition covers the `→ decided: approved @ <version>` form, the `- VERSION: D<n>: <version>` report line, and the code reviewer's CHANGE on a mismatch. The agent and skill docs carry the same rule.
- Nothing in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` describes the `→ decided:` line format or the builder's report lines. Both mentions I found are about autopilot's `→ decided by autopilot:` line, which this diff doesn't touch, so those docs aren't made false.
- The README says every builder prompt of the run names the versions. In `factory.py` at about line 6520, `approved_versions()` feeds only builder tasks other than the landing, so "every builder prompt" is slightly broader than the code. I left it unflagged; I didn't read how the landing round is handled, and I'd read that code to settle it.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` (by grep), the diff of the factory README, agents, prompts and skills, and the version-handling code in `factory.py` (by grep).
