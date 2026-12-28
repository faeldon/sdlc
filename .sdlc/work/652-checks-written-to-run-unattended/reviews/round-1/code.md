VERDICT: PASS

## Notes
- **Requirements.** I walked R1–R11 against the diff and found code and a failing test for each, or a `checks.md` check.
  - R4–R6 are covered. `record_off_list()` runs in `snapshot` and writes the record through `_vouch()` before the file, as the contract asks. `run_state._off_list()` reads it only when the ledger vouches for it, and drops checks that a told line of the session's rounds (the restart round on) already names. `loop_state` names `fix` after `direct` and before the park, the gate and the review. `cmd_agent` writes the told lines only after the fix's report is filed, so a failed session records nothing.
  - R7 and R10 are test-only. `landing.py` is unchanged and `READ_ONLY_PROGRAMS` wasn't touched.
  - The gate is green (`build/round-1.gate.md`, `Scope: round`). I ran no tests myself.
- **Decision D1.** Leaving the two records out of `RECORD_GLOBS` is sound: an unvouched record reads as none, which is today's behaviour, and a hand edit can't stop a landing.
- **Clean points.** A failed `sdlc.py checks` call and a failed `_vouch()` both fall back to no record, never a refusal. The new writes use `newline="\n"`. `factory.py` still never imports `sdlc.py`.
- **Good.** The builder's report pairs each test with the break that turned it red. It also files its own `NAMES_BASE_RE` broadening to `${SDLC_BASE}` and unquoted `$SDLC_BASE`, which is the safer side.
- NIT: plugins/factory/scripts/factory.py:5649: `record_off_list()` writes a vouched record by calling `_vouch()` and then repeating the `mkdir` and `write_text` below it. `record_told()` repeats the same pair. A small `_write_vouched(root, folder, path, text)` helper would remove the duplicate if a third record ever needs it. {refactor S low}
- NIT: plugins/factory/scripts/run_state.py:548: `_off_list()` skips a malformed record line silently. This is safe, since the result is "not named", but a reader seeing a half-written record gets no hint. {robustness S low}
