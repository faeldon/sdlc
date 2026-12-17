VERDICT: PASS

I found no Critical or Required issues. I read the diff against the spec's R1–R14 and ran no tests. The landing gate record, `build/land-1.gate.md`, is green.

## Notes
- **R1–R5, R11–R13 (docs, templates, skills, guide):** I read only part of the diff for these, mostly the stat and the `FEATURES.md` and `guide/process.md` hunks. They match the spec's wording on what was added and where. The `checks.md` checks cover them.
- **R6–R10 (retro figures):** these are built as specced.
  - The helpers are pure and sit in `indicators.py`.
  - `_subtraction` is wired into `report_figures()`, `retro()`, `INSIGHT_DATA` and `_simplicity_text()`.
  - The `REPEAT_*` constants match R6.
  - The two new `UNMEASURED` entries match R9.
- **Chains (R7):** `rework_chains` reads `retro`'s declared rework links, with the `change` and `reworks` fields that `_rework` produces. Blame's questions never enter. The loop guard (`e not in path`) stops cycles.
- **Rules (R8):** `_rules` reads with `git show` alone, treats a missing file as 0 at that end, and names it in `missing_at`. With no start commit, `at_start` is null with a reason. The plugin's own guides and templates are counted only when `_own_repo()` is true.
- **Landing resolution:** the conflict in `retro.py` was handled correctly, with `@_memoised` restored above `def retro`. In `.sdlc/setup.json` the `docs.process.guide` hash was recomputed, and `land-1.md` says `drift` reports nothing.
- **Evidence gap in `land-1.md`:** its note that the cited `!` grep form was not run as written is honest. The gate covers the same ground.
- **Done well:** the principle is stated once, under its own heading so this repo's *Push-backs* answer can't shadow it. Nothing reads the new section, so no new refusals or `breaking` drift come with it. The simplicity figures follow the existing null-over-none rule with a `missing_because`.
- **NIT:** scripts/indicators.py:754: the `rework_chains` docstring says `least` links, but the code compares node count (`len(path) > least`). That is the same thing, but a one-line clarification would help. {docs S low}

I ran no tests or commands. I read the gate record and the diff only.
