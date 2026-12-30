VERDICT: CHANGES

- CHANGE: [context] docs/CONTRIBUTING.md:213: It says `tests/test_static_gate.py` "holds the set's run under 5 s". The diff removes that assertion and `BUDGET_S`, so the line is now false. Replace the end of the sentence: "A test in the set takes no fixture (`static_gate.offenders()` refuses one), which is what keeps the set small, and `tests/test_static_gate.py` checks that its run passes exactly the tests `STATIC` names."

## Notes
- NIT: check.sh:91 / docs/CONTRIBUTING.md:207: docs: both give a timing ("about 2 s"). This is an expectation, not an asserted budget, and the docstring in `static_gate.py` says about 1.5 s, so the figures differ. {docs S low}
- Done well: the two module docstrings were rewritten to say what keeps the set small now, and no `BUDGET_S` reference is left in the code.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (by grep for the static set and the budget), plus check.sh, the intent and the diff. AGENTS.md's "the budgets" means the skills' budgets, so it is still true.
