VERDICT: PASS

## Notes

The change kept for docs last round was made. `plugins/factory/README.md:354` now says `/sdlc-factory:build` "shows what moved and the undo, or, for a run it holds, how far behind the base it is". That matches Step 1 of `plugins/factory/skills/build/SKILL.md`. The rework made nothing false in any doc I checked.

- NIT: plugins/factory/skills/land/SKILL.md:67: it says "Whether to land now or wait" is in `prompts/orienting.md`, which now only points on to `skills/status/factory.md`. It is still reachable, and spec R11 keeps the land skill out of this change. {docs S low}

**Done well:**
- `orienting.md` says where the order of picks and *Landing now, or waiting* now live, so the land skill's pointer still leads somewhere.
- The sizes recorded in the new budget test's docstring (2,521 and 58,167 bytes) match the files.

**Read:**
- `plugins/factory/prompts/orienting.md`
- `plugins/factory/skills/build/SKILL.md` and `seed.md`
- `plugins/factory/README.md`: the passages at lines 320-399 and 1059-1067, plus the diff's two hunks
- `plugins/factory/skills/land/SKILL.md`, lines 55-79
- `spec.md` and `decisions.md`
- The diffs of `docs/FEATURES.md`, the factory README and `tests/test_skills.py`

**Commands:** `git status`, `git diff` on those three files, `git grep` for references to the cut sections across the `.md` and `.py` files, and `wc -c` on the cut files. `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` I only searched this round, for mentions of the build skill and `orienting.md`.
