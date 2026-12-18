VERDICT: PASS

- NIT: plugins/factory/README.md:~1260: `sweep` is named only in the "reads/writes" paragraph and the `runs/owed.md` entry. The README has no command-table row or usage line for it (flags, JSON fields `next`, `owed`, `live`, `idle_since`, `stalled`). The build skill describes those fields, so this is only a discoverability gap. {docs S low}
- NIT: docs/REFERENCE.md:~965: the Stalled paragraph in the board section reflows awkwardly. The line "file that won't read, at any stage, or" is short, so the wrap looks like a leftover. {docs S low}

## Notes
Done well:
- The ten-minute threshold agrees across the code (`STALL_MINUTES = 10`), REFERENCE, FEATURES and the README.
- The "sixth column" wording became "last column" in both REFERENCE and the status skill, so no stale count remains. I grepped for other column counts and found none.
- AGENTS.md says in one place that the owed record and the busy locks are core's reads, and the details sit in REFERENCE and the README.
- Both skills carry the post-summary read, as the intent asked.

I read:
- AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, as the prompt named. I read the diff of docs/FEATURES.md, plugins/factory/README.md, the build, land and status SKILL.md files, and `intent.md`.
- I ran grep checks for stale column counts and for the threshold constant.

I didn't read the code that decides stalled in detail. The docs agree with its docstrings and constants.
