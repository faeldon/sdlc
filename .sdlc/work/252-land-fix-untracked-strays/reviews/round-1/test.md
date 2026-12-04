VERDICT: PASS

No requirement is left without a test that would fail, and the gate record is green.

- **Requirements:** `test_a_fix_amends_the_builders_new_files_and_refuses_a_stray` covers each point of the Outcome and Approach.
  - A stray untracked file written before `--ask` is listed in `build/land-1.untracked`. `--commit` refuses it, names it, mentions `git add`, and leaves `HEAD` unchanged.
  - A new file the builder wrote during the round is not named in that refusal.
  - With the list deleted, every untracked path outside the folder is refused, `new.txt` included.
  - Once the stray is removed, `--commit` amends `README.md` and `new.txt`. The tree is clean and there is one commit ahead of `main`.
- **The test can fail:** against the old `_dirty()` code, the first `--commit` would amend `stray.txt` and return 0, so the `code == 1` assertion would fail.
- **Not covered:** the `git status couldn't be read` refusal in `--ask` and `--commit` has no test. That is the only gap.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS` for `./check.sh`, exit 0. I did not rerun the suite and ran no test myself.
- **`checks.md`:** none exists, and none is needed for this change.

## Notes
- NIT: tests/test_land.py:3081: no test for the new `git status couldn't be read` refusal in `cmd_land_fix` at `--ask` and `--commit` {tests S low}
- Well covered: refusal in both the listed and unlisted case, the refusal text naming only the strays, and the one-commit amend.
- Test command: none run by me; the gate's `./check.sh` result was read from its record.
