VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read or predict.
- I didn't run `./check.sh`, as the instructions say. I relied on the gate record, `build/round-1.gate.md`. It shows `GATE: PASS` for `./check.sh --round --remote`, with scope round and exit 0.
- I didn't run the landing train itself end to end. It needs a real batch and a landing yes, so I relied on the new tests for it.
- I made no `grep` call outside the tests. The code shows each fix below, but I haven't seen the CLI produce the refusal output.

## Evidence
The change is Tier 1 and has no spec, so I compared the code with the Outcome and Approach in `intent.md`. I read the diff against `363ac61` (11 files), and the whole diff was in the five areas the intent names.

I ran the change's new tests in the foreground. The command was `pytest -q tests/test_train_loop.py tests/test_patch_round.py -k "grep or ugrep or line_break or linebreak or released_problem or shown or harmless or unreadable"`, with `SDLC_CPUS=2`. It gave 92 passed, 194 deselected, exit 0.

What I checked in the code:
- **Shown record:** `cmd_land_check` hashes `checks.md` with `checks_sha()` before it reads the checks. `write_shown` stores that hash as `checks_sha` in each change's entry. `read_shown` still reads an entry without one.
- **Approver's reply:** `checks_clearance` now reads the `land-checks` reply only when `factory.vouched()` holds for it. An unvouched reply counts as missing, so the approver is asked again.
- **`grep` joined options:** `read_only_command` now checks the text after each `f` among joined short options of `grep` or `ugrep`, with or without an `=`. `-rf/etc/passwd` is therefore checked as a path. The tests cover it. Their passing cases are `grep -rn word src`, `grep -rf README.md src` and `grep -rfsrc/pats src`. They also refuse `grep -f/etc/passwd x`.
- **Patch file names:** `patch_round.py` now refuses an untracked file whose name holds a character `splitlines()` breaks on. The refusal shows the name escaped. The new tests in `tests/test_patch_round.py` pass.
- **`released_problem`:** the new train-loop tests for a landing that finishes or stops after a close gave one pass. I haven't read those tests line by line, and I haven't read the diffs of `train.py`, `factory.py` or `patch_round.py` in full.
