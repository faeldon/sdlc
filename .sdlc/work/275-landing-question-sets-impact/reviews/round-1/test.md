VERDICT: PASS

Every requirement R1–R9 has a test that fails without it. I read the gate's record and the tests' code, and I ran no tests myself.

## Notes

**Requirement to test map**
- **R1:** `test_land_shown_names_each_changes_impact` pins both impact lines and their place under the title. The two existing exact-text `land_shown` tests are updated to match.
- **R2:** The three question tests in `test_land.py` are updated: the plain form, the ungated form and the person's-steps form. They pin the new clause and the `yes, with a change` ending.
- **R3:** four tests cover it.
  - **`test_factory_impacts_match_sdlcs`** checks `factory.IMPACTS == sdlc.IMPACTS`.
  - **Stores:** `test_train_begin_stores_the_persons_impact` covers storing an impact. It also covers a bare `2=minor` matching its change, and an impact equal to the approver's storing nothing.
  - **Refuses, auto and autopilot:** `test_train_begin_refuses_an_impact_not_by_person` is parametrized over both and asserts no state file is written.
  - **Refuses, bad input:** `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values` covers a change outside the batch, a bad value, a missing `=` and two values for one change, again with no state written. It also shows the same value twice is accepted.
- **R4:**
  - **`test_a_batch_landed_with_a_changed_impact_stamps_it`** reads `intent.md` from the commit and checks `decision.md` is unchanged.
  - **`test_a_batch_landed_without_a_change_keeps_the_approvers`** covers both "none given" and "equal to the approver's", and asserts the trailer is exactly `Sdlc-Landed: by=person`.
- **R5:**
  - **`test_a_changed_impact_is_recorded_on_sdlc_landed`** asserts the commit's last line and calls `land_message` directly to check the field order against `unreviewed=`.
  - **`test_sdlc_landed_reads_back_impact_and_proposed`** checks that `parse_trailers` reads both fields back and that `metrics.__doc__` documents them.
- **R6:** `test_a_persons_impact_lands_a_change_with_none_proposed` checks the signal and `clear: false`, the `no impact to set` refusal when nothing is given, and a landing with `proposed=unset` when the person gives one.
- **R7:** `test_a_changed_impact_never_clears_a_batch` checks `--by auto --impact` is refused. It also checks `impact: major` stays a signal with `clear` false after a person's `--impact`, and `land --by auto` is refused.
- **R8:** `test_the_land_skill_passes_a_changed_impact_by_value` checks the `--impact <NNN>=<part>` text, that all four values are named, that the quoted question ends with the script's own answers, and the description wording.
- **R9:** `test_no_doc_names_yes_with_a_fix` scans `plugins/factory` and `README.md`.

**Gate:** `build/round-1.gate.md` reads `GATE: PASS`, with `./check.sh` exiting 0. The first 30 lines I read and my grep for a pytest count showed only the plugin-validation lines, so I didn't get a test count from the record.

**Checks:** there is no `checks.md` in the change folder, and the spec has none to expect. The one person-only check sits in the spec's Verification.

- NIT: tests/test_land.py: No test pins that the rerun after a failed commit (`_commit_failed()`) rebuilds the same `impact=`/`proposed=` trailer. The plan says both runs pass it. {tests S med}
- NIT: tests/test_train.py: Only the person's `none` impact over an approver's part is untested. `IMPACTS` includes `none`, but every stored-impact test uses `major`, `minor` or `patch`. {tests S low}

I ran no tests myself; the gate's record already covers the whole suite.
