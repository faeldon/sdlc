Both reviewers were right: a call holding one command plus a comment still read as never run. That's fixed now. All 707 tests in the seven test files that touch the evidence check pass, and ruff check and format are clean. I didn't run the full suite.

- **KEPT (code):** in `_part_run()` (`plugins/factory/scripts/evidence.py`), the `len(parts) < 2` skip is now the fix the reviewer proposed. A call is skipped only when its single part is its whole text, with any echoed exit removed first. When `command_parts()` removed a comment, the one part left is matched and takes the call's exit, so the builder's exit rule still applies. I updated the docstring.
- **KEPT (code), the tests:** `test_a_command_after_a_comment_line_counts_as_run` now covers three single-command calls: `# probe\npython3 x`, `python3 x  # probe` and `python3 x\n# done`. Each is cited as `python3 x`:
  - With exit 0 it reads as run, for the builder and for the behaviour check.
  - With exit 1 the builder gets "its last run exited 1".

  Before the fix this test failed on the first of these cases with "the session never ran it", the reported failure.
- **KEPT (behaviour):** the same fix and tests cover all three calls the behaviour reviewer listed.

`plan.md` doesn't exist (Tier 1). `notes.md` is unchanged: the blank-line follow-up is still open, and the default decision from round 1 still stands. I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_land.py tests/test_modules.py tests/test_records_ledger.py tests/test_round_tests.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
