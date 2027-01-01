VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:642-644: This is the paragraph that lists what `train --begin` refuses: `--way direct`, and `--by person` or `--by auto` in an agent's session. The diff adds a refusal, `--by person` for any change the last recorded landing question didn't ask about, or for every change when no record reads. Nothing in REFERENCE.md, the host-facing contract, says so. The diff's only REFERENCE.md edit is the `signals=` rewrite at about line 3945. Add one sentence after the agent's-session clause: `train --begin --by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads. It moves nothing, and a part of the batch still begins, as `leave one out` leaves.
- CHANGE: [context] plugins/factory/README.md:49-52: The new sentence sits between "never an agent's." and "The difference is only a way to read the terms: the yes approves them whole." "The difference" used to follow the sentence about agent sessions. It now follows the new refusal, so the reader can't tell what it refers to. The long line also breaks the file's wrapping. Move the new sentence after "them whole." and wrap it at the file's width.

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:244: docs {cost S, value low}. "ask again from Step 0" depends on Step 0 being the question step. I didn't check that.
- Done well: the `_relanded_by_person()` docstring matches the code change, including the amend-only-when-changed behaviour. The SKILL.md note sits right after the `--by person` command.
- Read: the diff, intent.md, AGENTS.md, and the surrounding lines in README.md and REFERENCE.md. I didn't read CONTRIBUTING.md.
