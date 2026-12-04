Both conflicts were pure additions, one from each side, so I kept both in each file and removed the markers. I didn't touch any other file or re-implement anything.

- **`tests/test_modules.py`:** I kept 244's `_pattern` helper and `test_the_exit_rule_is_one_rule`, and 245's `_band_states`, `test_the_bands_figures_are_autopilots` and `test_agents_md_names_every_state_write_and_factory_read`. 244's tests come first, as at HEAD.
- **`tests/test_skills.py`:** I kept 244's `test_ship_conflict_says_edits_outside_the_list_are_named` and 245's `SHIP_STEP_RE` and `test_ship_marks_every_step`.

I ran only the tests the conflict touched, not the full suite. Nothing else came up.

## Evidence

$ grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_modules.py tests/test_skills.py
(no output)
exit: 1

$ uv run --group dev ruff format --check tests/test_modules.py tests/test_skills.py
2 files already formatted
exit: 0

$ uv run --group dev pytest -q tests/test_modules.py tests/test_skills.py -k "exit_rule or bands_figures or agents_md_names or ship_marks or ship_conflict"
7 passed, 554 deselected in 0.56s
exit: 0
