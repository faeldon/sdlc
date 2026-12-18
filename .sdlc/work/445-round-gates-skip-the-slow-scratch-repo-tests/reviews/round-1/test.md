VERDICT: PASS

I found no requirement without a test that would fail without it. I read the diff, `checks.md` and the gate record. I did not run any test myself.

## Notes

**Requirement map** (`tests/test_round_gate.py` unless named):
- **Outcome 1** (config key, same steps as `./check.sh`): the two `checks.md` sections cover it. The key is `round_check = "./check.sh --round"`, and `check.sh` has one pytest line that takes the flag. `test_check_sh_takes_the_share` in `tests/test_hand_gate.py` pins that line.
- **Outcome 2** (trigger paths bring each file back, and no `SDLC_CHANGED` leaves nothing out):
  - `test_left_out_with_no_changed_paths_given_is_nothing` covers the unset case.
  - `test_left_out_is_every_file_none_of_whose_triggers_changed` covers each trigger bringing back only its own files, plus the empty-string case.
  - `test_left_out_matches_whole_paths_only` shows a path that merely contains a trigger's name is no trigger.
  - `test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file` covers only `tmp_path` tests being dropped.
- **Outcome 3** (one trigger list, with checks on it):
  - `test_every_trigger_path_exists` fails on a path that no longer exists.
  - `test_every_load_of_a_left_out_file_is_named` fails when a skipped file loads repo code the list doesn't name.
  - `test_the_load_scan_can_fail` shows the scan itself can fail.
- **Outcome 4** (plain `./check.sh` unchanged): the end-to-end test compares the collected ids with no `--round` flag against ids with `--round`. They are equal when `SDLC_CHANGED` is unset or holds a trigger. `test_check_refuses_an_unknown_argument` covers `check.sh`'s argument handling.
- **Outcome 5** (both cases proven): `test_a_round_collects_a_files_tests_only_when_its_trigger_changed` runs real `pytest --co` against `tests/test_retro.py`. With no trigger it leaves out every `tmp_path` test and keeps the rest. With `scripts/retro.py` it collects all of them. It would fail if the conftest hook were removed.
- **Outcome 6** (the `seen`/`sent` guard in `tests/test_prompt_paths.py`): `test_the_guard_finds_an_exposed_assertion` covers four shapes:
  - `seen` returned by a helper.
  - `sent` filled by a lambda.
  - `seen` holding a path, where no finding is expected.
  - `sent` holding args, where no finding is expected.

  The real-tree scan `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` still runs and passed.

**Reader of agent-written text:** the change adds none, so the real-replies rule doesn't apply.

**`checks.md`:** both sections are plain greps that would fail if the config key or the `check.sh` line were reverted. They leave the tree unchanged. I did not run them. I expect both to pass: the config line matches, and `pytest -q` appears once in `check.sh`.

**Gate:** `build/round-1.gate.md` reads `GATE: PASS`, Exit 0. Its command was the full `./check.sh`, because the base branch had no `round_check` yet. It took 459 s. I did not read the test count.

- NIT: tests/test_round_gate.py:78: the end-to-end test reads `tests/test_retro.py` and shells out to `pytest --co`, which adds a few seconds to every gate. Fine for now, but it would break if retro tests were renamed or moved. {tests S low}
