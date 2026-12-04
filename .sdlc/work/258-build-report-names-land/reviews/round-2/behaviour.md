VERDICT: PASS

The build skill now sends a factory change to `/sdlc-factory:land NNN`, as the Approach says, and the new test passes. I found nothing to change.

- **Overview (SKILL.md lines 48–54):** it says the change is "ready to land". It names `/sdlc-factory:land NNN` from the main checkout. `/sdlc:ship` appears only for a change land refuses, the case with no `- RECOVER:` line.
- **Decisions paragraph (line 67):** it now reads "The landing's question shows them all", and the `/sdlc-factory:decide` text is unchanged.
- **Step 4 (lines 532–550):** the heading is "Report it ready to land". The report says `NNN-slug is ready to land (READY|ESCALATE)`. It names land as the next step, an ESCALATE included, and ship only for what land refuses.
- **"What's ready" paragraph (lines 561–564):** land is the batch path. Ship by hand is only for the changes land refuses, not an equal option.
- **Untouched mentions:** the other mentions of ship (lines 161, 234, 481, 568–569) stay as the Approach says. One of them is a loose end: the skill's frontmatter description (line 3) still says "ready for the person to ship". The Approach doesn't list it, so I did not raise it.
- **README change:** the plugin README's "ready to ship" lines became "ready to land", which matches the skill.
- **Test:** `test_the_build_report_names_land_before_ship` passes.

The `grep` for "ready to ship" or "ready to land" returned only lines I judge fine:
- the decide skill (line 45) uses the phrase in passing;
- land's description (line 3) and `factory.py` (lines 6713 and 6723) are the factory's own wording, which the Approach leaves alone;
- build's SKILL.md has only the new "ready to land" lines.

## Notes

- **Gate record:** `build/round-2.gate.md` reads `GATE: PASS`, `./check.sh`, exit 0. I did not run the whole suite myself.
- **`checks.md`:** there is none in this change's folder (`cat` returned "No such file or directory"), so there are no acceptance checks to read.
- **End-to-end path:** the Approach names no command a person would run. The closest check is the new test, which reads Step 4 and the overview and asserts land comes before any `/sdlc:ship`. It passed.

## Evidence

$ grep -n "ready to ship\|ready to land" plugins/factory/scripts/factory.py plugins/factory/skills/build/SKILL.md plugins/factory/skills/decide/SKILL.md plugins/factory/skills/land/SKILL.md
$ cat .sdlc/work/258-build-report-names-land/build/round-2.gate.md
$ cat .sdlc/work/258-build-report-names-land/checks.md
$ git status --short
$ grep -n "sdlc:ship\|sdlc-factory:land" plugins/factory/skills/build/SKILL.md
$ uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q
$ git diff plugins/factory/README.md
