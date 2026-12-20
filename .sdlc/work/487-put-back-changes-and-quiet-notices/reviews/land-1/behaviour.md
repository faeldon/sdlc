VERDICT: PASS

The change does what the Outcome says. The tests I ran cover each part and pass. I didn't run `status` or the board on a real put-back change. I judged the put-back wording from the diff and the board and modules tests.

- **Put-back change:** `put_back()` in `scripts/sdlc.py` makes `_close_line()` print `/sdlc-factory:land NNN` for a shipped change with no `Close` commit on the base and a landing commit at its tip. A change shipped by hand still gets `/sdlc:close NNN`. The board uses the same rule, and `landed_tip()` is a copy pinned between `landing.py` and `factory_records.py`.
- **Update hook:** the change adds no code here, only a test that a clone read in place gets no nudge from `update_nudge()`. The behaviour already existed, so the test pins it.
- **Rules note:** `rules_told()` prints the note on the first agent exit under a `claude` version and records it as `told`. Later exits under the same version print nothing. `command_slots()` keeps `told` when it rewrites the `claude`-seen record, and `status` still reads only `version`.
- **`STEP_GIT_BOUND`:** it is now 171, which is 156 plus 10%, and the comment says the new measure, the date and why.

## Notes
- The change has no `checks.md`, so there were no acceptance checks to read.
- I didn't run the gate. I didn't read its record, `build/round-1.gate.md` or `land-1.gate.md`, either. My tests ran only the ones named in the Evidence command.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_machine.py tests/test_modules.py tests/test_update.py -k "put_back or told or rules or in_place or clone or pinned or landed_tip"
```
