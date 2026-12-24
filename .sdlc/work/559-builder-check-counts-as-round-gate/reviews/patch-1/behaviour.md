VERDICT: PASS

Patch round 1 does what its ask (R1) said. `test_land`'s expected gate attempt now includes the new `source` key, and the gate's red run was that test alone.

## Notes

The spec names no end-to-end command beyond the tests. The closest path is the round-gate suite, which covers a builder's `check` standing in as the round's gate.

`checks.md` has one check, "The docs say a check can stand for the round's gate". I read it and did not run it. I expect it to pass:
- `builder.md`, the factory README and `REFERENCE.md` each contain `From: check`.
- Neither the README nor `factory.py` says a check "records nothing" or "recording nothing".

I ran the same greps outside the check, only to confirm those words are there, and they hold.

The gate record `build/patch-1.gate.md` shows `GATE: PASS`. Attempt 1 failed on a `./check.sh` usage error (exit 2). Attempt 2 passed with exit 0. I did not rerun the gate.

D1 is already settled as "seen at landing".

## Evidence

- I read the gate record, the patch-1 report, `decisions.md` and `checks.md`.
- I read the `tests/test_land.py` diff for the round. It adds `"bisects": None, "source": None` to the expected attempt. Two other comments and expectations in the file changed in the same diff, both about the reask cause (563).
- I ran `uv run --group dev pytest -q tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike tests/test_round_gate.py`. All 60 passed in 161 seconds.
- I ran the grep checks from `checks.md` by hand. The three docs name `From: check`, and neither the README nor `factory.py` says a check records nothing.
