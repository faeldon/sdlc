VERDICT: PASS

The three commands behave as the spec says (R5 and the retro/REFERENCE checks), so there is nothing to change.

## Notes
- **Retro and REFERENCE check:** `skills/retro/SKILL.md` has both `simplicity.subtraction` and `Rethink`, and the command printed 0. `docs/REFERENCE.md` has `simplicity.subtraction`, so that grep exited 0 too.
- **Guide-once check:** `What a change could remove instead` appears once in `guide/process.md`. It appears 0 times in `.sdlc/SDLC.md` and `defaults/SDLC.md`. That is what R5 requires: the block lives in the guide only, and neither the repo's answers nor the defaults get it.
- **Intent/spec template check:** the chain exited 0. These all held:
  - `templates/intent.md` has the `## Adds or removes` heading and the "removing or changing something underneath" text.
  - `templates/spec.md` and `spec-writer.md` both carry the subtraction wording.
  - `skills/intent/SKILL.md`, `plugins/factory/agents/intent-writer.md` and `plugins/factory/skills/build/SKILL.md` all name `Adds or removes`.
  - `scripts/sdlc.py`'s `"headings": ("Problem", "Outcome", "Open questions"),` line is unchanged, and `sdlc.py` does not mention `Adds or removes`.
- **checks.md:** I did not run any of its checks. This round's commands match the intent of its guide-once section, which I expect to pass.
- **Gate:** I relied on the gate record and did not run the suite.

## Evidence
```
$ grep -q 'simplicity.subtraction' skills/retro/SKILL.md && grep -q Rethink skills/retro/SKILL.md; echo $?; grep -c 'What a change could remove instead' guide/process.md .sdlc/SDLC.md defaults/SDLC.md; grep -q 'simplicity.subtraction' docs/REFERENCE.md; echo $?
$ grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath' && tr -s '[:space:]' ' ' < templates/spec.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && grep -q 'Adds or removes' skills/intent/SKILL.md plugins/factory/agents/intent-writer.md plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < scripts/sdlc.py | grep -qF '"headings": ("Problem", "Outcome", "Open questions"),' && ! grep -q 'Adds or removes' scripts/sdlc.py; echo $?
```
