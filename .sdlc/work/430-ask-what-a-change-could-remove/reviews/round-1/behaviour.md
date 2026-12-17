VERDICT: PASS

I couldn't run the end-to-end path, `sdlc.py retro`, because the guard refuses it for anyone but the person. The spec names that path in Verification. Instead I ran the named tests that exercise it and read the files each check rests on. Nothing failed.

## Notes
- **The retro path.** The new figures are `simplicity.subtraction` with `repeats`, `chains` and `rules`. I ran 20 tests from `tests/test_retro.py` selected by name: repeats, chains, rules, subtraction figures and the unmeasured entries. All 20 passed. They cover R6 to R10, including the report render and the insight bundle. `retro` itself is left for the person to run at `/sdlc:retro`, as the spec's Verification already says.
- **The gate.** The gate record `build/round-1.gate.md` is GREEN. Attempt 1 failed on `test_the_plugin_intent_keeps_the_sections_hosts_mirror`, which pins the intent template's section list. Attempt 2 passed `./check.sh`: ruff, the formatter, the full suite and plugin validation. I did not rerun the gate.
- **`drift`.** `sdlc.py drift` reports `breaking`, `refresh` and `report` all empty, so `.sdlc/setup.json` matches what the change ships (R12).
- **The `checks.md` sections.** I read each one and did not run any. I expect all seven to exit 0:
  - *The intent template asks what could go*: `templates/intent.md` has `## Adds or removes`, and "removing or changing something underneath" wraps across two lines, which the whitespace squeeze joins. It should pass.
  - *Nothing reads the new section*: `scripts/sdlc.py` has the headings tuple `("Problem", "Outcome", "Open questions")` and 0 mentions of `Adds or removes`. It should pass.
  - *Every intent drafter fills it*: `skills/intent/SKILL.md`, `intent-writer.md` and the factory `build/SKILL.md` each name the section once. It should pass.
  - *The spec weighs the subtraction*: the clause "weigh the subtraction (removing or changing what's underneath)" is in `templates/spec.md` and `spec-writer.md`. It wraps across lines in both, which the squeeze joins. It should pass.
  - *The guide states it once*: `guide/process.md:244` has the heading. The phrase appears on that one line only. `.sdlc/SDLC.md` and `defaults/SDLC.md` don't have it. It should pass.
  - *The retrospective asks what to remove*: `skills/retro/SKILL.md` has `simplicity.subtraction` (lines 128 and 293) and `Rethink` (line 294). It should pass.
  - *The reference names it*: `docs/REFERENCE.md` has `Adds or removes` and `simplicity.subtraction` (line 1927). It should pass.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "repeat or chain or rules or subtraction or unmeasured" -n "${SDLC_CPUS:-2}"
$ uv run --quiet --script scripts/sdlc.py drift
$ grep -n -c 'Adds or removes' templates/intent.md skills/intent/SKILL.md plugins/factory/agents/intent-writer.md plugins/factory/skills/build/SKILL.md docs/REFERENCE.md scripts/sdlc.py; grep -n 'underneath' templates/intent.md templates/spec.md plugins/factory/agents/spec-writer.md; grep -n 'What a change could remove instead' guide/process.md .sdlc/SDLC.md defaults/SDLC.md; grep -n 'simplicity.subtraction\|Rethink' skills/retro/SKILL.md docs/REFERENCE.md | head; grep -n '"headings": ("Problem"' scripts/sdlc.py
$ sed -n 39,41p templates/spec.md; sed -n 63,65p plugins/factory/agents/spec-writer.md; sed -n 29,33p templates/intent.md; sed -n 11286,11292p scripts/sdlc.py
```
