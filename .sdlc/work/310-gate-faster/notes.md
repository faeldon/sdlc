# 310 — notes

## Gate time

Measured on the build's machine on 2026-12-08, while other builds' suites ran beside it: the load
average was about 60 to 115 for the before figures and about 115 to 140 for the after ones, so
the seconds below say little either way (the after suite's sum doubled, its untouched tests
included). The git counts are exact, and the same on any machine.

Suite before: 6483.9
Suite after: 15258.4
Round before: 556
Round after: 488
Git calls before: 743
Git calls after: 352

- Suite: the sum of the junit `time` attributes from `retro.test_times`'s command (5,106 cases
  before, 5,114 after); its wall time was 467 s before, 1,037 s after.
- Round: one gate round, run through `factory.py check 310` (the builder never runs a bare
  `./check.sh`), so `SDLC_CPUS` was the slot's share, not unset: pytest's own seconds within it.
  The round's whole wall time, a wait for a busy slot included, was 837 s before and 1,766 s
  after (757 s or more of it waiting).
- Git calls: the git subprocesses the plain readings of `_three` with a passing check, driven to
  `done` (12 readings), start: `test_a_driven_train_reads_git_within_its_bound`'s count, on the
  base branch's code and on this change's. Its bound, `READING_GIT_BOUND`, is 370, under half
  of 743.
- One slow test's subprocesses, `test_failing_acceptance_checks_as_stacked_eject_only_that_change`,
  before its cut to two changes: `rev-parse` 422 → 297 and `show` 258 → 133 once
  `load_config()` read the base branch's `factory.toml` once a call.

## Tests removed

- `test_a_host_still_setting_target_stops_is_told_it_is_unread` (`test_setup_lifecycle.py`):
  `metrics.target_stops` is named nowhere in the code since its `RETIRED_KEYS` entry went (1.4.0),
  so the test pinned one unknown key, a rule `test_unknown_key_is_reported` pins in `drift` and
  `test_config_resolution.py`'s `test_an_unknown_key_or_wrong_type_is_a_warning` (the
  `unknown key commands.buld` warning) pins in the config.
- `test_check_strict_ignores_drift` (`test_setup_lifecycle.py`): renamed
  `test_vet_strict_ignores_drift`, the same body, since `check --strict` is now `vet --strict`.

## Drifted tests

Each file was read against the code it loads, every test's docstring against its body (by four
read-only agents, each finding checked against the code here before anything changed).

| File | Verdict | Tests touched |
|---|---|---|
| `test_records_ledger.py` | corrected | `test_no_writer_appends_to_an_unvouched_record`: its docstring named a landing's record too, which it never forges; narrowed to the round's, naming `test_land_verdict_stops_on_a_hand_written_record` for a landing's. |
| `test_windows.py` | corrected | `test_every_script_is_a_windows_script` now finds `.sdlc/*.py` too, and `SCRIPTS` lists `.sdlc/evidence.py`, which the retrospective runs and whose two `subprocess.run` calls named no encoding (now `encoding="utf-8"`). |
| `test_retro_hosts.py` | kept | none: `test_hosts_is_not_read_only`'s `ALLOW_RULES` line follows from its `READ_ONLY` line, a harmless second guard. |
| `test_metrics.py` | corrected | `test_landed_by_autopilot_is_its_own_value`: its last assertion compared literals; it now shows the same change landed by the person counts its ship and close and autopilot's counts neither. |
| `test_setup_lifecycle.py` | corrected, one removed | `test_a_host_still_setting_target_stops_is_told_it_is_unread` removed and `test_check_strict_ignores_drift` renamed (`## Tests removed`). |
| `test_update.py` | kept | none: `test_update_is_not_read_only`'s second line is the same harmless guard as the hosts one; `test_the_fake_claude_opens_its_files_as_utf8` checks the test's own fake on purpose (235 R13). |
| `test_archive.py` | corrected | `test_last_id_lives_in_sdlc_and_survives_deleting_work` now reads the counter after the folder goes (`next_id()` alone was answered by the open worktree); the docstrings of `test_close_writes_the_runtime_line` (a drop's line is `test_a_drop_records_the_plugin_alone`'s) and `test_close_times_a_factory_change_from_its_run_files` (`Sdlc-Runtime` comes after the lead line). |
| `test_readiness.py` | corrected | `test_the_allowlist_covers_only_subcommands_that_read`: its hand list of seven writers had gone stale; it now pins the allow rules to exactly the reading commands, and every other registered command has none. |
| `test_upstream.py` | kept | none: one overlap in `_cut_host` assertions between two tests, neither stronger. |
| `test_retro.py` | corrected | Docstrings of `test_retro_and_its_report_show_the_same_figures` (the report runs `retro.indicators`, 177 R7), `test_the_report_compares_the_ways_of_building` and `test_the_report_greys_a_thin_headline` (Speed's and the scorecard's since 184 R2); `test_the_tests_block_stays_small_however_large_the_suite` now checks its `TOP` rows; `test_retro_reads_rework_within_each_change_apart_from_follow_up_rework`'s key-exists line now checks no link is made. |

