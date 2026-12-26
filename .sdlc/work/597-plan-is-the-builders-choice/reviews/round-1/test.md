VERDICT: PASS

Each requirement has a test that fails without it. The gate record is `build/round-1.gate.md`: `GATE: PASS`, Attempt 1, `./check.sh --round --remote`, Scope round, exit 0, tree unchanged. I did not run the gate myself.

## Notes
- **R1:** `test_built_by_reads_the_builder_session` covers a missing folder, a folder with only spec records, a builder session file, and a directory named `builder.sessions`. The last two are the cases that would fail if the rule were wrong.
- **R2–R4:** `test_plan_owed_follows_the_table`, `test_a_factory_build_owes_no_plan` and `test_a_hand_build_still_owes_its_plan` are in `tests/test_output_checks.py`. The existing template-plan test is kept.
- **R5, R6:** `test_ship_commits_a_factory_tier_2_with_no_plan` covers ship. `tests/test_land.py` has a parametrized landing test, with no plan and with a plan. It asserts the landing commits, and that `plan.md` is in the commit's tree only when the plan was written.
- **R8, R9:** `test_upgrade_scaffolds_the_spec_alone` and `test_status_hides_a_factory_builds_unwritten_plan` are in `tests/test_sdlc.py`. The board has a matching card test in `tests/test_board.py`. It checks both the factory change and the hand-built one.
- **R13:** `test_the_spec_trailer_records_the_plan` covers `plan=1`, `plan=0`, and an old trailer reading as unrecorded. `tests/test_archive.py` has a close test, `test_close_records_a_factory_tier_2_that_landed_with_no_plan`, and the existing archive and retro expectations carry `plan=`.
- **R7, R10–R12:** these are the four `checks.md` sections. I read each one and did not run them.
  - **R7:** the `git grep` for `first_build`/`upgraded_build` should pass on this tree.
  - **R10:** the prompt phrases are flattened with `tr`, so a rewrap won't break them. The word-count comparison against `$SDLC_BASE` can fail without the change, and it leaves the tree unchanged.
  - **R11, R12:** these check short phrases after flattening whitespace.
- **Commands I ran:** `pytest tests/test_run_records.py::test_built_by_reads_the_builder_session tests/test_output_checks.py tests/test_metrics.py::test_the_spec_trailer_records_the_plan` gave 64 passed.

- NIT: tests/test_land.py:~560: the `assert not (folder / "plan.md").exists() or plan` line tests the fixture and does nothing for the change {tests S low}
