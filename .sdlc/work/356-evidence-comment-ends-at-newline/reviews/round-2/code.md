VERDICT: PASS

## Notes

- **Kept change, done:** `_part_run()` (`plugins/factory/scripts/evidence.py`) now skips a call only when its one part is its whole text. A single command with a comment before or after it is matched as a part and takes the call's exit, so the builder's exit rule still holds. The behaviour reviewer's finding at the same line is answered by the same fix.
- **Tests, done:** `test_a_command_after_a_comment_line_counts_as_run` covers a comment line above the command, a trailing comment and a comment line after it. Each is checked with exit 0 (counted, for both builder and behaviour check) and exit 1 (red for the builder).
- **What else the new condition matches:** a call such as `python3 x;` now also matches as a lone part. It ran that command and its exit is the call's, so nothing that didn't run is counted.
- **Done well:** the condition compares the part with the echo-stripped call text instead of adding a comment-specific flag. A call the script keeps whole is still skipped, and the `_part_run()` docstring says which case is which.
- **Gate:** `build/round-2.gate.md` records PASS (`./round-check.sh`, `Scope: round`, exit 0). I didn't run the gate or the full suite.
- **What I ran:** `git status`, `git diff`, and these named tests, which gave 3 passed:
  `PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_comment_ends_at_its_newline tests/test_evidence_record.py::test_a_command_after_a_comment_line_counts_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts`
