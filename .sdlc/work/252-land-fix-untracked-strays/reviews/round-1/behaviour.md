VERDICT: PASS

Tier 1, so I read the intent's Approach. It names no command a person would run, so I ran the closest path: the land-fix tests. They exercise `--ask` and `--commit` end to end in a scratch repo.

- **Stray refused:** an untracked file written before `--ask` is listed in `build/land-<k>.untracked`. `--commit` refuses it, names it, and amends nothing.
- **Builder's new file kept:** a new file written after `--ask` is amended into the commit. Tracked paths outside the folder are still kept.
- **No list:** if `--ask` left no list, `--commit` treats any untracked path outside the folder as a stray. The intent asks for this.
- **List written once:** `--ask` writes the list only when it is missing, so a rerun doesn't count the builder's files as strays.
- **Empty-fix path:** `_not_already_made()` and `_amend_record()` are untouched.
- **Fixed in one test:** `test_a_fix_amends_the_builders_new_files_and_refuses_a_stray` covers both the refusal and the amend.
- **Test runs:** the new test passes. The wider land-fix and stray subset also passed (9 tests).

## Notes
- The gate record shows `GATE: PASS` for this build. I did not run the gate or the whole suite.
- There is no `checks.md` in the change folder, so there are no acceptance checks to read.
- I couldn't run anything outside the tests. The change is internal to `landing.py`, so no CLI path beyond the tests exists.

## Evidence
$ cat .sdlc/work/252-land-fix-untracked-strays/build/round-1.gate.md
$ uv run --group dev pytest tests/test_land.py -q -k "land_fix or untracked"
$ uv run --group dev pytest tests/test_land.py -q -k "stray or fix"
