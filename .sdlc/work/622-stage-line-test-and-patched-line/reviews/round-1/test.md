VERDICT: PASS

I made no changes. Both fixes are tested, and the three tests I ran passed: the new `test_land.py` test and the two `[bash]`-style parametrisations of `test_every_captured_run_leaves_one_stage_line` that ran.

## Notes
- **Race fix, `tests/test_machine.py`:** the stopped call's pipeline is now `set -e; true | false`. `true` writes nothing, so it can't die of a broken pipe and exit 141. The test's expected first line (`<key>` or `<key> 0 1`) is unchanged. It still fails if the capture goes missing or doubles, because the exact stage-line count is still asserted.
- **Gate round, `tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person`:**
  - It builds a real ask record with `CAUSE: gate` and a `GATE:` line.
  - It asserts the exact paragraph, `the landing gate (… attempt 2)`, and that "person" is absent.
  - That paragraph would have read `the person's words` before the change, so the test fails without it.
- **Person's words, same test:** a round with a `DIRECTION` still reads `R1: say more`, so that behaviour is pinned.
- **Parsing:** `_patched_line` reads `ask["cause"]` and `ask["gate"]` (`file` and `attempt`), the keys `read_patch_ask` returns (`factory.py:4463-4472`). I checked this against the real parser, not a stand-in.
- **Untested branch:** the non-gate fallback ("the landing's <cause>" or "no recorded cause") has no test. This is optional, so I'm not raising it as a change.
- **Gate record:** `build/round-1.gate.md` is PASS on `./check.sh --round --remote`, attempts 1 and 2. I did not run the gate.
- **Checks:** this change has no `checks.md`.

- NIT: tests/test_land.py:2222: the non-gate fallback (a non-gate cause, or none recorded) in `_patched_line` has no test {tests S low}
