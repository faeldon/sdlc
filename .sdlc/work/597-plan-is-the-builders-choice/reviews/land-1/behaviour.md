VERDICT: PASS

## Notes

All four checks in `checks.md` should pass. I read them and didn't run them.

- **The plan's build-time exceptions are gone:** I expect it to pass. `git grep -e first_build -e upgraded_build -- scripts plugins` finds nothing in the current tree, so `!` gives exit 0.
- **The builder's plan is its choice:** I expect it to pass. The diff rewrites `builder.md`'s *First:* section, and the landing's `accept` record shows this check passing as stacked (attempt 3).
- **Agents read plan.md as optional:** I expect it to pass. The agent prompts, `prompts/build.md` and `factory.py` are changed as the check's greps require, and the same record shows it passing.
- **The docs say the plan is the factory builder's choice:** I expect it to pass. The change edits all the named docs (AGENTS.md, REFERENCE, process guide, factory README, build SKILL, status SKILL, FEATURES), and the record shows it passing.

The spec names no separate end-to-end command, so I ran the closest path, the change's own tests for that path. I could run no check that the `accept` record doesn't already hold.

## Evidence

I read the diff of `scripts/run_records.py`:

- `first_build()` and `upgraded_build()` are gone. In their place, `built_by(folder)` returns `"factory"` once `runs/builder.sessions` is a file, and `"hand"` otherwise.
- `plan_owed()` combines the stage guard `STAGE_LIFECYCLE["owes_plan"]` with the new `owes_plan_by = ("hand",)`. The rule is declared once, in the table, as the intent requires.

The round gate record, `build/round-1.gate.md`, is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't rerun the gate.

I then ran these test files, with one worker (`SDLC_CPUS=1`):

- `tests/test_output_checks.py`
- `tests/test_run_records.py`
- `tests/test_stage_lifecycle.py`

All 124 tests passed. They include the new tests that pin both paths:

- `test_a_factory_build_owes_no_plan`: a factory Tier 2 with no plan or a scaffolded one passes.
- `test_a_hand_build_still_owes_its_plan`: a hand-built Tier 2 with no plan is still refused.
- `test_plan_owed_follows_the_table`
- `test_ship_commits_a_factory_tier_2_with_no_plan`: ship commits a factory Tier 2 with no plan.

That matches the Outcome: a factory-built Tier 2 needs no `plan.md`, and a hand-built one still owes it. I found no failure and nothing preexisting.
