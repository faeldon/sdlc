VERDICT: PASS

## Notes
- **checks.md, "depends_on is proposed only for code a change uses" (R8):** I expect it to pass. Both prompt files contain "new code, interface or file". Neither contains "it must land after" or the old "Ask too whether it waits…" question. I ran the same greps; I did not run the check itself.
- **checks.md, "The docs say the overlap rule and the record's kinds" (R9):** I expect it to pass. The README no longer holds "the hold, first, when an overlap is in the same code" and does hold "KINDS:". The build `SKILL.md` no longer holds "(`hold` or `yes`)". I ran the same greps; I did not run the check itself.
- I did not rerun the gate. Its record, `build/round-1.gate.md`, says PASS (`./check.sh --round --remote`, exit 0). This round only rebased the change onto main with no conflict.
- I ran no live `/sdlc-factory:build` hold. The test suite drives the question and record paths.

## Evidence
I read the intent, the spec's requirements, `checks.md`, the gate record and the diff from `255d9e71…HEAD`.

I ran `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_holding.py tests/test_modules.py tests/test_short_questions.py -k "hold or held or short"`. It gave 246 passed.

I ran the R8 and R9 greps by hand, and every count came out as the checks need. Both prompts contain the new rule and neither has the old wording. The README has `KINDS:` and not the old recommendation line. The build skill is free of `(hold or yes)`.

The `holding.py` diff matches the Outcome:
- **Recommendation:** `held_question()` sets `recommended = "hold" if first else "yes"`, and `_recommended()` always says yes. The sentence reads "the landing train absorbs the overlap with …: a resolve takes minutes, a hold hours."
- **Narrower hold:** `held_on = holding or [same-code waits] or waits`. A hold on overlaps alone waits on the same-code changes when any exist, and on all overlaps otherwise.
- **Recorded kind:** `cmd_hold` writes a `KINDS:` line, `dependency` or `overlap`. It does not rewrite an old record for kinds alone. `held()` returns `kinds`, read by `held_kinds()` in `run_records.py`, which gives None for an old record with no line.
