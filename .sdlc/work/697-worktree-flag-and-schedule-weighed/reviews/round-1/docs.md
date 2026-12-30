VERDICT: PASS

The new text in `docs/REFERENCE.md` and `plugins/factory/README.md` matches the repo, and nothing the diff changed makes another doc false.

- `/sdlc:intent` does list `EnterWorktree`.
- `commands.worktree_setup` is the real key.
- `autopilot --run` and its lock are documented in the factory README.

`AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` don't mention `claude --worktree` or `/schedule`, so none of them needs a change. I didn't re-check the claims about what Claude Code itself does (the `worktree-<name>` branch, the `claude/` push branch, `cleanupPeriodDays`) against its docs. They rest on the evaluation.

## Notes
- NIT: docs/REFERENCE.md:~1357: the `claude --worktree` paragraph sits inside the *`.sdlc/work/` and worktrees* section, which is where a reader looks for it. {docs S low}
- Done well: both paragraphs say when to use each tool, and they say plainly what is unknown (whether `cleanupPeriodDays` reaches a change's worktree) rather than guessing. The autopilot record is stated with its figures. The `docs/FEATURES.md` markers moved to `keep` in step.
- I read the diff, `intent.md`, `docs/REFERENCE.md`, and grepped `README.md`, `AGENTS.md` and `docs/CONTRIBUTING.md`. I read neither `spec.md` nor `plan.md`, and I ran no commands beyond greps.
