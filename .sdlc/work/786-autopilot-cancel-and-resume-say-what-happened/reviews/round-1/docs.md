VERDICT: PASS

I found no CHANGE lines. `CANCEL_WAIT`, `CREATE_BREAKAWAY_FROM_JOB` and the "may end with the task" wording all exist in `autopilot.py`, and the README, the skill and the code agree. I didn't run any commands beyond grep and diff.

## Notes
- NIT: plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with. Move it back next to that sentence. {docs S low}
- NIT: plugins/factory/README.md:~2182: the new cancel sentence runs onto one very long line, which breaks the file's wrapping. Rewrap it. {docs S low}
- Done well: the README, the skill's Step 0 and the skill's scheduled-task advice all changed with the code. The `Bash(<resume.command>)` allow rule is now recommended ahead of a broad permission mode. The edits point to 786 rather than restating the code.
- Docs read: `intent.md`, the diffs of `plugins/factory/README.md` and `skills/autopilot/SKILL.md`, and the cancel/resume mentions in `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `README.md`. None of those three has an autopilot cancel or resume line that goes stale.
