VERDICT: PASS

All four kept changes are done, and the nit is too. I ran `tests/test_record_redaction.py` in the foreground with two workers: 14 passed.

`run_records.cleaned_block()` is the one cleaner for the writers and for `cleaned_record()`. It cleans the tail as a single block, after the placeholders and the cut.

- **Writer and checker order** (`factory.py:7481`): done. The gate, the hand gate (`cmd_gate`) and the acceptance checks clean the whole output, mark paths, cut, then run `cleaned_block()`. `Fallback:` reasons and `- problem:` lines go through `output_text()`. `test_a_written_tail_is_one_cleaning_would_not_change` and the `test_a_gate_record_is_one_the_checker_finds_nothing_in` tests (gate and hand gate) cover this. Both use `home` and anchored patterns.
- **Acceptance output cut before cleaning** (`factory.py:14152`): done. `cmd_accept` cleans the whole output with `_redact_at()` before the `[-CHECK_OUTPUT_LINES:]` cut. `test_an_accept_record_is_one_the_checker_finds_nothing_in` puts the cut 20 lines inside a confidential block. The builder's report says it failed when that cleaning was removed.
- **Broad PEM END-line shape** (`run_records.py:3950`): fixed differently from my suggestion. The shape now matches only text that starts in a key's base64 body. It stays in `redacted()` instead of moving to `cleaned_record()`. The reason is sound: writer and checker now share one function, and the narrower shape no longer hides the `endswith('-----END …')` assertion or the `grep` example. `test_a_text_that_only_names_a_keys_end_keeps_what_comes_before` covers both.
- **`_pr_red_attempt()` uncleaned** (`landing.py:4663`): done. The red attempt's lines go through `cleaned_block()` with the base branch's patterns. `test_a_pull_requests_red_checks_are_cleaned` checks that a listed check name comes out `<redacted>`, the record is still vouched for, and `forbidden_lines()` is empty.
- **Nit** (`test_record_redaction.py:169`): done. `test_every_writer_of_command_output_cleans_it` now asserts its search finds every known writer. It also covers `busy_of`, `_pr_red_attempt` and `cmd_accept`.

## Notes

- **Gate:** `build/round-2.gate.md` is green (`./check.sh --round --remote`, `Scope: round`, exit 0). I did not run any gate or the whole suite myself.
- **Acceptance checks:** this change has no `checks.md`, so there were none to read.
- **Break-and-revert runs:** I did not repeat them. They come from the builder's report and its evidence record. The report says seven breaks failed their tests, and the builder's notes say each break was undone.
- **Reply readers:** the change's credential and redact shapes are tested on invented replies only. I raise no finding, because the rework added shapes for the real forms the last round named: a PEM block, a cut PEM body and a pattern that matches a placeholder.
- **Well covered:** each of the four writers has its own test that fails without the fix: the gate, the hand gate, accept on the factory side and on the sdlc side, and the PR red attempt.
