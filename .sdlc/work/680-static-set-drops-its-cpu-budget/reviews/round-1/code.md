VERDICT: PASS

I found nothing that needs changing. I read the diff and the intent, plus the builder's report, the gate record and `checks.md`. I didn't run any tests myself.

- **Intent:** there is no `spec.md`, because this is Tier 1, so I reviewed against the intent's Outcome.
  - `BUDGET_S` and its comment are gone from `tests/static_gate.py`.
  - `os.times()` and the `cpu < BUDGET_S` assertion are gone from the test.
  - The test is renamed to `test_the_set_s_run_passes_and_holds_exactly_the_set`. It still runs `pytest --static` in its own process, and it checks that the run passed and that exactly `len(STATIC)` tests passed.
  - `offenders()`, `STATIC` and their tests are untouched.
  - Both module docstrings now say that `offenders()` is what keeps the set small.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round --remote`, scope round). I didn't open the builder's evidence record (`build/round-1.evidence.md`) to cross-check the report's commands against it.
- **Acceptance check:** the one check in `checks.md` is the right kind, since only putting the constant or the old test back could fail it. I didn't run it.
- **Remaining mentions:** a grep outside `.sdlc/work/` (the intent, the inbox entry and the report) finds no `BUDGET_S` left.

## Notes
- Done well: the change is small, and it kept the useful half of the old test (the check that the set is exactly `STATIC`). The builder also showed that half can still fail, by breaking `keep()` and getting 7 passed against 8.
- Tests and commands I ran: none. I read the gate record and the report only.
