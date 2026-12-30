Nothing needed editing for D2: the code already does what you answered, so this patch round changes nothing.

- BUILT: D2: a replaced default shows who raised it in the ledger's own words, `(replaces D2, raised by code round 2; D1, raised by security round 1)`. That is `_assumed_shown()` in `plugins/factory/scripts/landing.py`, line 1204, built in round 1. Your answer confirms it, so I left the code, the tests and the change's folder as they were.

## Evidence

`uv run --group dev pytest -q "tests/test_land_question.py::test_an_assumed_default_names_each_line_it_replaced"`: 1 passed. That test checks the exact line shown at the landing for a two-step chain of replaced defaults. `grep -n 'raised by {r' plugins/factory/scripts/landing.py` found the wording at line 1204. `decisions.md` line 8 holds D2, ticked: `→ decided: the assumed default, confirmed`. I ran no git command and no full check, since the tree is the one round 1's green gate passed.
