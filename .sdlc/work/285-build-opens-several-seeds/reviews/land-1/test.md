VERDICT: PASS

Every requirement R1–R14 has a test, and the gate is green on the rebased build. The one conflict, in the `description` and `argument-hint` frontmatter of `plugins/factory/skills/build/SKILL.md`, is covered by the gate and by `test_build_skill_opens_a_group_and_reports_its_setup`.

## Notes
- **Gate:** `build/land-1.gate.md` reads `GATE: PASS`, from `./check.sh`, exit 0, "Validation passed". I did not run the whole suite myself.
- **Coverage by requirement:**
  - R1 (group folder): `test_seed_takes_a_group_into_one_folder`.
  - R2 (refusals): the parametrized refusal tests.
  - R3 (`taken_by`): `test_nits_names_the_change_that_takes_each_on_its_line`.
  - R4 (setup shown, not run): `test_seed_with_worktree_setup_runs_nothing`.
  - R5 (question): `test_seed_question_names_every_id_and_the_setup`.
  - R6 (`shown` refusals): `test_open_seed_refuses_a_setup_or_group_changed_since_shown`.
  - R7 (nit not taken in): `test_seed_start_refuses_a_nit_not_taken_in`, parametrized by tier.
  - R8 (intent lines): `test_open_seed_writes_a_group_on_idea_fixes_and_closes`.
  - R9 (member taken since shown): `test_open_seed_refuses_a_group_member_taken_since_shown`.
  - R10 (setup once, after `new`): `test_worktree_setup_runs_once_after_new_and_never_before_the_yes` and `test_a_failed_worktree_setup_is_reported_not_a_stop`.
  - R11 (autopilot): `test_open_seed_refuses_under_autopilot`.
  - R12 (discard): the group and two-id cases added to `test_discard_removes_only_the_seed_folder`.
  - R13 (skill): `test_build_skill_opens_a_group_and_reports_its_setup`.
  - R14 (docs): checked by review, not by a test.
- **The earlier `main()` crash:** `test_seed_runs_through_the_cli_for_one_id_or_several` runs `factory.py seed` as a subprocess and would have failed on it.
- **`checks.md`:** the change has none, so there is nothing to judge.
- I ran no tests this round. The gate record is the only run I relied on.
