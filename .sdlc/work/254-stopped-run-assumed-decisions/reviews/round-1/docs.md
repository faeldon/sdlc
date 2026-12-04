VERDICT: PASS

The docs match the diff. I found no false line and no doc that needs a new line.

## Notes
- NIT: docs/REFERENCE.md:~947: the new `decisions` sentence is one long run-on, and the line before `tracked edits and its own folder` is now over-wide. Splitting the `decisions` part into its own sentence would read better. {docs S low}
- Done well: AGENTS.md's carve-out names the one new core write (`--confirmed`, 254). REFERENCE.md covers the new `preflight` part, the `--confirmed` and `--changed` flags, and the `--preview` change. The `--confirmed` and `--changed` flags and the `decisions` part exist in `scripts/sdlc.py`.
- Docs read: AGENTS.md and docs/REFERENCE.md (the diffs), plus README.md and docs/CONTRIBUTING.md (grepped for decisions and preflight parts). Neither README.md nor docs/CONTRIBUTING.md mentions what changed.
- Not checked: I did not read the skill files (`skills/ship/SKILL.md`, `factory.md`, `assumed.md`) or the code behind the flags beyond the `grep` hits.
