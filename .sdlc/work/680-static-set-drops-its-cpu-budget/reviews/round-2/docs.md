VERDICT: PASS

The kept change is done. `docs/CONTRIBUTING.md:213-214` now ends with the sentence the arbiter quoted. A grep of the repo, apart from `.git` and `.sdlc/work`, finds no `BUDGET_S` or "under 5 s" left.

## Notes
- NIT: docs/CONTRIBUTING.md:207: it says the static tests take "about 2 s", while `check.sh:91` also says "about 2 s" and the `tests/static_gate.py` docstring says "about 1.5 s". The figures differ and this is only an expectation, not an asserted budget. {docs S low}
- Done well: the rework made the wording match the diff. It also names `static_gate.offenders()` and `tests/test_static_gate.py` as the checks that hold the set to its definition.
- I read `docs/CONTRIBUTING.md` (lines 200-215), the head of `tests/static_gate.py`, `check.sh` and a grep for the removed budget. I did not re-read the other docs (`AGENTS.md`, `README.md`, `docs/REFERENCE.md`).
