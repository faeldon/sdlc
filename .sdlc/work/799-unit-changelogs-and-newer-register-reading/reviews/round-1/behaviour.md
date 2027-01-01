VERDICT: PASS

I found no CHANGE and no DECISION. The round gate is green and the change does what the intent says.

## Notes
- The change has no `checks.md` and no `spec.md`. It is Tier 1, so the intent's Approach is the spec.
- I ran nothing that writes to the repo. The scratch repo was in a temp folder.
- I did not run the release's failure path end to end. Its put-back rests on `_restore_release()` and the two new tests in `tests/test_release_units.py`.

## Evidence
- **Gate record:** `build/round-1.gate.md` says `GATE: PASS`, attempt 1, `Scope: round`, exit 0. I did not run the gate again.
- **Change tests:** I ran only the two touched test files, `tests/test_release_units.py` and `tests/test_register_github.py`, with 2 workers. All 242 tests passed, including the new cases for the unit changelog and for the older reading saving last.
- **End-to-end path for the changelog:** I built a scratch repo with `[release] changelog = "units/{name}/CHANGELOG.md"` and two `[[release.unit]]` entries, `a` and `b`. `sdlc.py config` showed `units/a/CHANGELOG.md` and `units/b/CHANGELOG.md` for the two units. The `[release]` key itself keeps the literal `{name}`. That matches the Outcome.
- **Changelog failure path (code read):**
  - `_add_section()` now catches `OSError` and `UnicodeDecodeError`. It calls `_restore_release()`, which puts files back and unlinks created ones with `missing_ok=True`. A missing folder is therefore said, not made, and the unlink doesn't raise.
  - Its only caller is the step table at line 11582, so it goes through the same step path as `after_bump`.
- **Register (code read):**
  - `fresh()` stamps `began` at microsecond precision before it asks GitHub.
  - Under the lock it loads the copy. `_newer()` is true only when the copy is whole and its `checked` is later than `began` and not in the future. In that case the copy is left as it is, `wrote` included, and the caller still gets its own `found`.
  - A missing, damaged or future-stamped copy never blocks a save.
  - The lock is not held around the GitHub calls.
  - The copy keeps its shape.
