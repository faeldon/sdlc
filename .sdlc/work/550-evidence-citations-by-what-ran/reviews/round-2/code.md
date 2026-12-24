VERDICT: PASS

The change kept from round 1 was made. In `_run_in()`, several commands in a row inside a longer call now count as told only when the call tells the exit of the last stage of every one of them. Otherwise the citation stops as `part-run`. A known-red last command stays red. `test_a_row_is_told_only_when_each_of_its_commands_is` covers the three calls I raised. I found no new way for the builder's rule to pass a command that failed or never ran.

The spec's Design sentence that says the last command's exit decides is already on the ledger as D2, with the builder's finding, so I don't raise it again.

## Notes

- NIT: plugins/factory/scripts/evidence.py:1010: a citation with two leading `cd`s (`cd a && cd b && X && Y`) is never read as its commands. The form left after dropping one `cd` still matches `LEADING_CD_RE`, so `_chain` is skipped, although R4 and the Design say a non-leading `cd` is a command like any other. It only refuses, never passes wrongly. {robustness S low}

This nit is still true. The line that skips `_chain` is now line 1015.

**Done well:** the new test checks each shape under both the builder's rule and the behaviour check's. It also pins that a whole call keeps its own exit and that an older green run doesn't clear a known-red one.

**What I ran:** I ran eight named tests in `tests/test_evidence_record.py` (`-n 2`, selected with `-k`), and all passed. These are the new row test and the tests for R1–R6 and R9. I did not run the gate or any `checks.md` section. The round-2 gate record shows PASS with `Scope: round`.
