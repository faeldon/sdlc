VERDICT: PASS

No doc is false after the diff, and none needs a new line.

I checked these claims against the code and the diff:
- **REFERENCE.md:** the new *A factory landing* section and the replaced *Its limits* bullet match the diff.
- **plugins/factory/README.md:** the `land` entry and the autopilot paragraph match. `MERGE_EVERY` is 60 and `MERGE_WAIT` is 3600 in `train.py`, as the README says.
- **AGENTS.md:** the *Landing through a pull request* and factory paragraphs are updated correctly. The diff also reflows part of the factory paragraph and changes "and never the register" to "never the register". That is harmless, and I raised no CHANGE for it.
- **docs/PROCESS.md:** the `MEMBER_LIFECYCLE` diagram and its prose now include `proposed`.
- **`plugins/factory/skills/land/SKILL.md`:** it points to the new `pr.md`.

I found no leftover mention of `pr_mode_refusal`, `PR_MODE` or "the factory doesn't land this way" in the docs or skills.

## Notes
- NIT: docs/CONTRIBUTING.md:460: the `train.py` row says "it commits nothing". The train now also proposes, so it may be worth adding "proposes where `land` is `"pr"`". It still commits nothing, so the line stays true. {docs S low}
- NIT: docs/FEATURES.md:59: the `proposed change` entry covers only a change shipped by hand. It could mention that a factory train now proposes too. {docs S low}
- Done well: the one-at-a-time rule and the stop conditions are written out in the README and in REFERENCE. The AGENTS.md map stays short and points to `landing._pr_propose()`.
- I read AGENTS.md, README.md, CONTRIBUTING.md, REFERENCE.md, PROCESS.md, FEATURES.md, the factory README, `land/SKILL.md` and the `git diff` of each. I also grepped for the removed names and the new constants.
