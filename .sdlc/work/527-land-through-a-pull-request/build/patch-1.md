R1 is done: `plugins/factory/skills/land/SKILL.md` went from 32,916 to 32,724 bytes here. That makes it 32,896 once stacked on 529, which leaves 104 bytes under the 33,000 budget.

The stacked size is worked out, not measured: your 33,088 less the 192 bytes saved. The main checkout already holds 529, and the trim applies cleanly to its copy of the file.

## What was trimmed
All six cuts remove repetition or explanation, and no rule was dropped:

- **Step 0, `sdlc-path` refusal:** "is a stop: say it, and stop" is now "is a stop: say it".
- **Step 0, instructions:** a line that should stop a run "does it through a hold". The tail "never through the ledger itself" repeated "It records and never acts" just before it.
- **Step 0, `orienting.md`:** still read at the first landing, and the factory's hook prints it after a context summary. "So no `Read` is needed then" is gone.
- **Step 3, `commit`:** nits to file carry "the same lines" as the approver's nit, instead of listing all five again. The person's impact, else the approver's, is said once.
- **Step 3, records ledger:** it still says what the ledger protects against and what it doesn't. The aside about where those tools work is gone.
- **Step 4:** "or the person approved it" is now "or the person did".

I left alone the lines 529 changed and the ones this change added. This was the only file I edited outside the change folder's own records, and I ran no git command.

## Tests
- **Skill rules, budget and land-skill tests:** 575 passed.
- **Factory docs, feature map and the other tests that read this skill:** 63 passed.
- **Size:** the file is under 32,912 bytes, the most it can be here and still fit once stacked.

I didn't run the full suite, since the change is wording in one skill file. The existing budget test covers R1, so I added no test and did no broken run.

There is no `- BUILT:` line, because R1 is your direction and not a numbered decision. I raised no new decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_holding.py::test_the_land_skill_reports_released_holds tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed
$ test "$(wc -c < plugins/factory/skills/land/SKILL.md)" -le 32912
$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_factory_loop.py::test_the_person_line_is_documented tests/test_holding.py -k "docs or map or documented or skill"
```
