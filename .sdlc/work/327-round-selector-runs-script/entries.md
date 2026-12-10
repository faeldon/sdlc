# 327-round-selector-runs-script — entries

## [2026-12-10-8] [idea] Skip a docstring-only or comment-only diff to a script in the round selector

Left undone by 327-round-selector-runs-script, carried forward when it shipped: a round whose
diff to a script changes only docstrings or comments still selects every test the changed
definitions' callers reach. 327's measurement shows the name graph (rule b), not rule (e), now
sets a script round's size: a function-docstring edit to `factory.py` selects 51 of 73 files.
See .sdlc/work/327-round-selector-runs-script/notes.md in its commit.
Theme: gate

## [2026-12-10-9] [nit] `_joined()`'s guard can still lose a path no single part of which names a script

Past 256 combinations, `.sdlc/round-tests.py`'s `_joined()` returns the product so far and each
side's strings unjoined, so `ROOT / "scripts" / "app.py"` with a many-valued `ROOT` gives
`"scripts"` and `"app.py"` but never `"scripts/app.py"`, and the test isn't picked; return
`out | {"--script"}` instead, which `_names_script()` reads as starting a script.

Theme: robustness
Paths: .sdlc/round-tests.py
Cost: S
Value: low
Raised by: 327-round-selector-runs-script (correctness)

## [2026-12-10-10] [nit] 327's notes.md rule (e) counts predate its F1 fix

327's notes.md gives rule (e)'s count as 15 and names five files it newly picks, measured before
its F1 fix, which also picks `test_autopilot` and `test_records_ledger` (17 on this repo).

Theme: docs
Paths: .sdlc/work/327-round-selector-runs-script/notes.md
Cost: S
Value: low
Raised by: 327-round-selector-runs-script (context)
