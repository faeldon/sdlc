VERDICT: PASS

The new test is the only coverage of the Outcome's gate-red requirement, and it can fail. Without `pushed_leaks()` the `term` case would land through the remote stand-in, and the assertions on `Exit: leak`, `docs/guide.md:2` and the ejection would fail. The `clean` case proves the landing still goes through when no term is present.

Requirement coverage:
- **Scan reads pushed files outside change folders:** `tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate`, `term` case.
- **Gate is red with nothing run:** the same test asserts `remote-said` is absent from the record and `Exit: leak` is present.
- **Output names `<path>:<line>` and never the text:** the test asserts `TERM` is absent from both the record and the readings.
- **The way on points to the builder and offers no `defuse`:** the test asserts the "code or docs" wording and no `defuse`.
- **Without the term it lands:** the `clean` case, with the `Remote: land_remote` record.
- **The folder scan is unchanged:** the existing 484 leak tests, plus `tests/test_train_lifecycle.py`'s `train.leak_scan` state-reader row and the `_in_a_train` stand-in in `tests/test_factory_gate.py`.
- **Module surface:** `leak_scan` is added to `TRAIN_NAMES` in `tests/test_modules.py`.

## Notes
- The Outcome asks for the `DEFUSE` shapes as well as the terms. The scan reads only the main checkout's terms. The builder filed this as decision D1 (default, reason: spec) with options and a rationale. The rationale is sound: the remote runner already applies the shapes, and `tests/test_nothing_local.py` plants home paths on purpose. I treat D1 as the person's to confirm, not as a reason for CHANGES.
- NIT: tests/test_train.py:5458: the test has no case for a file that isn't UTF-8 text or one deleted by the change, both of which `pushed_leaks()` skips on purpose {tests S low}
- NIT: tests/test_train.py:5458: there is no case for a term in a file of a lower change in a stacked train {tests S low}
- No check in `checks.md`; none is needed.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round, exit 0).
- I ran `uv run --group dev pytest -q tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate`: 2 passed.
