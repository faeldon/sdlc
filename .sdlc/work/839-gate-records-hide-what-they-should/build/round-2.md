# Round 2 report: 839, gate and acceptance-check records hide credentials and the repo's listed patterns

All four kept changes and the nit are fixed. The full gate (`factory.py check 839`) passed on the remote, and no code was edited after it. Still uncommitted.

## The kept changes

- **The writer and the checker clean in different orders** (`factory.py:7481`). Each writer now hides what the checker would, in the checker's own order:
  - The gate, the acceptance checks and the hand gate still clean the whole output first. They then mark paths, cut to 80 lines, and clean the kept lines again as one block with the new `run_records.cleaned_block()`. `cleaned_record()` reads each block back through that same function.
  - `Fallback:`'s reason and the `- problem:` lines go through the new `run_records.output_text()`: cleaned, paths marked, cleaned again.
  - So a pattern that matches a placeholder such as `<home>`, or one anchored at the start of the kept lines, is hidden by the writer. `forbidden_lines()` never finds anything in a record the script just wrote.
- **Acceptance-check output was cleaned only after `sdlc.py accept` cut it to 40 lines** (`factory.py:14152`). `cmd_accept()` now cleans the whole output first, using `_redact_at()` with the base branch's patterns, then cuts.
  - A listed block or key that the cut falls inside is now hidden whole.
  - The comment in `_accept_attempt()` now says what really happens.
- **The cut-key shape hid text that only named a key's end line** (`run_records.py:3950`). The shape now matches only text that starts in a key's base64 body, lines of base64 and nothing else, up to the end line.
  - A failing test that prints `assert out.endswith('-----END RSA PRIVATE KEY-----')` keeps its FAILED lines and traceback.
  - `grep -c -- '<end line>' key.pem` is kept as `grep -c -- '<redacted>' key.pem`.
  - The reviewer suggested applying the shape only in `cleaned_record()`. I kept it in `redacted()` instead: writers now clean their tail with the same function the checker uses, so the two must agree, and the narrower shape no longer breaks either example.
- **The pull request's red attempt wasn't cleaned** (`landing.py:4663`). `_pr_red_attempt()` now writes its lines (the gate line and each failing check's name, state and link) through `cleaned_block()` with the base branch's patterns.
  - A new test shows a check name matching a listed pattern comes out as `<redacted>`, the record is still vouched for, and `forbidden_lines()` finds nothing.
  - That item is gone from `notes.md`.
- **Nit: the writer search could lose a writer without failing** (`test_record_redaction.py:169`). The test now first asserts its search still finds every known writer.
  - Each writer that cuts to 80 lines must call both `redacted(` and `cleaned_block(`.
  - The test now also covers three writers that make no such cut, each by the cleaner it calls: `busy_of`, `_pr_red_attempt` and `cmd_accept`.

## Tests added or rewritten

- `tests/test_record_redaction.py`:
  - `test_a_text_that_only_names_a_keys_end_keeps_what_comes_before`: the reviewer's two examples.
  - `test_a_written_tail_is_one_cleaning_would_not_change`: the writer's steps, with a `home` pattern and an anchored pattern, leave a record `cleaned_record()` doesn't change, and a reason `output_text()` cleaned stays as it is.
  - `test_a_pull_requests_red_checks_are_cleaned`.
  - `test_every_writer_of_command_output_cleans_it`, rewritten for the nit.
- `test_a_gate_record_is_one_the_checker_finds_nothing_in` (in `test_factory_gate.py`) and the same for the hand gate (in `test_hand_gate.py`). The patterns are the base branch's: `(?i)\bhome\b`, `^tail-start` and a multi-line `BEGIN-CONFIDENTIAL…END-CONFIDENTIAL`. The output is a 62-line confidential block, then 80 lines starting with `tail-start` and ending with a path under the home directory. The records hold none of those and `forbidden_lines()` is empty.
- `test_an_accept_record_is_one_the_checker_finds_nothing_in` (in `test_land_checks.py`): the 40-line cut falls 20 lines inside the confidential block.
  - Because the block is cleaned first and becomes one line, `tail-start` no longer starts the text and is rightly kept. The test asserts that.
  - The shared helpers live in `tests/factory_helpers.py`: `EDGE_TOML`, `edge_output(kept, inside)` and `assert_edge_clean()`.

## Proving each test can fail

Each break was undone with Edit and its test run green again.

- **Gate:** dropped `cleaned_block()` from `_gate_step()`. The gate test failed: "the record holds tail-start".
- **Accept, factory side:** dropped it from `_accept_attempt()`. The accept test failed: "the record holds `<home>/file`".
- **Hand gate:** dropped it from `cmd_gate()`. The hand-gate test failed on `tail-start`. The writer-list test also failed: "scripts/sdlc.py's cmd_gate doesn't clean".
- **Pull request:** dropped it from `_pr_red_attempt()`. Its test failed with `widget-42` in the record.
- **Key shape:** put the broad shape back. The end-line test failed: everything before the end line became one `<redacted>`.
- **Reason:** removed `output_text()`'s second cleaning. The written-tail test failed: `at <<redacted>>/x` against `at <home>/x`.
- **Accept, sdlc side:** removed the cleaning before `sdlc.py accept`'s 40-line cut, with every other break restored. The accept test failed: "the record holds confidential-line".
  - The first version of this test didn't catch it, because its block sat wholly above the cut. I moved the cut inside the block (`inside=20`) before this run.

No new decisions. `notes.md` keeps one unticked line: `_accept_attempt()` still makes one extra `git show` per run.

## Evidence

- `uv run --group dev pytest -q -n 1` over `tests/test_record_redaction.py`, `test_failed_gate.py`, `test_hand_gate.py`, `test_land_checks.py`, `test_factory_park.py`, `test_evidence_record.py`, `test_modules.py`, `test_factory_loop.py`, `test_round_gate.py`, `test_feature_map.py`, `test_land_pr.py` and `test_acceptance.py`: 1155 passed, 1 failed.
  - The failure was the accept test's wrong `tail-start` expectation.
  - After fixing it, the three checker-agreement tests: 3 passed.
- The seven breaks run together: 7 failed, each on its own assertion. The sdlc-side break run alone, after the test fix: 1 failed, on `confidential-line`.
- `test_record_redaction.py`: 13 passed, then 16 with the gate and accept tests added. `test_feature_map.py` and `test_factory_docs.py` after the README edit: 59 passed.
- `ruff check .`: all checks passed. `ruff format --check .`: 574 files already formatted.
- `factory.py check 839`: "Remote gate passed: run 53174323960" and "✔ Validation passed".
- `git log -1` is still `3dcb5903b`, so nothing was committed.
