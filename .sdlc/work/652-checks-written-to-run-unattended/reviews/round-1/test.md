VERDICT: PASS

I read the specification, the diff and the gate record. I ran no tests and no checks myself. The round gate (`./check.sh --round --remote`) is green: `build/round-1.gate.md` records `GATE: PASS`, Attempt 1, Exit 0.

## Notes

Requirement to test mapping (all covered):
- **R1:** `test_the_checks_templates_shapes_pass_the_read_only_list` takes every backticked command from the template's `sh` block prompt and asserts at least three. Each gets `None` from `read_only_command()`, and none contains `tr `. The builder pin test covers `builder.md`.
- **R2:** `test_the_prescribed_check_shapes_behave` covers the split phrase, an absent phrase, and the absence shape on a clean, a held and a missing file. It also pins why `! grep` isn't prescribed.
- **R4:** `test_snapshot_records_the_checks_the_read_only_list_refuses` covers the record, its removal after a rewrite, the ledger (`factory.vouched`) and a `checks.md` that won't read.
- **R5:**
  - `test_an_off_list_check_reads_fix_before_the_gate_and_after_it` covers a round that reads `fix` before the gate and with a green gate on record.
  - `test_checks_on_the_list_or_naming_the_base_read_gate` covers the on-list, `"$SDLC_BASE"` and hand-written cases.
- **R6:**
  - `test_an_off_list_check_is_told_once_and_the_run_goes_on` covers the prompt text, the told record, an edited command and the move to `gate`.
  - `test_a_red_gate_and_an_off_list_check_are_one_fix` covers the red-gate case.
  - `test_a_failed_fix_tells_nothing` covers a failed session.
  - `test_a_restarted_run_is_told_its_off_list_checks_again` covers a restarted run.
  - `fix-checks.txt` pins the prompt.
- **R7 and R10:** the `READ_ONLY_REFUSALS` table in `tests/test_train.py` gains the `$SDLC_BASE`, `tr … <`, `! grep` and `$(…)` cases, each with its refusal reason.
- **R8:** `test_precheck_runs_checks_in_the_prescribed_shapes` records `ran` true and `PASS`, and `_accept_state` reads `PASS`.
- **R9:** the `test_acceptance.py` table gains the `grep -qzE` row. The warning is asserted to name the new shape and not `tr -s`. `test_the_phrase_warnings_shape_passes_the_read_only_list` runs the shape through `read_only_command()`.
- **289 R15:** `test_a_check_joining_lines_survives_a_rewrap` is updated to the new shape.
- **R3 and R11:** these are the two sections of `checks.md`.

The two checks in `checks.md` I read, not ran:
- **The builder is told its checks must pass the read-only list:** the `grep -qzE` phrases on `builder.md` should pass once the paragraph is there and fail without it. Each uses a `[[:space:]]+` class, so a rewrap can't break it.
- **The docs name the off-list tell and no tr shape:** the `grep -cF`-style absence of `tr -s` is written as `grep -czE … | grep -qx 0`, which fails on a missing file. Each phrase is a short, whitespace-classed pattern. I expect it to pass and to fail on a revert.

Neither check writes to the tree.

- NIT: tests/test_defaults.py:318: the "at least three shapes" floor doesn't pin which shapes they are, but `test_the_prescribed_check_shapes_behave` selects the phrase and absence shapes by `-qzE` and `grep -cF`, so dropping one fails there {tests S low}
