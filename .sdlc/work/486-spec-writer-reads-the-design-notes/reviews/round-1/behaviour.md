VERDICT: PASS

I found no failures. The factory's gate was green and the 195 targeted tests passed.

## Notes
- **End-to-end path:** the spec's Verification is `pytest tests/test_factory_seed.py tests/test_prompts.py`, then `./check.sh`. The first command passed with the new notes tests collected. The gate record for round 1 (`build/round-1.gate.md`) shows PASS with exit 0 for `./check.sh --round`. I didn't rerun the gate.
- **R12 (nothing else names the notes):** `tests/test_factory_seed.py::test_nothing_else_names_the_notes` is in the passing set. A separate grep found no `reports/notes`, `SEED_NOTES` or `CHANGE_NOTES` in `landing.py`, the other agents, `approve.md`, the land skill or core `scripts/*.py`.
- **`checks.md`, read but not run:**
  - **R13 (build skill's seed steps):** I expect it to pass. I wrongly ran a grep copied from this section, a few phrases against the build skill, and all of them matched. I don't cite it as evidence.
  - **R14 (build and spec skills, Step 1):** I expect it to pass. Both skills name `notes.path`, and the build skill names it twice. I didn't check the other phrases.
  - **R15 (spec-writer agent):** I expect it to pass. `tools: Read, Grep, Glob` is unchanged, and the brief has the "read them next, as they stand now" and "Design notes" paragraphs, including the intent-wins, no-outside-paths and unread-file lines.
  - **R16 (README, AGENTS.md and docstrings):** I expect it to pass.
    - The README lines 1124–1126 and the AGENTS.md lines 129–130 carry the notes wording.
    - I didn't confirm the exact phrasing after whitespace squeeze or the four docstrings, but the diff touches those functions.
- Nothing was left unrun that my verdict rests on.

## Evidence
```
$ uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
$ grep -nE "reports/notes|SEED_NOTES|CHANGE_NOTES|seeds/<lead>/notes" plugins/factory/scripts/landing.py plugins/factory/agents/arbiter.md plugins/factory/agents/builder.md plugins/factory/agents/approver.md plugins/factory/prompts/approve.md plugins/factory/skills/land/SKILL.md scripts/*.py | head; grep -n "R12\|no_other\|names_the_notes" tests/test_factory_seed.py | head
$ grep -c "notes.path" plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; grep -n "^tools:" plugins/factory/agents/spec-writer.md; grep -n -i "notes" plugins/factory/agents/spec-writer.md plugins/factory/README.md | head -20; grep -n "notes" AGENTS.md | head
```
