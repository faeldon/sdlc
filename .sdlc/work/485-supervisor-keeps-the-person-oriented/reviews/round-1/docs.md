VERDICT: PASS

I found no CHANGE lines. R2 is done, and the docs match the code I checked.

- **R2:** `plugins/factory/prompts/orienting.md` has a new section, *One change or several*, placed after *The order of picks* and before *Landing now or waiting*. It says what you directed:
  - Keep parts together when they would pass or fail together.
  - Split only where one part's open calls, contract or sensitive-path risk, or need for your eyes at landing would hold the others back.
  - Size alone is never a reason, and small related parts like nits stay grouped.
  - Landing joins what was split back into one train when their timing lines up, so a split costs reviews and stops but not gates.
- **Docs:** The new prompt and its hook are described in the factory README, REFERENCE and FEATURES. The factory README (*The supervisor keeps you oriented*) and the FEATURES `orienting` entry both name the one-change-or-several judgment. REFERENCE.md doesn't name it, which is fine.
- **Code:** `factory.py` has `--hook`, `--set`, `--rank`, `INSTRUCTION_CHECK_FILE` and `SESSION_PROMPTS = ("orienting",)`, and `plugins/factory/hooks/hooks.json` runs `instruct --hook` on `SessionStart` with the `compact` matcher.
- **Hook wording:** AGENTS.md line 273 ("the plugin's one hook") still holds for core. The factory's hook is described as "the one hook in the factory's `hooks/hooks.json`", so the two don't contradict.
- **Stale lines:** none.

## Notes
- NIT: docs/REFERENCE.md:2461-2462: the sentence about the hook wraps unevenly, with `runs \`instruct --hook\` after a` on a long line. {docs S low}
- NIT: plugins/factory/README.md:874-877: the new paragraph's line wrapping is ragged, with some lines far over the others' width. {docs S low}
- Done well: the README, REFERENCE and AGENTS.md describe the same hook (`SessionStart`, `compact` matcher, `instruct --hook`, writes nothing, silent in an agent's session) in agreeing words. The README's `instruct` paragraph now covers rank, how-to-check words, `--set` and the refusals.
- Read: the diffs of AGENTS.md, docs/REFERENCE.md, plugins/factory/README.md and the factory skills; all of `prompts/orienting.md`; `hooks/hooks.json`; the hook-related greps across the docs; and the argparse definitions in `factory.py`.
- Not checked: I skimmed `docs/REFERENCE.md` and the `build` and `land` `SKILL.md` diffs rather than reading every hunk. The first `git status` call returned exit 75 because the machine's slots stayed short, so I ran it again and it worked.
