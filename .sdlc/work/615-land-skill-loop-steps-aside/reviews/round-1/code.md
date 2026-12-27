VERDICT: PASS

I found nothing that needs a change. I didn't run any tests myself and relied on the round-1 gate record, which is green.

- **Move:** `steps.md` holds Step 3's **What the loop does** paragraph and all its bullets, `commit` through `close`, as written.
- **Size:** `SKILL.md` is now 25,654 bytes, down 7,345, which meets the 7,000-byte target. `FACTORY_BUDGETS` is unchanged.
- **What stays in `SKILL.md`:**
  - The commands the session runs and how it starts the loop are untouched.
  - A single sentence replaces the section and names `steps.md` with the condition that reads it.
  - The skill's one WAIT is still there.
- **Side-file rules:** `steps.md` has no frontmatter, no WAIT and no `sdlc.py ship`. Its title note says no command in it is the session's to run.
- **Tests:**
  - `_land_as_run` splices `steps.md` back in, so the phrase pins that read the skill as a run still see the text.
  - The `filed_nits` assertion now reads `steps.md`.
  - The nit-marker test now names `steps.md` instead of `SKILL.md`.
  - The branches set in `test_retro.py` gains `steps.md`.

## Notes
- Done well: the diff stays inside the one section. That fits the intent's constraint about 596 and 604 also editing the land skill.
- One thing I couldn't confirm: the intent asks to add `steps.md` to the skill's side-file paragraph. It is named in the replacement sentence at line 263, which is what the "names each" rule needs. I didn't see a separate side-file paragraph. The gate covers the skill side-file tests.
- NIT: plugins/factory/skills/land/steps.md:20: the long lines in the `commit` bullet were copied verbatim and run past the wrap width (for example the `next-entry` clause). Re-wrapping them would make it easier to read. {style S low}
- Tests and commands: I read `intent.md` and `build/round-1.gate.md`, the diff, `steps.md` and the line references to the side files in `SKILL.md`. I ran no tests myself.
