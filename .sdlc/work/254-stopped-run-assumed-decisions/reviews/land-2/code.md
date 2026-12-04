VERDICT: PASS

I reviewed the whole diff from the rebase point. Nothing needs rework.

- **Requirements:** each of R1–R9 and R12 has code and a test. For R10 and R11 I checked only that the question, preview and `ship` paths are unchanged with no ledger, and that `plugins/factory/` has no edits in the diff. I did not read `tests/test_land.py` or `tests/test_train.py`, and I did not read the remaining skill-side changes in `skills/ship/` closely.
- **Landing conflict:** the `scripts/sdlc.py` resolution holds up in the diff. `ship_question` keeps its earlier `rounds` argument and adds `assumed` and `changed` after it. No conflict markers remain. `land-2.md` says it did not check that the earlier changes' `sdlc.py` additions survive. I read only 254's diff and did not check that either.
- **Stamp order:** `_ledger_refusal` runs after the undone-items refusal and before any write. `_tick_confirmed` runs just before the intent stamp is written, so every refusal comes before the first write.
- **Preview:** `--changed` is accepted with `--preview`, and the other question-only flags are still refused there.
- **Gate record:** `build/land-2.gate.md` does not exist in the change folder, so I could not read the gate's result for this round.

## Notes
- NIT: scripts/sdlc.py:4343: `_tick_confirmed` builds the tick with `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line. The pinning test asserts it matches the landing's tick for the same input. {robustness S low}
- Done well: the ledger reader is a pure copy in `factory_records.py` with `sub_lines` pinned to `factory.py`'s version, and the `--confirmed` refusal covers both unknown and blocking ids.
- Ran, in the foreground: `pytest -n 4 tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py`, 160 passed. I did not run the whole suite.
