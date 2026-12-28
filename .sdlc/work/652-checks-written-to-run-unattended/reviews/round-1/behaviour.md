VERDICT: PASS

I found no failures. The named tests pass, and I expect every check in `checks.md` to pass against the code as it stands.

## Notes

I read each `checks.md` section and did not run it. I tested the same text with my own greps instead.
- **"The builder is told its checks must pass the read-only list":** I expect it to pass. `builder.md` lines 151-155 carry all four phrases: the unattended-only-when-the-list-passes sentence, "sent back to you in the same round", "unless it names `"$SDLC_BASE"`", and the "say in your report why no such shape" ending. The phrases wrap across lines, and the `-z` patterns allow for that.
- **"The docs name the off-list tell and no tr shape":** I expect it to pass.
  - `docs/REFERENCE.md` holds the `a[[:space:]]+b` shape and no `tr -s`, and it says the check is "sent back to its builder in the round".
  - The factory README has the `fix` row's "also answers the round's checks off the read-only list" and the `snapshot` account's "also records the acceptance checks".
  - The README also names `build/round-<N>.off-list.md` and `runs/checks-told`, and its precheck account says "most such checks are told to the builder first".
  - The build skill's `fix` bullet says "sent its record or the off-list checks".
- **Not run:** the paid factory run the spec's Verification section reserves for the person (a `fix` before the gate on a real off-list check, and `precheck` recording `PASS`). I also did not rerun the gate or the full suite. The gate record `build/round-1.gate.md` shows PASS.

## Evidence

The spec names no command-line path for this change. I ran the closest one, which is the spec's own Verification list of named tests. All of them passed:
- `tests/test_factory_loop.py -k "off_list or checks_told or snapshot"`: 8 passed. These cover the snapshot record (R4), the `fix` verdict (R5) and the tell (R6).
- `tests/test_land.py -k precheck`: 13 passed. This includes the R8 test that the prescribed shapes reach `PASS`.
- `tests/test_train.py -k read_only_command`: 115 passed. This is the refusal table (R7 and R10).
- `tests/test_acceptance.py -k phrase`: 17 passed (R9).
- `tests/test_defaults.py -k "checks or template"`: 62 passed. This includes the builder-and-template pin.
- A name-filtered run of the R1 and R2 tests (template shapes pass the read-only list, shapes behave on BSD grep here): 4 passed.

I used `-n 2` for the parallel runs, within my `SDLC_CPUS` share.

Decision D1 in `decisions.md` has a default and nothing blocks on it, so I raised nothing about it.
