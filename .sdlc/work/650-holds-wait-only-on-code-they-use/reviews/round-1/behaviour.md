VERDICT: PASS

## Notes
- **checks.md R8** (intent-writer and `/sdlc:intent` define `depends_on` by used code): I expect it to pass. Both files contain "new code, interface or file", and neither has "it must land after" or "Ask too whether it waits on another open change". I ran those greps and did not run the check itself.
- **checks.md R9** (README and build skill): I expect it to pass. The README no longer has "the hold, first, when an overlap is in the same code". It has "KINDS:". The build `SKILL.md` no longer has "(`hold` or `yes`)". I ran those greps and did not run the check itself.
- The full suite was not rerun. Its result is in `build/round-1.gate.md`, which says PASS (`./check.sh --round --remote`, exit 0).
- I did not run a live `/sdlc-factory:build` hold. The spec leaves that to the person's discretion.

## Evidence
I read `intent.md`, `checks.md` and the gate record. I then ran the spec's own verification tests:

`SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_holding.py tests/test_modules.py -k "hold or held"` gave 153 passed.

The diff matches the Outcome:
- **R1, recommendation:** `held_question()` now sets `recommended = "hold" if first else "yes"`. `_recommended()` always says yes, naming every overlap.
- **R3, narrower hold:** `held_on = holding or [same_code waits] or waits`, so a hold chosen on overlaps alone waits on the same-code changes when any exist, otherwise on all of them.
- **R5–R7, recorded kind:** `cmd_hold` writes a `KINDS: <id> dependency|overlap` line. `run_records.held_kinds()` reads it back and returns None for an old record without the line. `held()` and the `HELD:` format are unchanged.