Kept, for the review to weigh: whole-output snapshots (`test_close_output_is_unchanged`) cover
what `test_a_change_without_origin_closes_without_the_trailer`, `test_a_dropped_change_records_no_lead`
and `test_a_drop_records_the_plugin_alone` pin, but a regenerated snapshot loses a named rule, so
those stay. `test_retired_keys_point_at_live_keys` loops over an empty `RETIRED_KEYS` today and
guards its next entry. `test_two_writers_at_once_leave_whole_lines` would pass without its lock on
macOS and Linux, where a small append is atomic; nothing else shows one writer waits.

## The slow train tests

- `test_an_ejection_is_recorded_and_amended_in`: its stop half moved into
  `test_a_stopped_trains_rows_name_it`, which drove the same stop train (a change never moved
  records nothing, the row's `land` and `at`); it now also asserts the rest land past the fault.
- `test_train_run_stops_at_a_kept_change_and_resumes`, `test_train_run_ejects_a_gate_fault_and_lands_the_rest`:
  two changes, the first the one at fault (a kept change in its landing round; a check that fails
  while its file exists), over a base that moved once so it is stacked; so `train --run` still
  re-stacks the second past the ejected one and lands it (round 1's review, C1 and C2).
- `test_failing_acceptance_checks_as_stacked_eject_only_that_change`: two changes; a third,
  re-stacked and landed past the ejected one, is driven by
  `test_an_ejection_is_recorded_and_amended_in` and `test_a_kept_landing_change_ejects_only_its_change`.
- `test_a_train_run_killed_at_its_gate_resumes`: two changes, enough for "no `Close` carries
  another change's folder" (the Windows test shares its body).
- `test_unchanged_checks_run_as_stacked_without_a_stop`: already two; it gains what every train
  test gains, the memo and `_ready()` making its changes in process.
- The new tests carry the file's `needs_uv` mark, which skips only where `uv` is absent: the
  gate runs under `uv`, so it drops nothing from `./check.sh`.

## Left for later

- [x] No test drives `gate --land` into a landing gate record it didn't write (`factory.py`'s
  `_unvouched_refusal()` on `land_gate_path`); only the verdict's stop on one is pinned. → seed: 2026-12-08-20
- [x] `test_windows.py`'s encoding and `shell=` scans read `subprocess.run` calls alone, never
  `Popen`; both `Popen` calls keep the rules today. → seed: 2026-12-08-21
- [x] The steps a train takes (`land`, `gate --land`, `land-verdicts`, `land --close`) still ask
  git the same questions within one call; a memo per step is a design question the spec ruled
  out here ("no step of the landing opens one"). → seed: 2026-12-08-22
