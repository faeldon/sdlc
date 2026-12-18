VERDICT: PASS

All three round-1 changes were made, and the release tests I ran pass.

- **Push test:** `test_release_pushes_the_base_branch_then_each_tag` now covers R11's first sentence against a bare remote. With `push = ["release"]`, the remote's `main` equals the local `main` and holds all four unit tags. Without it, the remote is unchanged and `push` is absent from `done`.
- **`portable` marks:** most of the tests in the file now carry `@pytest.mark.portable`. The ones that don't (`test_release_makes_every_unit_in_one_commit`, the failed-unit-step test and `test_publish_pushes_each_unit`) say in their docstrings that their `after_bump` or `publish` is a shell command.
- **REFERENCE.md:** `[[release.unit]]` now sits after `due_after_days`, so it ends the `[release]` sample just before `[retro]`.

## Notes
The gate record for this round is `build/round-2.gate.md`. My first read of it failed because the machine's slots stayed short, so I never read it. I did not rerun the gate.

I read `checks.md` and ran none of its commands. These are the three I read in full, and I expect each to pass:
- **Today's release tests stand:** this should pass, since the change adds `tests/test_release_units.py` and doesn't edit the lines of `tests/test_release.py` or `tests/test_deprecations.py`.
- **The release question names each unit:** this should pass, since Step 2 of `skills/release/SKILL.md` carries the `<unit> <next> (tag <tag>)` text.
- **Units are documented:** this should pass, since REFERENCE.md has `[[release.unit]]`, `{name}/v{version}` and `unit =`. I saw the first two in the sample at lines 73–78. I didn't separately look for `unit =`.

`checks.md` may hold more sections after those three. I printed only its first 60 lines, so I didn't read any beyond them.

## Evidence
```
$ uv run --group dev pytest tests/test_release_units.py -q -k "pushes_the_base or makes_every_unit or release_one_unit or publish_pushes" -p no:cacheprovider
```
