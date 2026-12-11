VERDICT: PASS

Every requirement from R1 to R10 has a test that fails without it. R11 rests on the gate record.

- R1 is covered by `test_the_named_code_lives_in_its_module[holding]` and `test_the_hold_lives_in_holding`. The second also asserts `tests/test_factory.py` is gone and `tests/test_holding.py` exists, which covers R6's file check.
- R2 is covered by `test_the_line_between_script_and_module_holds[holding]`. The other factory pairs now list `HOLDING_PY` among their siblings.
- R3 is covered by `test_the_hold_command_stays_a_factory_command`. It checks `HOLD_STAYS` is defined in `factory.py` and not in `holding.py`, `COMMANDS["hold"].run is factory.cli_hold`, the help line, and the six arguments.
- R4 is covered by `test_holding_defines_no_constant`, which asserts the module's only top-level assignment is `factory = None`. `test_the_hold_records_names_stay_pinned` checks `HELD`, `HELD_RE`, `APPROVES_RE` and `RELEASED_RE` stay in the compared set.
- R5 is covered by `holding` entries in all five checks: loaded by path, bound live, reads nothing while loading, never loads `sdlc.py`, and `FACTORY_SCRIPTS`.
- R6 holds. I checked the diff with renames detected, and `tests/test_factory.py => tests/test_holding.py` shows as a rename. `test_holding.py` has 45 tests, as the spec says. Moved names are now reached as `factory.holding.<name>`, and the pause stand-in is `monkeypatch.setattr(factory.holding, "_pause", ...)`. The other changed lines in the renamed file are re-wraps and `# fmt: skip` realignments from the longer names, with no assertion changed.
- R7 holds. The `landing.py` diff is confined to `released_by()`, five `factory.holding.` reads, one of them wrapped.
- R8 is covered by `test_the_holding_docstring_holds_the_rules`, which folds whitespace and checks every phrase the spec lists.
- R9 is covered by `test_the_docs_point_to_the_holding_module`. It also fails if a doc names a function `holding.py` defines, other than `waits_on` and `spend_hold`.
- R10 holds. `holding.py` is in `tests/test_windows.py`'s `SCRIPTS` and in `.sdlc/function-heat.py`'s `FILES`. `tests/test_function_heat.py::test_heat_reads_every_factory_module` exists.
- R11 rests on `build/round-1.gate.md`, which records `GATE: PASS`, `./round-check.sh`, `Scope: round`, exit 0. Its quoted output shows no pytest summary line, so I couldn't read a test count from it.

## Notes
- No acceptance checks: the change has no `checks.md`, and none is needed. Everything is covered by suite tests.
- Well covered: the module's boundary tests are modelled on `parking`'s, and the existing behaviour tests all carry over.
- Test command run: `uv run --group dev pytest -q tests/test_modules.py -k "holding or hold"`, 29 passed.
- NIT: tests/test_holding.py: several `# fmt: skip` continuation lines were re-aligned only because the names got longer, which makes the rename diff noisy {style S low}
