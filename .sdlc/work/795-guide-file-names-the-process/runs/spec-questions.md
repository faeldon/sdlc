
Resolved:
- **Where the no is kept:** a config key, as recommended: `[docs] guide_passage = false`, default `true` (R5). The name is mine; say if another reads better.
- **What counts:** a line naming `/sdlc:intent` in a guide file, following a guide's own `@` imports one level, as recommended. Refined from the code: guide files are the policy doc and the three fixed names, not all of `docs.context`, because `README.md` would make this repo read as complete with no rule.
- **The "offer `/sdlc:intent` first" sentence:** in, as recommended (the last sentence of `GUIDE_PASSAGE`).
- **Naming `/sdlc-factory:build`:** no, as recommended.
- **This repo's `AGENTS.md`:** yes, verbatim (R14). Without it, its own `readiness` stops reading as complete.
- **The hook can't afford `load_config()`:** the code answered this. It resolves the base branch through git, so the check reads the file as `land_unchosen()` does and shares the policy rule through one helper (R6).
- **Uninstall:** today it lists only lines matching `MENTIONS_RE`, so a wrapped passage's other lines would be missed. It now also lists lines equal to the rendered passage's (R9).
- **A gap the intent didn't name:** `setup-commit` would refuse a guide imported from outside `docs.context`. Added as R10.

Left for you:
- **A first setup with no guide file:** I ask the Step 2 question there too, with yes proposed. The intent's first outcome reads as if the passage is simply in the new `AGENTS.md`. Asking costs one question but makes a no stick from the start. The alternative is no question on a first setup, with a no then possible only by editing the draft.
- **The wording of `GUIDE_PASSAGE`, its heading included:** it is what every host gets, and its lines are what uninstall matches.
- **Errs towards true:** a guide that mentions `/sdlc:intent` in passing, say in a command list, counts as having the passage. That follows the intent's rule. A stricter check (the passage's heading, or a sentence pattern) would treat reworded passages as missing, which the intent forbids.
- **Nits:** the prompt offered none, and none is taken in, so the spec has no `Nits taken in:` line.
- **Design notes:** the prompt named none, and none were read.
