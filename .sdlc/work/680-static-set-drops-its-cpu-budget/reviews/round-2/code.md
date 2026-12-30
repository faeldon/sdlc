VERDICT: PASS

The rework made last round's kept change. `docs/CONTRIBUTING.md:213-214` now says a test in the set takes no fixture (`static_gate.offenders()` refuses one), which keeps the set small. It adds that `tests/test_static_gate.py` checks the run passes exactly the tests `STATIC` names. That matches the code: `BUDGET_S` and the CPU assertion are gone, and the renamed test still checks the pass count against `len(STATIC)`.

I found nothing else to change. I only read the diff, the round-1 review and the gate record, and ran no tests.

## Notes
- Done well: the docs now match the code, and the change keeps the half of the old test that can still fail.
- `build/round-2.gate.md` records `GATE: PASS` (`./check.sh --round --remote`, scope round).
- Tests and commands I ran: none. I only ran read-only `grep`, `git status` and `git diff`.
