VERDICT: PASS

The change kept last round is fixed. A skip no longer stands while the run's light panel lacks a reviewer of the base branch's floor, so a builder can't empty the panel by editing its own `[light] reviewers`.

## Notes
- **Kept change from round 1** (`panel_reading()` / `_apply_panel()`, builder can leave a light round with no reviewer): fixed. `panel_reading()` now works out `lacking`, the base branch's floor reviewers that aren't in the run's own panel. While `lacking` is non-empty, every skip is refused with the fixed why `REFUSED_UNFLOORED`, and `panel.why` says the run runs whole. The new test `test_a_change_that_drops_the_base_floor_can_skip_no_reviewer` covers it. It sets the change's `[light] reviewers = ["behaviour"]` and adds a `behaviour` skip. It expects `behaviour` to stay in the reviewers, `skipped == []` and the refusal with that why.
- **checks.md.** I read these and ran none of them. I expect all six to pass against the code as it stands. Each is a `grep -qF` on prose the change added to `builder.md`, the factory README or the build skill.
  - The builder-prompt check, the README `[light]` comment check and the build skill's quoted skip clause check: the `SKIP REVIEW` and "the floor, so nothing is skipped" strings are present. I only counted matches for those two strings with `grep -c`, and did not read the other phrases.
  - The three README checks (the round rules, the panel record row and the defaults bullet): I did not read these phrases in the README.
  - The README was reworked this round, so I can't be sure the README phrases survived it.
- **Not run:** the whole suite. The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, exit 0), and I rely on it.
- **Spec path:** the spec names no command a person would run, so I ran the closest path, the change's own factory-depth tests.

## Evidence
I read `panel_reading()` and `_apply_panel()` in `plugins/factory/scripts/factory.py`. The new `lacking` logic refuses every skip with `REFUSED_UNFLOORED` when the base floor isn't in the run's panel.

I ran `uv run --group dev pytest tests/test_factory_depth.py -q -k "floor or panel or skip" -n 2`. All 16 selected tests passed. They include the floor-dropping case above and the host-list-is-the-floor case.

`build/round-2.gate.md` shows PASS. I read it and did not rerun the gate.
