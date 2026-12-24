# Build report: 546, round 1

All 19 requirements are built and uncommitted. `HEAD` is still `48da4588`. My one full suite run had a single failure, a line over 100 characters in `skills/release/SKILL.md`. I rewrapped it and `tests/test_skills.py` now passes, but I haven't rerun the whole suite since.

## Slices

1. **The name.** `IMPACTS` is `breaking, minor, patch, none` in both scripts. `run_records.impact_now()` is the only code that reads an old `major`, at the points the spec's table names. `ship` refuses a new `major`, and sync takes the old label off.
2. **The version.** `next_version()` never returns a major. A `breaking` change makes a release due on its own.
3. **The notes.** Breaking changes come first, under a bold heading. A late breaking change joins that same group.
4. **`next_major`** is in `release --check`'s output, and `TEMPLATE_READS` and the direction template's prompt match it.
5. **The factory.** This covers the approver's line, a train already begun, the landing signal and autopilot's weight.
6. **The two nits**, R18 and R19.
7. **Docs and skills.** I wrote `checks.md` and reran `sdlc.py record`.

## Broken runs

I broke each line, saw the named test go red, and restored the file. I did the breaks and most of the edits with short exact-replacement scripts, not the Edit tool. The diff's checksum was the same before and after the proof.

- **R1:** put `major` back in the factory's `IMPACTS`, then in the feature map. `test_factory_impacts_match_sdlcs` and `test_every_fixed_term_has_an_entry` went red.
- **R2:** removed the reading in `_change_record()` and on `Sdlc-Landed`, then restored `major` in retro's two tests. `test_an_impact_major_in_history_reads_as_breaking` and `test_a_breaking_change_is_counted_as_itself` went red.
- **R3:** removed the reading for each of the four cases.
  - Approver's line and begun train: `test_an_impact_major_left_in_flight_lands_as_breaking`.
  - Saved autopilot state: `test_change_risk_weighs_pushed_and_stacked`.
  - Shipped, unclosed change: `test_a_shipped_changes_old_major_is_no_problem`.
- **R4:** disabled the refusal, then the exemption for a shipped change. `test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands` went red both times.
- **R5:** dropped the old name from the vocabulary. `test_sync_takes_off_the_impact_major_label_it_once_set` went red.
- **R6:** counted `breaking` as `patch`. `test_the_highest_impact_decides_and_none_makes_a_major` and `test_a_breaking_change_bumps_a_unit_as_a_minor` went red.
- **R7:** ignored a named major, then allowed the current version. `test_a_major_version_is_the_one_the_person_names` went red both times.
- **R8:** stopped `breaking` from being due alone, then from counting. `test_one_breaking_change_is_due_alone` and `test_a_release_is_due_at_five_minor_changes_and_not_before` went red.
- **R9:** removed the major rule, then made a `breaking` change trigger a retrospective. `test_a_major_release_alone_is_due` and `test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due` went red.
- **R10:** dropped the heading when every change is breaking. `test_the_notes_lead_with_the_breaking_changes` went red.
- **R11:** used `###` for the heading, which git strips from the tag. `test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog` went red.
- **R12:** went back to appending late lines at the end. `test_a_late_breaking_change_joins_the_breaking_ones` went red.
- **R13:** broke the prompt and unreadable-doc cases, the output, and the approval key in turn. `test_check_shows_the_next_major_release_the_direction_doc_plans` and the pull request and units tests went red. The unreadable-doc case failed on the decoding error itself, not an assertion.
- **R14:** removed the `TEMPLATE_READS` entry. `test_an_override_direction_without_next_major_release_is_breaking` went red, on finding no drift entry to unpack.
- **R15:** broke the signal, the approver's pattern and the `--impact` check. `test_a_changed_impact_never_clears_a_batch`, `test_every_signal_has_a_kind` and `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values` went red.
- **R16, R17:** proved by the two `checks.md` sections, so no broken run. The drift part of R16 is in `tests/test_defaults.py`.
- **R18:** removed the wrapped-line rule. `test_a_wrapped_line_opening_with_an_id_is_its_items_own_text` went red in all three shapes.
- **R19:** counted only open changes, then dropped ones too. `test_the_bug_count_leaves_out_what_a_shipped_change_fixes` went red both times.

## Worth checking in review

- **R18 is slightly narrower than the Design's wording.** The new rule only decides whether a list is plain-numbered, as the factory's `_plain_section()` does. A mixed list that still holds a real `R<n>` item is read as before, so its counts don't change.
- **Two doc additions the spec didn't name.** REFERENCE.md says a `direction.md` override must keep the `## Next major release` heading. CONTRIBUTING.md says the tracker's vocabulary includes an impact's old name.
- **Rollback needs care.** A change shipped as `breaking` would block the next release under the old script. `plan.md` says what to do first.

`plan.md` was written before the code. I then updated it with the final function names, the CONTRIBUTING.md edit and the R18 note. There is no `notes.md`, because nothing was left over.

## Named tests

- Release, units, pull request, metrics, bugs, setup and feature map files: 698 passed.
- Skills, defaults, modules, nothing-local, factory docs and prompts files: 1086 passed.
- Impact-related tests in the land, train, autopilot, archive, sdlc and retro files: 40 passed.

## Evidence

```
$ uv run --group dev pytest -q tests/test_release.py tests/test_release_units.py tests/test_release_pull_request.py tests/test_metrics.py tests/test_bugs.py tests/test_setup_lifecycle.py tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_archive.py tests/test_sdlc.py tests/test_retro.py -k "impact or breaking or major or change_risk or every_signal or land_shown or shipped_changes_old or due or work_mix"
$ uv run --quiet --script scripts/sdlc.py accept 546
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ ! git grep -nE "major. ?[|,] ?.?minor|impact: major\|" -- README.md docs guide skills plugins/factory scripts templates
```
