# Notes

## Can it fail

Each of R1 to R12's tests, the line of code it protects, the mutation tried (made with Edit, the
one test run by name, then the line put back with Edit and the test run green again), and what
the test did.

| Req | Test | Line it protects | Mutation | Result |
| --- | --- | --- | --- | --- |
| R1 | `test_a_call_kept_whole_names_why` | `evidence.py` `_split()`: `cut(i, "\|\|" …, 2 if ahead == "\|" else 1)` | the `\|\|` cut's width made 1 | failed: `a && b \|\| c` split as `\| c` |
| R2 | `test_this_machine_reads_without_an_error` | `factory.py` `MACOS_PRESSURE` | the sysctl name misspelt (`…_levels`) | failed: the reading was None |
| R3 | `test_check_sh_takes_the_share` (deleted) | `check.sh`'s pytest line | on a scratch copy: `-n "${SDLC_CPUS:-auto}"` made `-n auto`; `--round` given always; `--dist worksteal` dropped | covered by R13: `test_check_gives_pytest_the_share`, `test_check_runs_every_step_in_order`, `test_check_round_reaches_pytest_alone` failed |
| R4 | `test_a_hook_written_into_a_new_repo_runs` | its `skipif(sys.platform == "win32")` and plain assert | the skip deleted | `test_the_hook_test_skips_on_windows_and_asserts_plainly` failed |
| R5 | `test_a_board_that_wont_reload_says_so_on_the_page` | `board.html` `statusLine()`: `` `stale · ${st.reload_error}` `` | `stale` made `live` | failed on the stale state's text |
| R6 | `test_the_column_rule_is_sdlcs_alone` (last assert deleted) | `board.py`: `entry["column"] = sdlc.column(entry)` | a factory card's column forced to `building` | covered: `test_status_places_each_change_under_its_board_column` failed |
| R7 | `test_the_hand_gate_admits_by_fixed_weight_alone` | `sdlc.py` `_hand_slot()`: `need = machine["gate_weight"]` | `need = 1` | failed: the gate passed on the two free slots |
| R8 | `test_gate_refuses_and_writes_nothing` | `sdlc.py` `cmd_gate()`: the factory-run refusal returns before the check runs | the check run, then the refusal returned (exit 1, its text printed) | failed: "the check ran" (the old test, asserting the exit alone, passed this) |
| R9 | `test_the_board_counts_holds_by_admission` | `board.html` `machineLine()`: the meter's `slots by measured fit ${by.fit}, by fixed weight ${by.weight}` | `by.fit` and `by.weight` swapped | failed (the old fragment check passed it) |
| R9 | `test_the_machine_doc_quotes_the_strip_as_the_board_builds_it` (the board half of `test_the_machine_doc_quotes_what_the_code_prints`) | `board.html` `gateQueue()`: the ` · ` after the kind | the separator made a space | failed on `1. 003 gate · memory pressure · waited 2m` (the old fragment check passed it) |
| R10 | `test_a_round_attempt_records_its_tree_and_changed_paths` | `factory.py` `worktree_tree()`: `["add", "-A"]` | `["add", "-u"]`, untracked work left out | failed: the tree listed `README.md` alone |
| R11 | `test_both_take_holds_write_a_pid_token` | `sdlc.py` `_take_hold()`: `token = f"{os.getpid()}-…"` | `os.getppid()` | failed: the token's pid was the parent's |
| R12 | `test_ship_args_and_the_fix_share_one_untracked_list` | `landing.py` `_ship_args()`: `found = [p for p in every if p not in ignored]` | `found = every` | failed: `debug.log`, ignored on the base, refused as a stray |

The other requirements' tests, tried the same way:

- R13: `/tmp/502-mut/mutate_check.py` (outside the repo, never committed) wrote seven mutants of
  `check.sh` into a scratch root and ran R13's tests and `test_check_rest_runs_pytest_alone`
  against each, `check.sh` itself only read: `set -euo pipefail` deleted (the red-step tests
  failed), either validate line deleted, `--round` given always, `SDLC_CPUS` ignored,
  `--dist worksteal` dropped, `--rest`'s `exec` dropped. Every mutant failed at least one test.
- R14: `pytest.fail` after the write deleted: `test_a_recorded_copy_fails_the_run_that_wrote_it`
  failed (DID NOT RAISE).
