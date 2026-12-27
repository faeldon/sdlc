VERDICT: PASS

The diff moves a section of the land skill into a side file. It changes no command, flag, key, path or default that the four docs state.

I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for the land skill's side files (`resume.md`, `cases.md`, `steps.md`). The only hit is `docs/FEATURES.md:123`, which points at `SKILL.md` as the place the land skill is specified. That is still true. `FEATURES.md` isn't one of the docs I was given, and its entry needs no edit.

The new `steps.md` adds nothing a reader needs that is missing from another doc. It moves text as written, and `SKILL.md` points to it.

## Notes
- NIT: plugins/factory/skills/land/steps.md:1: the title `# Land — what the loop does` sits above a section that repeats the same words in bold (`**What the loop does.**`). It's harmless, and the move said "as written". {docs S low}
- Done well: `SKILL.md` names `steps.md` with the condition that reads it. The tests were updated to follow the move, including the `_land_as_run` splice and the `branches` set in `test_retro.py`.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the 615 intent, the full diff and the head of `steps.md`. I ran only grep.
- I didn't read the spec or plan. Tier 1 has none.
- I didn't open `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. Their only relevant content would be a mention of the land skill's side files, and the grep found none.
