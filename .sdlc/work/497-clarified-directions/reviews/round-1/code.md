Confirmed: the walk treats a blank line as part of the indented run.

VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:8867: `cmd_tell` finds the end of a finding's indented run with `lines[end][:1].isspace()`. A blank line (`"\n"`) counts as whitespace, so with a blank line between ledger entries the `  - CLARIFIED FROM:` line lands after the blank line, just before the next entry. It is no longer under its own finding. I ran the loop on `[D1, OPTION, "\n", D2]` and it stops at index 3, after the blank, not index 2. Fix: stop at the first line that is blank or isn't indented (for example `lines[end].startswith((" ", "\t"))`). Add a `test_tell_answers_a_finding_with_a_clarified_text` case with a blank line after the finding. R2 requires the sub-line to be last in that line's run of indented lines.

## Notes
- Correctness: R1, R3, R6, R7 and R8 have code and tests in the diff. The round gate record is PASS. I read the diff but didn't run the new tests individually. A `tell`/`instruct` run to check the blank-line case failed to start because the machine's slots stayed short.
- Done well: both refusal helpers (`_tell_from`, `_instruction_from`) give a message that says how to fix the reply. The pinned `factory_records.py` copies and `read_instructions` handle old rows with no `clarified_from`.
- NIT: scripts/board.py:43: the docstring says the page doesn't show `clarified_from`, though the intent lists the board among the readers. That is fine, since it only needs to read the line, but the board test could assert the key is present. {tests S low}
