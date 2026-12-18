VERDICT: CHANGES

- CHANGE: tests/test_release_units.py: R11's first sentence has no test. With `git.push` naming `release`, `release` should push the base branch and then each new tag through `closing._push()`, never forced. Neither `test_release_one_unit` nor `test_release_makes_every_unit_in_one_commit` sets `git.push`, and the only push the file exercises is `publish`. Reverting the push loop in `cmd_release` would leave every test green. Add a test against a bare remote with `[git] push = "release"`. It should release two units, then assert the remote holds the base branch commit and both new tags. A second assertion should show that a repo without `release` in `git.push` pushes nothing.
- CHANGE: tests/test_release_units.py: R17 asks that every new test needing no shebang fake be marked `portable`. Only two tests carry the mark (lines 147 and 170). The rest use real git repos and `sdlc` calls in the same way and use no shebang fakes. Mark them `portable`, or say in each docstring why it can't be (for example, its `after_bump` is an `echo >>` shell command).

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, `./check.sh`, exit 0, 441.2s. I did not run the suite and did not run any named test.
- Covered:
  - R1 and R3: `test_units_are_read_and_inherit` and the ten-case `test_bad_units_are_refused`. It checks the warning and the `release --check` and `publish --check` refusals.
  - R2: `test_no_units_is_todays_release` checks the key set and the subject.
  - R4 to R7.
  - R8: one commit, config order in the changelog, per-tag notes, `undo`, a clean tree.
  - R9 and R10.
  - R11's `publish` half, including the left-behind-tag refusal.
  - R12's `test_shims_are_due_per_unit`.
  - R13's `test_retro_reads_unit_tags`, which asserts a lookalike tag is ignored and `writer/v2.3.0` after `reader/v1.0.1` is no major release.
- R8's "shared changelog with `{{version}}` rendering as `<name> <version>`" is exercised in `test_release_makes_every_unit_in_one_commit`, which asserts `reader 1.1.0` and `writer 2.3.1`.
- Checks in `checks.md`:
  - *Today's release tests stand*: I ran its grep read-only against the base diff and it matched nothing (`rc=1`), so the check should pass. `test_release.py` and `test_deprecations.py` show no removed or changed lines.
  - *The release question names each unit*: the string `<unit> <next> (tag <tag>)` is in Step 2 at line 110 of `skills/release/SKILL.md`. I expect it to pass, and a Step 2 rewrite would fail it.
  - *Units are documented*: `unit =` appears twice in `docs/REFERENCE.md`. I did not check `[[release.unit]]` or `{name}/v{version}` for myself. I expect a pass.
  - All three sections are single `sh` blocks that leave the tree unchanged. None runs anything that writes.
- NIT: tests/test_release_units.py:222: the `BAD` table's `"version_files beside units"` case is special-cased twice inside the test body, which is hard to follow {tests S low}
- NIT: tests/test_release_units.py:249: the `"a tag with a placeholder of its own"` case asserts only the prefix `release.unit writer: tag`, which a wrong refusal reason could also satisfy {tests S low}
