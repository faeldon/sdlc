VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~1934: the `repeats` description leaves out `.sdlc/setup.json` and the register only through the `_is_record` and register skips. I couldn't confirm in the time I had that `.sdlc/setup.json` is skipped by name, so the doc's claim depends on `_is_record`. {docs S low}
- Done well:
  - The new REFERENCE paragraphs name the optional `## Adds or removes` prompt and its backward compatibility. They also give the `simplicity.subtraction` figures, with thresholds that match `REPEAT_LEAST`, `REPEAT_DAYS`, `REPEAT_CROWD_FROM` and `REPEAT_CROWD` in `retro.py`.
  - FEATURES.md, `guide/process.md`, the retro skill, the intent skill, the factory agents and the build skill all agree with the template.
  - The "what a change could remove instead" section in the guide is stated once and pointed to from REFERENCE.
- I found no stale lines. AGENTS.md, README.md and CONTRIBUTING.md need no change: nothing there lists the intent sections or the retro figures this diff touches.
- Read: the change's `intent.md` (first 40 lines), the whole diff for docs, guide, templates, skills, factory agents, `indicators.py` and the `retro.py` additions, plus `_subtraction()` in `retro.py`. I ran `grep` for intent-section lists across the docs and found none.
- I ran no gate and no tests.
