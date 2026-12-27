I've checked the docs against the diff and found no false lines, so I'm returning a pass.

VERDICT: PASS

## Notes
- NIT: plugins/factory/skills/land/resume.md:8-9: the reflowed "loop stops" paragraph now has one very long line ("…as it takes `gate` in autopilot's train and `marshal` (`review`: …"), and it reads awkwardly. Rewrap it and make clear that `gate` and `marshal` are the causes the loop takes itself. {docs S low}
- NIT: plugins/factory/skills/land/resume.md:70-71: the "Every put-back keeps…" sentence is now joined to the `cause` `patch` sentence on a long line. Rewrap it. {docs S low}
- NIT: plugins/factory/skills/land/SKILL.md:259-260: the cancel sentence was reworded, though the diff doesn't touch that behaviour. It's harmless. {docs S low}

**Done well**
- The marshal appears everywhere a reader would look for it. These are the README's train paragraph, its model-rationale paragraph, its agents table, its `runs/` file list and its script map. REFERENCE.md's ejection causes list and the land skill's `marshal` step, `cause` and report line also cover it.
- Moving the "put-back keeps the landing's records" sentence to `resume.md` leaves the rule stated once.
- The marshal's model (opus) has its reason in the README beside the other role models.
- The `[models]` and `[effort]` blocks in the README are written generically ("a role's model", "every role"). They need no marshal-specific line.

**Read:** the full diff stat, the diffs of docs/REFERENCE.md, plugins/factory/README.md and the land skill's `SKILL.md` and `resume.md`, and `intent.md`. I grepped AGENTS.md, README.md and docs/CONTRIBUTING.md for "marshal" and found no mention. None of them says anything the diff makes false. I also checked the marshal's entries in `factory.py`. I ran no gate and no tests.

**Unsure:** whether the README's agents table should note that the marshal skips runs when fewer than two changes are live. The train paragraph already says "with two or more changes live", so I didn't raise it.