- R15: `unreleased()` given back its `analyze()` call: R15's test failed, `read the register:
  inbox_entries`. It failed the same way on the code as it stood, before R16.
- R16: `"dropped"` taken out of `_open_change_names()`'s rule: R16's test failed, `003-old-idea`
  listed open.
- R17: `git_memo()`'s `finally` left the memo open: R17's test failed, `[('add', True),
  ('commit', True)]`.

Tests before: 7527 tests (7458 passed, 69 skipped) in 539.45s, one run of `factory.py check 502`
on a gate's share of this machine, before the first edit.
Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
machine after the last edit (an earlier run after the last code edit read 428.76s). Nine tests
more: R13's eight runs of `check.sh` and R4's, R9's, R14's and R16's new tests, and the two new
cases of `test_output_checks.py`'s plan test, fourteen, less the five the change deleted (R3's,
and three in the drifted files, one of them two cases). The time is a reading of a shared
machine, not a figure this change moved: other gates ran beside both.

## Drifted tests

Each file read against the code it loads now, three read-only agents first, each lead read again
in the code before it was acted on.

- `tests/test_factory_docs.py`: rewritten. `test_a_doc_naming_a_changed_path_calls_it_in` passed
  with clause (b) of `docs_review()` deleted: its root `AGENTS.md` sits above every path, so (c)
  called the reviewer in first; it now names the path from a reviewed `site/a.md`, by path, by
  file name, and a doc naming neither. Two rows of `test_ship_and_the_factory_join_by_the_same_rule`
  had the same fault: one is now the file-name row on `site/a.md`, the other a row that doesn't
  join. Deleted `test_the_full_depth_counts_docs_in_every_round`:
  `tests/test_factory_loop.py::test_max_runs_is_shown_before_the_cost_is_approved` fails when the
  docs reviewer's `+ 1` in `max_runs()` goes.
- `tests/test_factory_edits.py`: rewritten. `test_a_reviewer_is_not_watched` now shows the
  reviewer's session ran and edited the ledger; `test_a_persons_write_row_vouches_no_record`
  takes its `sha256` from `hashlib`, not `_record_digest()`, the code under test;
  `test_tell_keeps_its_row_when_the_words_file_cannot_be_removed` asserts the words file is left.
- `tests/test_indicators.py`: kept. Pure unit tests of `scripts/indicators.py` against literal
  values; every function they name is still there.
- `tests/test_output_checks.py`: rewritten. `test_vet_leaves_a_dropped_or_scaffold_change_alone`
  never reached a dropped change (its `replace("stage: plan", "stage: plan")` did nothing): it
  now has a dropped one, and a control. `test_a_plan_the_factory_is_still_writing_is_no_gap`
  covered `first_build` alone: it now covers `upgraded_build` and a plan past `stage: build`. The
  docstring no longer claims close, whose refusals are `tests/test_archive.py`'s.
- `tests/test_patch_round.py`: rewritten. Deleted the autopilot refusals of `patch` and of every
  patch task: `tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round` fails when either
  breaks. The agent-session refusal now asserts its reason, not the exit alone.
  `test_patch_tasks_run_only_in_turn_and_never_under_autopilot` is now
  `test_patch_tasks_run_only_in_turn`.
- `tests/train_driver.py`: rewritten. The driver skipped the resolver on a `replayed` reading
  alone, where the loop skips it on `replayed` or `retried` (`landing.py`'s `_run_plan()` at its
  `resolve` step): it now skips both. Every other step still matches `TRAIN_STEPS`.
- `tests/test_config_resolution.py`: kept. Each test drives `cmd_config` or `load_config` on real
  files against literal values; `test_status_reports_a_missing_base_and_check_doesnt` is renamed
  `…_and_vet_doesnt`, which is what it runs.
- `tests/test_factory_depth.py`: rewritten. Deleted `test_build_question_names_the_precheck`:
  `test_start_words_the_build_question_without_a_spec` and the other exact-question tests pin the
  same clause in `TAIL`, word for word. Dropped the last line of
  `test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name` (`max_runs == 29`),
  which `TAIL`'s "at most 29 agent runs" and `test_max_runs_is_shown_before_the_cost_is_approved`
  pin. `test_readme_names_the_light_reviewers_and_models` now asks `model_for()` at both tiers and
  depths, as the README's "at either depth and tier" says.
- `tests/test_factory_seed.py`: rewritten. Deleted `test_seed_question_offers_two_to_four_answers`:
  the answers are fixed strings, pinned whole for both tiers by
  `test_seed_question_names_tier_serving_origin_issue_and_spend`.
  `test_a_held_seed_opens_with_depends_on_and_no_builder_run` read `depends_on:` only after
  `hold`, which writes it too: it now reads it right after `open-seed`; its `builder.sessions`
  check, which nothing in the test could fail, is gone. `test_nothing_else_names_the_notes` now
  reads the agents' definitions too, the spec-writer's aside.
- `tests/test_suite_shape.py`: kept. Each test checks the real conftest fixtures, and the ones
  that take the suite's git config away show the stand-in bites.

`round_gate.TRIGGERS` and `UNTRIGGERED` are unchanged: no file moved.

## Left for later

- [x] `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's → seed: 2026-12-20-43
  preview never names the docs-only round its question names (210's question and preview agree).
  A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it.
- [x] `tests/train_driver.py`: `drive_train`'s `reask=` parameter is never passed, and its default → nit: 2026-12-20-44
  reask branch, reachable only with no `mend`, writes a reply without `_recorded()`.
- [x] `tests/test_train.py`'s `TRAIN_STEPS <= DRIVER_STEPS` compares two lists kept by hand: a → nit: 2026-12-20-45
  step added to both with no branch in the driver passes.
- [x] `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls → seed: 2026-12-20-46
  `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text
  (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`).
- [x] `tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form` checks only the seed → nit: 2026-12-20-47
  branch of `cli_start`.
- [x] `tests/test_factory_depth.py`: the "unlisted" half of → nit: 2026-12-20-48
  `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` asserts a question
  that can't name a docs round with no sensitive list.
- [x] `tests/test_indicators.py`: `repeat_runs`, `rework_chains`, `bullet_leads` and → nit: 2026-12-20-49
  `prompt_keys` have no unit test of their own.
- [x] The ~38 board page-text tests the audit named as a softer pattern, left out by the intent. → seed: 2026-12-20-50
