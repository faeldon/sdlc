VERDICT: PASS

## Notes

The gate's record, `build/land-1.gate.md`, is green: `./check.sh` exited 0, and that run includes `tests/test_release_units.py`. I didn't run the gate or the whole suite again.

I ran the closest end-to-end path I could build. In a scratch repo with two units (`reader`, `writer`), a shared `tag = "{name}/v{version}"` and one shared changelog, `unreleased` and `release --check` behaved as the spec says:
- **R1:** `tag` is inherited from `[release]`, and `reader/v1.0.0` and `writer/v2.3.0` are each read as their unit's boundary.
- **R5 and R6:** each unit has its own entry, and `units` and `untouched` are present.
- **R9:** `--version` without `--unit` is refused.
- **R8:** `reader` says there is nothing to release, and `writer` is refused for a version not above 2.3.0. Both are reported per unit and prefixed with the unit's name.

I could not run a release with real landed changes through `Close` commits in this scratch repo. A full multi-unit release, the single-commit and undo behaviour, and `publish` rest on the gate's tests (R8, R10, R11).

**`checks.md`:** I read each section and checked its claim with a different command rather than running it.
- *Today's release tests stand*: I expect it to pass. `git diff --numstat` on the two test files shows 63 lines added and 0 removed, all in `tests/test_deprecations.py`. `tests/test_release.py` has no diff, so no line was removed or changed.
- *The release question names each unit*: I expect it to pass. Step 2 of `skills/release/SKILL.md` holds the literal `<unit> <next> (tag <tag>)` at line 110.
- *Units are documented*: I expect it to pass. `docs/REFERENCE.md` holds `[[release.unit]]` (5 times), `{name}/v{version}` (2) and `unit =` (2).

## Evidence

```
$ git diff --numstat 7c02352d64b10e9d1f16c53e66658e6996f1514a...HEAD -- tests/test_release.py tests/test_deprecations.py
$ grep -nF '<unit> <next> (tag <tag>)' skills/release/SKILL.md
$ bash /tmp/e2e437.sh
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py unreleased
$ uv run --quiet --script <path-to-clone>/.claude/worktrees/437-release-units/scripts/sdlc.py release --check --version 1.1.0
```
