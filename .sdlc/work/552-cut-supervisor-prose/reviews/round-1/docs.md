VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:354: it says `/sdlc-factory:build` "shows how far behind it was, what moved and the undo". The new Step 1 of `plugins/factory/skills/build/SKILL.md` shows the `behind` count only when `fresh` returns `held`; otherwise it shows the state, `from` → `head` and `undo`. Neither `start`'s question nor its preview prints the count. Edit the line to "and shows what moved and the undo, or, for a run it holds, how far behind it is". If the count should still be shown after a rebase or fast-forward, keep "how far behind it was (`behind`)" in Step 1 instead and leave the README as it is. `fresh` does print `behind`.

## Notes

- NIT: plugins/factory/skills/land/SKILL.md:67: it says "Whether to land now or wait" is in `prompts/orienting.md`, which now only points on to `skills/status/factory.md`. It is still reachable, and spec R11 keeps the land skill out of this change. {docs S low}

**Done well:**
- The factory README's *The supervisor keeps you oriented* paragraph and the `orienting` entry in `docs/FEATURES.md` match the rewritten `orienting.md`. Neither still claims it weighs one change or several.
- The headings `orienting.md` points to exist: the order of picks in `skills/status/SKILL.md` Step 3, and *Landing now, or waiting* in `skills/status/factory.md`.
- The README's claim that the build skill shows the agent-run count before you approve still holds, because `start`'s question and preview both print it.

**Read:**
- The intent, spec, plan and decisions.
- The diffs of `docs/FEATURES.md`, the factory README, `orienting.md` and `SKILL.md`. I saw only the opening of the side-file diffs and did not check them line by line against the docs.
- `skills/status/factory.md`, the order of picks in `skills/status/SKILL.md`, and passages of `factory.py` and the factory README.
- `AGENTS.md`, from the session context. I checked `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by targeted searches, not whole.

**Commands:** `git status`, `git diff`, `grep` and `sed`. Two shell reads exited 75 (no machine slot), so I read those passages with the file reader; nothing in the verdict depends on an unrun command. I did not run the gate.
