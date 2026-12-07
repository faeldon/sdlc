VERDICT: PASS

The change does what the spec says on the rebased build, and I found nothing to change.

**Hand-written spec, in a scratch repo (`new`, `mark-spec`, edit the spec, `ship`, `close`, `retro`):**
- `mark-spec` wrote a `spec_hash:` equal to `git hash-object spec.md` and left `id: 001` as it was.
- It refused a scaffold spec and a run from the base branch.
- After one requirement was reworded, the `Close` commit read `Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2`.
- The bug the change fixed read `shipped` under its milestone, with the change and its date.
- `retro`'s `spec` figures counted that change as drifted after the yes.

**`retro` on a scratch clone of this repo at the base commit, using the change's script:**
- *Autonomy* has the autopilot line, `0 of 0 (rate —)`.
- The approver's `overturned` figure is still unmeasured.
- Of the config keys, 18 read `every run`, 24 `branch`, and 5 have no `read_on`.
- The report's surface line gives the 18 and 24.

D1 is answered (fall back whenever there is no spec-writer), and the diff does that in `with_hand_spec()`. Its tests for a factory-built hand spec and a spec-writer's spec pass.

## Notes

- There is no `checks.md` in this change folder, so there are no acceptance checks to predict.
- The gate record `build/land-1.gate.md` is green for this build (`./check.sh`, exit 0). I did not run the suite again, only the named tests below.
- In the scratch clone I removed the `[retro]` host commands and set `archive.target` to `none`, so `retro` ran no host command and reached no tracker.
- This repo's history gave no autopilot calls in the window, so a non-zero overturn rate is covered only by the named tests.
- The spec's example (2026-11-20-27 fixed by 198) did not appear, because its milestone is not among the open ones. The scratch repo covers that path.
- `/sdlc:spec` itself and its paid `run-cases` case were not run; they are the person's to run.

## Evidence

$ bash <tmp>/tmp.Z6VLf4Vn8X/e2e.sh "$PWD"
$ bash <tmp>/tmp.Z6VLf4Vn8X/retro.sh "$PWD"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_a_bug_a_change_fixed_reads_shipped_under_its_milestone tests/test_retro.py::test_a_titled_group_ref_is_not_matched_by_a_fix_id tests/test_retro.py::test_a_milestone_whose_bug_was_fixed_follows_through_as_done tests/test_retro.py::test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line tests/test_retro.py::test_retro_autonomy_counts_autopilot_overturns tests/test_retro.py::test_autonomy_text_names_autopilot_overturns tests/test_retro.py::test_retro_says_what_autonomy_cannot_count tests/test_modules.py::test_autopilot_note_line_copy_matches tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads tests/test_surface.py::test_surface_keys_say_when_they_are_read tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_sdlc.py::test_mark_spec_refuses_and_writes_nothing tests/test_skills.py::test_spec_marks_the_spec_after_its_wait
