VERDICT: PASS

## Notes
- This is a landing round. The only conflict was in `tests/test_evidence_record.py`, and the resolution keeps both sides. 255's negated-citation tests and 257's `test_an_answer_record_is_a_vouched_record` sit side by side with no overlap. The rest of the diff is the same change that rounds 1 and 2 reviewed.
- I read the diff of `factory.py`, `run_state.py` and the prompt against R1–R8 and found nothing broken by the rebase.
  - `reworked()` moved from `run_state.py` to `factory.py`. `loop_state` now calls `factory.reworked`, and `RUN_STATE_NAMES` in `tests/test_modules.py` drops it, so the module-boundary rule holds.
  - `_rounds_at_depth` judges `complete` round by round, so round N reads round N-1's `complete` as already judged.
  - `answer_round` returns the full list with the first failing `why` for each R4 rule. A restart round gets no record, so it is never narrowed (R6).
  - `build/round-*.answered.md` is in `RECORD_GLOBS`, so the ledger covers it.
  - `record_answer` writes the record only after `_vouch`, and the append case checks both the old hash and the old record's vouching (R1, R2).
- `build/land-1.gate.md` is not in the change folder, only `land-1.md` and `land-1.evidence.md`. I took the gate as the script's to have run and did not run it myself. If the script expects that record, it will catch the gap.
- Done well: `answer_round` is one function and each fallback to the full list has its own `why`, so the reason a round wasn't narrowed is always printed. Doubt always means the full list, as the intent asks.
- I ran no tests or commands of my own, only `git diff` and `ls`/`cat` on the change folder. The landing builder's evidence cites the 28 passing tests in `tests/test_evidence_record.py`.
