VERDICT: PASS

The tests cover the change's requirement, and the gate is green. The one change kept last round was made.

- **Kept change:** `docs/REFERENCE.md` now wraps the `commands.bisect_check` sentence at 74–98 columns, like its neighbours. The long line is gone.
- **Leak in a pushed file:** `test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]` writes a term from a scratch `.sdlc/terms.local` into `docs/guide.md`, outside the change folder. The remote gate stand-in would pass there, but the gate comes out red, and the test checks all of these:
  - The record says `Exit: leak` and names `docs/guide.md:2`.
  - It shows no text of the term, and `remote-said` never appears, so nothing ran.
  - It says the term is in the change's code or docs, and offers no `defuse`.
  - The change is ejected and doesn't land.
- **No term:** the `clean` case lands through the remote gate, and the record shows `Remote: land_remote`. The test would fail if the scan were removed, because the `term` case would then land.
- **Listing failure:** `test_a_pushed_file_list_git_cannot_give_is_a_hit` stubs out git's file listing. With terms present, `pushed_leaks()` returns `UNLISTED`, so an unreadable list is refused rather than read as clean.
- **Gate:** I read `build/round-2.gate.md`: `GATE: PASS`, `./check.sh --round --remote`, `Scope: round`, exit 0. I ran no tests myself.

## Notes
- NIT: tests/test_train.py:5458: the test has no case for a file that isn't UTF-8 text or one deleted by the change, both of which `pushed_leaks()` skips on purpose {tests S low}
- NIT: tests/test_train.py:5458: there is no case for a term in a file of a lower change in a stacked train {tests S low}
- No `checks.md` in this change.
