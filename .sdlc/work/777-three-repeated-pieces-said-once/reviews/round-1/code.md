VERDICT: PASS

## Notes

I found no Critical or Required problems, so the verdict is PASS. Each of the three pieces does what the intent's Outcome asks.

- **One rename.** `closing._ids_renamed()` now does the one-pass rename. Close's held entries reach it through `_renamed()`, and the record's added entries and other files reach it as `sdlc.closing._ids_renamed` in both places. The empty-map guard stops `_ids_named()` from building an empty pattern that would match everything. Close's refusal filter only uses `_ids_named()` when `refused` is non-empty, so it is safe too. How each caller picks a new id hasn't changed: the `given` and fresh logic is untouched.
- **Cost rows.** `cost_rows()` now hands the file's bytes to `parse_costs()`. A line holding `\xff` makes `json.loads(bytes)` raise `UnicodeDecodeError`, which is a `ValueError`, so the line is skipped. The old `read_text()` would have raised instead, so the new test does fail on the old code. All three callers (`purpose_of`, `session_moves`, `trial`) take the rows as they did before.
- **The `(supersedes D<n>)` read.** I checked the intent's claim that this can't matter by reading both copies of `unbuilt_answers()`:
  - A changed default goes down the `changed_default` branch and never reaches `built_after_raise()`.
  - A builder's kept default stops at `else: continue`.
  - A non-builder source returns False, because of `AttributeError` in the factory and `fullmatch` in core.

  So only blocking lines reach the comparison, and taking the strip out changes nothing else. D6, the fixture's supersedes default, still reads `changed` through the 760 path, and the expected list is the same as before.
- **The record's callers.** The two calls in `land_record.py` are covered by the existing behaviour tests plus the structural grep in `checks.md`, which only putting back a second copy could fail. That's acceptable under the `checks.md` rule. I read the check and didn't run it.

What's done well: the build report shows each new test failing when its code was broken back on purpose, one break per test. The diff also removes the inline comment in `land_record.py` without adding a new one.

- NIT: tests/test_board.py:433: the name `test_the_factorys_cost_rows_are_the_one_parsers` reads oddly; `test_the_factorys_cost_rows_are_parse_costs_rows` says what it holds {style S low}
- NIT: scripts/closing.py:1051: `_ids_renamed()`'s docstring lists its callers, which will go stale when a third one comes along; the "one pass" constraint is the part worth keeping {docs S low}

**What I ran:** the four tests by name, in the foreground: `test_board.py::test_the_factorys_cost_rows_are_the_one_parsers`, `test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`, `test_register_lands.py::test_ids_are_renamed_in_one_pass_by_one_function` and `test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`. All 4 passed. I read the gate record `build/round-1.gate.md` (PASS, `Scope: round`) and didn't run the gate.
