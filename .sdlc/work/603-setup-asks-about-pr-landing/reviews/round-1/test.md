VERDICT: PASS

Every requirement R1–R12 has a test or check that would fail without it. The gate record is green, so I ran nothing myself.

- **R1:** `test_an_unset_land_on_github_is_a_question_for_setup` fails if the item is missing or `ok` while unset. `test_a_written_land_is_answered_either_way` and `test_a_local_tracker_gets_no_land_item` cover the written values and the other targets. `complete` is asserted false while unset and true once `land` is written.
- **R2:** `test_an_unchosen_land_keeps_the_nudge_until_setup_records` covers every case the spec lists: unset on GitHub, a written value, a non-GitHub target and a current record. It also pins that `land_unchosen` runs no subprocess.
- **R3:** the table covers each fact, bot logins and email fallback, and the `capped` flag. It also covers a missing branch (commits not read), an empty repo, unreadable facts (null with `why`) and a GET-only guard. Together they would catch a wrong or missing fact.
- **R4:** the truth table is parametrised over all 27 mixes. A separate test covers a capped count only making the result true.
- **R5:** the tests check the `facts`, `recommend` and `assumed` fields, the 90-day window in the `since` argument, and the exit code on an unmet prerequisite. They also check that nothing changed here or on the remote, and that without `--setup` the output has none of the new keys.
- **R6:** `test_pr_check_s_base_branch_the_remote_lacks` asserts the "has no main yet" and push wording, and that "behind" and `git pull` never appear.
- **R7:** `test_setup_alone_runs_pr_check_for_its_question` asserts setup's single exact rule and that `ALLOW_RULES` holds none.
- **R8–R12:** each has a section in `checks.md`. Each section is judged as a test would be: it fails if its sentence is reverted and only reads files.
  - They squeeze whitespace before matching, so a rewrap won't break them.
  - They grep fixed phrases that I confirmed are in the current `drafts.md` and `SKILL.md` diff.
  - They don't write to the tree.
  - A revert would fail them.

## Notes
- No reader of agent-written text is added, so the real-replies rule doesn't apply.
- Gate: `./check.sh --round --remote`, `Scope: round`, PASS, exit 0. The record shows no test count.
- Checks I expect to pass: *Setup asks the landing question*, *A refused pr writes nothing*, *Either answer is written*, *No bare pr-check offer* and *The docs name the landing question*.
- Well covered: the fake `gh` in `tests/conftest.py` is extended for each read the facts make, including the 404 and 409 shapes GitHub gives.
- NIT: tests/test_pull_request.py:3180: `test_pr_check_for_setup_reads_the_facts_and_recommends` rebuilds the 90-day `since` from the clock, so it could flake at a UTC midnight boundary; a frozen clock would fix that {tests S low}
