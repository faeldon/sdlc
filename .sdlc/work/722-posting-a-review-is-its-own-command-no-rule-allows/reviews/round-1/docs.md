VERDICT: PASS

No doc now says something false, and the diff adds nothing a reader needs that no doc already says.

- The `--post` flag is gone from every doc. Only tests still mention it, and those assert it is refused.
- `docs/REFERENCE.md` documents `post-review`: which modes ask, the `ask` rule that makes auto mode ask too, and that a refused prompt counts as a no.
- `docs/FEATURES.md` and `docs/PROCESS.md` are updated to match.
- `README.md`, `AGENTS.md` and `docs/CONTRIBUTING.md` still hold: they say "your yes posts it" or name only `pull_review.py`.

## Notes
- NIT: docs/REFERENCE.md:~770: the `ask` rule, `Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`, is not checked against Claude Code's matcher for `${CLAUDE_PLUGIN_ROOT}` paths. Checking it would settle whether the rule matches in practice. {docs S med}
- Done well: the REFERENCE paragraph covers every permission mode and says how to undo the prompt. The FEATURES and PROCESS maps were updated in step with it.
- I read the diff of REFERENCE, FEATURES, PROCESS, `skills/review-pr/SKILL.md` and `scripts/sdlc.py`, and `intent.md`. I grepped `README.md`, `AGENTS.md` and `docs/CONTRIBUTING.md` for post references. I did not run `claude plugin validate` or any command.
