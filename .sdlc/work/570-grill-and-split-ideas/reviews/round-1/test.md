VERDICT: PASS

Every requirement R1–R14 has a test or an acceptance check that would fail without it. The gate (`./check.sh`, attempt 1) is green: `GATE: PASS`, exit 0, tree unchanged. I read its record and didn't run the suite myself.

## Notes

**Requirement to proof:**
- **R1:** the existing side-file test (`test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate`) covers `grill.md`. The check *grill.md is read only once the grilling is taken* covers the pointer and its condition in Step 1.
- **R2, R3, R4:** each has its own check in `checks.md`. They grep short phrases from Step 1 and `grill.md` after squeezing whitespace, so a rewrap doesn't break them.
- **R5:** `test_idea_grants_explore_alone` pins the exact `allowed-tools` list, so any widening fails it.
- **R6:** `test_the_grilling_writes_nothing_and_asks_no_dialog` fails on any of the five forbidden words in `grill.md`.
- **R7, R8:** their checks cover the Step 3 table row and the split prose. `test_idea_files_a_split_behind_one_question` covers `next-entry --count <n>` in `SKILL.md`.
- **R9:** `test_idea_files_a_split_behind_one_question` asserts all four questions in the WAIT section, and the new preview clause.
- **R10:** `test_a_split_s_after_line_names_a_sibling_filed_with_it` files two seeds in one `inbox-commit` and asserts:
  - one commit with the subject `File <id>, <id>`;
  - no refusals;
  - the second seed `waiting` on the first, and the first `ready`.
- **R11:** `evals/idea-grill` is in place with all seven graders, and `STOP_CASES` has the `idea-grill` entry. The regex grader matches `Grill it before filing\?`. The parametrised existing tests cover it.
- **R12, R13, R14:** checks in `checks.md` cover the description, the four docs, and the NOTICE credit. R13 also has the existing `test_feature_map.py`. `grill.md` names no outside source.

**Checks I read but didn't run:** All eight use one `sh` block and only read files, so they leave the tree unchanged. I expect each to pass against the current tree. Each greps short fragments after `tr -s` squeezes whitespace, not a multi-word line.

- **Cases:** running the `idea-grill` case is the person's job, as the spec says (Verification).

**Nit:**
- NIT: tests/test_skills.py:1425: `test_the_grilling_writes_nothing_and_asks_no_dialog` does a plain substring match on "Write". It would also fire on a harmless word like "Writes" in future prose. {tests S low}

I ran no tests myself.
