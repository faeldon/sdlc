DECISION: READY

**Why:** The skill is 33,332 bytes, down from 48,282, and the intent asked for at least 11,000 fewer. The three reviewers all passed it. `scripts` and `templates` are unchanged, so `sdlc.py retro` prints what it printed before. Steps 4 to 7 are byte-identical to the base. The gate passed on its first attempt. The rules the intent named are each said once, and two new tests pin that. I read the reviews, the builder's report and the gate record. I did not read the diff or the evidence record.

**Open items:**
- None. The code reviewer's wrap-width nit and the docs reviewer's long-paragraph nit are both recorded in `findings.md` as minor.

**Decisions to confirm:**
- None. `decisions.md` has no open lines.

- SHOWN: The skill's Step 0 now points to `docs/REFERENCE.md`, *Retrospectives*, for field meanings, so several cut facts live only there. The builder added them in REFERENCE.md in its own words. The docs reviewer read that diff but did not check it against the real `retro` output.
- SHOWN: The code reviewer did not check the `by_way` and `harness` rules in the skill by grep. The builder's new `test_retro_s_readings_are_each_said_once` pins the `$0` rule, so it is covered.
- SHOWN: The budget is 33,500 bytes, which is the size rounded up to the next 500 and under the 37,500 ceiling. It leaves about 170 bytes of headroom.

**For the person at ship:** Look first at the Step 0 diff in `skills/retro/SKILL.md`, then at the matching additions in `docs/REFERENCE.md` (around line 2974). No published interface changes. The WAIT, `allowed-tools` and the output's shape are untouched.

- IMPACT: none — only skill prose shrank and tests and docs were added. Nothing anyone receives changed.

- UNDONE: `tests/static_gate.py`'s `STATIC` holds every skill's budget test but the survey's (`test_survey_s_skill_stays_under_its_budget`), though CONTRIBUTING.md says it runs "the skills' budgets". 818 added retro's; the survey's is left as it was. → nit: tests/static_gate.py: add the survey skill's budget test to `STATIC` {tests S med}
