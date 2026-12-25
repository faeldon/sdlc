VERDICT: PASS

## Notes
- NIT: skills/idea/SKILL.md:194: the split paragraph says to "take the ids again for the new count, which spends none". It's unclear whether that means calling `next-entry` again. Say outright that `next-entry` spends no ids, since only `inbox-commit` claims them. {docs S low}
- Every requirement I checked has code and a test that would fail without it. That covers R1 to R14, apart from the `checks.md` prose checks, which I didn't run.
  - R5 is pinned exactly by `test_idea_grants_explore_alone`.
  - R6 is pinned by `test_the_grilling_writes_nothing_and_asks_no_dialog`.
  - R8 and R9 are pinned by `test_idea_files_a_split_behind_one_question`, which asserts all four questions word for word.
  - R10 is pinned by `test_a_split_s_after_line_names_a_sibling_filed_with_it`. It checks one `File <id>, <id>` commit and the second seed as `waiting` on the first.
  - R11 has the new case in `evals/idea-grill/` plus the `STOP_CASES` entry.
- Done well: the work is skill prose only and reuses `next-entry --count` and `inbox-commit --notes`. The grilling sits in a side file read only after the offer is taken. The notes keep three kinds of line apart: decided by the person, looked up, and still open. `NOTICE` credits the method and says no text was used.
- The gate record (`build/round-1.gate.md`) is `GATE: PASS` on `./check.sh`. I ran no tests myself.
