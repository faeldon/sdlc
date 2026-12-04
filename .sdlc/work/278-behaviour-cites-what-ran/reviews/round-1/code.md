VERDICT: PASS

I found nothing Critical or Required. The gate record shows `GATE: PASS`, and I ran no tests myself.

- **Brief:** `reviewer-behaviour.md` now says it twice. At the gate-record instruction, it says to run `cat` and cite it, or name the record in prose. At `## Evidence`, it says to cite only a command run in a shell, and that a file read with Read is named in prose, never as a `$ ` line.
- **Refusal wording:** `evidence_problems()` adds "if you read it with Read, it is no command: cite what you ran, or name the file in prose". It does so only when the never-run citation is a lone `cat`, `head`, `tail` or `sed -n` of a file (`_reads_a_file()`). What passes is unchanged, so 244's rule and 263's reading are untouched.
- **Tests:** One test covers the refusal wording. One pins the brief's two statements.
- **Decisions:** D1 (word the refusal by the command's shape, not by whether the session read the file) and D2 (no sentence in the builder's brief) are open defaults. Both are reasonable, so I raised no counter-decision.

## Notes
- NIT: tests/test_evidence_record.py:922: `gate, evidence = …` are used only as assert messages and read oddly. Drop the names, or give the assertions a plain message. {style S low}
- NIT: plugins/factory/scripts/factory.py:2500: `FILE_READERS` lists `cat`, `head` and `tail`, and `sed -n` is special-cased inline. A single tuple of prefixes would be simpler. {refactor S low}
- Done well: the refusal is worded by command shape, so the record's format stays as it was. The new test also checks that non-file commands such as bare `cat`, `sed 's/a/b/'` and piped `cat … | wc -l` keep the old wording.
- Ran: `git diff`, `git status`, and read the gate record's head. I ran no tests.
