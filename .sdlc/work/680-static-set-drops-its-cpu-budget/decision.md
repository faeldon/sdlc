DECISION: READY

**Why:** Tier 1 change 680 does what its intent asks. `BUDGET_S` and the CPU assertion are gone, and the renamed test still checks that the run passes exactly the tests in `STATIC`. Round 1's one kept finding was a stale line in `docs/CONTRIBUTING.md`, and round 2 fixed it. Both round-2 reviewers returned PASS, and the gate record says `GATE: PASS`. I ran no tests myself.

**Open items:** none. The only leftover is a minor docs nit in round 2 (the "about 2 s" and "about 1.5 s" figures differ). `findings.md` already marks it `minor`.

**Decisions to confirm:** none. There is no `decisions.md`, so no blocking decision or open default.

- SHOWN: round 2 changed no code or tests, only the one `docs/CONTRIBUTING.md` sentence. The change as a whole removes a timing assertion that failed under load. It keeps the half of the old test that can still fail.
- SHOWN: the "about 2 s" figure in `docs/CONTRIBUTING.md:207` and `check.sh:91` doesn't match the "about 1.5 s" in the `tests/static_gate.py` docstring. This is an expectation, not an asserted budget, and was weighed below the filing bar.

**For the person at ship:** look first at `tests/test_static_gate.py` (the renamed test) and `tests/static_gate.py` (`BUDGET_S` removed). Then look at the reworded sentence at `docs/CONTRIBUTING.md:213-214`. No published interface is touched, and `scripts/` doesn't change.

- IMPACT: none — only the tests' own harness and a contributor doc changed, and no host receives them.

`notes.md` doesn't exist, so there is no unticked item to give a disposition.
