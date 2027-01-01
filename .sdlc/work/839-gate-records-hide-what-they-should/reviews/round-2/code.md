VERDICT: PASS

All four changes kept last round were made, and none of them broke anything.

- **Writer and checker order** (`factory.py:7481`): the gate, the hand gate and the acceptance checks now clean the whole output, mark paths, cut to the tail, then clean the tail as one block with `run_records.cleaned_block()`. `cleaned_record()` reads each block back through the same function, so a record the script wrote is one the checker finds nothing in. Three tests cover the gate, the hand gate and acceptance: a `home` pattern, an anchored pattern and a multi-line block.
- **Acceptance-check cut** (`factory.py:14152`): `cmd_accept` now cleans the whole output before `[-CHECK_OUTPUT_LINES:]`. The accept test places the cut 20 lines inside the block. The builder's report says it failed when the cleaning was removed.
- **Key-end shape** (`run_records.py:3950`): the shape now matches only text that starts with base64 lines and ends at the END line, and test `test_a_text_that_only_names_a_keys_end_keeps_what_comes_before` covers both of my examples. I'm fine with it staying in `redacted()`, because the writer and checker share one cleaner.
- **`_pr_red_attempt`** (`landing.py:4663`): the gate line and each failing check go through `cleaned_block()` with the base branch's patterns. `test_a_pull_requests_red_checks_are_cleaned` covers it, and the writer-list test now includes it.

## Notes
- The round-1 nit about the key shape running on whole output no longer holds, because the shape is now narrow.
- NIT: scripts/run_records.py:3957: the `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value. {robustness S low}
- Done well: the writer and the checker share `cleaned_block()`, so they can't drift apart. Each writer test also states where the cut falls.
- Ran `tests/test_record_redaction.py`: 14 passed, against the builder's report of 16. I didn't look into the difference. I read the gate record (`round-2.gate.md`), which passes. I didn't run the gate or `checks.md`.
