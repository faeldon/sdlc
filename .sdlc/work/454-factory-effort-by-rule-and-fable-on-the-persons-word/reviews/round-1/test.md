VERDICT: PASS

No CHANGE findings. Every R1–R15 requirement has a test or a check that would fail without it.

## Notes

**Requirement map** (I read these tests and did not run them; the gate's record covers the run):
- R1 and R2: `test_effort_is_the_base_branchs_and_checked` and `test_effort_defaults_put_depth_where_misses_cost_and_never_max`.
  - R1's test covers a bad value, an unknown key, and a change's own `[effort]` table (ignored, with the base-branch warning).
  - R2's test asserts every default and that none is `max`.
- R3: `test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort` has the five parametrized cases, which build a real tree with tracked sensitive paths. It also checks Fable, the other roles and the security role.
- R4: `test_every_session_the_factory_starts_gets_its_effort` reads the fake `claude`'s argv, including a role set to `default`. The other session starts have their own tests:
  - the resolver, in `test_train.py`;
  - the seed spec-writer, in `test_factory_seed.py`;
  - autopilot's two roles, in `test_autopilots_sessions_get_their_effort`.
- R5: `test_a_resumed_session_keeps_its_model_and_effort` covers the vouched row, a changed `[models]` and `[effort]`, an edited row, and a refusal to append to an unvouched file. `test_a_landing_fix_resumes_the_builder_as_it_started` covers `land-fix`.
- R6: `test_each_cost_row_names_its_effort_and_whose_model` covers a null effort and `person`.
- R7: `test_child_env_disables_workflows_and_drops_the_persons_effort`.
- R8: `test_start_with_model_fable_names_it_and_refuses_a_resumed_builder` covers the fable object, both depths, `--for spec`, a resumed stage, autopilot, and that nothing is written.
- R9: the two tests in `test_factory_depth.py` cover the preview line, the `Fable:` line, the question clause in the change and seed forms, and the no-Fable case.
- R10: `test_a_restart_recommends_fable_only_for_its_reasons` runs over all five reasons plus none, checks the answer order, and checks that a `[models]` Fable hides the offer.
- R11: `test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder`. It covers an agent session, autopilot, a resumed builder, a repeated run, and an unvouched line. It also covers the plain-`yes` restart after a Fable run, which builds on `opus`.
- R12: `test_an_approving_hold_on_fable_releases_its_run` covers a changed digest, the refusal before `fable`, and the release with no question.
- R13: `test_autopilot_never_runs_fable` covers `begin_refusals` and the `agent` backstop. It asserts `_claude` was never called and no start row was written.
- R14 and R15: the two `checks.md` sections.

**The gate:** `build/round-1.gate.md` is `GATE: PASS`, `./check.sh --round`, exit 0, scope round. I ran no test myself and did not run the checks.

**`checks.md` (not run, by rule):**
- `## The build skill takes --model fable and records it after the yes`: each grep targets text this change adds, so it would fail on a revert. The multi-word phrases are matched after `tr -s '[:space:]' ' '` joins and squeezes the lines, so a rewrap won't break them. The rest are short tokens. I expect it to exit 0.
- `## The docs name effort and Fable`: it follows the same pattern, with short greps and squeezed prose. I expect it to exit 0.

The reader-of-agent-text rule doesn't apply here. The new readers, `session_start()` and `fable_recorded()`, read script-written records that `vouched()` guards. They don't read agent prose.

- NIT: tests/test_autopilot.py:1963: `test_autopilot_never_runs_fable` only exercises a new `review` session. The spec's "start or resume" resume path has no assertion. {tests S low}
- NIT: tests/test_factory_agent.py:300: `test_a_resumed_session_keeps_its_model_and_effort` bundles four scenarios in one test (resume, edited row, unvouched refusal). A failure in a later one is harder to read. {tests S low}
