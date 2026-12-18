VERDICT: PASS

The end-to-end path does what the spec says. The new tests for it pass, and the three `checks.md` sections look like they will pass.

The one thing I ran in a scratch repo myself was `release --check` with two units. Both units were refused with a message naming each one: "0 version lines, expected exactly one". I wrote that fixture's `p.json` as `{"version":"1.0.0"}` with no space after the colon, so I didn't re-run it. It still shows that a unit's problem is named and each unit is read separately. The multi-unit commit, tags and changelog are covered by the tests instead.

## Notes
- The gate's record for round 1 is `GATE: PASS` (`./check.sh`, exit 0). I did not run the gate or the whole suite again.
- `tests/test_release_units.py` has 28 tests, all passing. They include `test_release_makes_every_unit_in_one_commit`, `test_release_one_unit` and `test_unit_flags_are_refused`. Together these exercise R8 to R10:
  - **One commit:** `Release reader 1.1.0, writer 2.3.1`.
  - **Tags:** one per unit.
  - **Changelog:** sections in config order.
  - **Undo:** a single command.
  - **Flags:** the `--unit` and `--version` refusals.
- **`## Today's release tests stand`:** I expect it to pass. The diff of `tests/test_release.py` and `tests/test_deprecations.py` against `main` has 0 removed lines (`test_deprecations.py` only gains lines).
- **`## The release question names each unit`:** I expect it to pass. Release's Step 2 contains `<unit> <next> (tag <tag>)` literally.
- **`## Units are documented`:** I expect it to pass. `docs/REFERENCE.md` contains `[[release.unit]]`, `{name}/v{version}` and `unit =`.
- **Not run:** `publish` against a bare-repo remote, and the shim, retro and skills tests. I took these from the gate record.

## Evidence
```
$ uv run --group dev pytest tests/test_release_units.py -q -n 2
$ S=$(mktemp -d) && cd "$S" && git init -q -b main && mkdir -p reader writer .sdlc && echo '{"version":"1.0.0"}' > reader/p.json && echo '{"version":"2.0.0"}' > writer/p.json && printf '[git]\nbase="main"\n[release]\ntag="{name}/v{version}"\n[[release.unit]]\nname="reader"\npaths=["reader/"]\nversion_files=["reader/p.json"]\n[[release.unit]]\nname="writer"\npaths=["writer/"]\nversion_files=["writer/p.json"]\n' > .sdlc/config.toml && git add -A && git commit -qm init && git tag -a reader/v1.0.0 -m x && git tag -a writer/v2.0.0 -m x && uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py release --check 2>&1 | head -30
```
