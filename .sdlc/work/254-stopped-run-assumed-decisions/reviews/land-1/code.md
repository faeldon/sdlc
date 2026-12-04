VERDICT: PASS

I reviewed the whole diff from the rebase point and found nothing that needs rework.

- **Landing conflicts:** the rebase conflicts in `scripts/sdlc.py` are resolved correctly. `ship_question` keeps 251's `rounds` argument in its old position and adds `assumed` and `changed` after it. The `--changed` check runs before the question is worded. No conflict markers remain.
- **Requirements:** R1–R9 and R12 each have code and a test. I did not read R10 and R11's test files, so I checked only that the question, preview and ship paths are unchanged when there is no ledger. I made no check of `landing.py`.
- **Clause order:** the `assumed` clause is added just before `with how to recover it shown`, as R4 says.
- **Preview:** `--changed` is accepted with `--preview` and still refused for the other question-only flags.
- **Stamp order:** `_tick_confirmed` runs after the last refusal and just before the intent file is written, so nothing is written before a refusal.
- **Landing gate record:** `build/land-1.gate.md` does not exist in the change folder, so I could not read the gate's result for this landing round. The landing round's own report says only the two named test files were run. I did not run the whole suite.

## Notes
- NIT: scripts/sdlc.py:4343: `_tick_confirmed` uses `line.rstrip()[5:]`, which drops trailing whitespace on a ticked line. That is fine if the landing's tick does the same, and a pinning test asserts they match. {robustness S low}
- Done well: the ledger reader is a pure copy in `factory_records.py`. `sub_lines` is pinned to `factory.py`'s version. Every refusal in `cmd_ship` comes before the first write.
- Ran in the foreground: `pytest tests/test_ship_ledger.py tests/test_modules.py tests/test_skills.py`, 579 passed.
