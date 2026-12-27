VERDICT: PASS

## Notes

The spec names no command a person runs. A marshal call happens inside `train --run`, and the suite drives that through a fake `claude`. I ran the closest path, which is the named train tests through `tests/train_driver.py`.

- **`marshal-goal`:** I expect it to pass. `agents/marshal.md` holds all six required sentences. I grepped each one after whitespace-squeezing, as the check does.
- **`marshal-docs`:** I expect it to pass. Every README string is present. The `SKILL.md` Step 3 and Step 4 strings and both `resume.md` strings are present too.
- **`round-diffs-cite-d1`:** I expect it to pass. The `_round_diffs()` docstring has the D1 wording and the "isn't carried with it" reason, and it no longer has `(581 R15)`.
- **Not run:** I didn't run the whole suite or the gate; the gate record is the evidence for that. I didn't run `checks.md` either, only read it.

## Evidence

- **Gate record:** `build/round-1.gate.md` shows `GATE: PASS`. It is attempt 1, `Scope: round`, with exit 0.
- **Marshal tests in `tests/test_train.py`:** I ran the tests whose names match marshal, fault, ruling, loop, resolution, autopilots_train, before_the_marshal or cancel_during. That gave 49 passed, 0 failed, in 196s. They cover the plan, the rulings, the fault evidence rules, the no-reply fallback, older train states, autopilot's checks and the cancel during the marshal's step.
- **Tests in other files:** I ran the marshal and `round_remote` tests in `test_land.py`, `test_metrics.py`, `test_retro.py` and `test_patch_round.py`. All 5 passed. They cover the question wording, the marshal role line, the `marshal` eject cause, the second patch round asking the marshal first, and the patch gate's `round_remote` behaviour.
