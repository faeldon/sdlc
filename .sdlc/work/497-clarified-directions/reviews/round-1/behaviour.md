VERDICT: PASS

I found no failures. The named tests for this change pass, and I expect all three checks in `checks.md` to pass.

## Notes
- **Spec path:** the spec names no command a person would run outside the tests. I ran the closest path, the named tests for the clarified form. They cover `tell --clarified` for a direction and for a finding, its refusals, and the mid-session person's-write. They also cover the ledger readers ignoring the sub-line, and `instruct --clarified` with its readers and its `status` and board output. Two runs passed: 29 tests across `test_supervisor.py` and `test_factory_decisions.py`, and 16 across `test_factory_edits.py`, `test_modules.py`, `test_status.py`, `test_board.py` and `test_factory_docs.py`.
- **Tests I ran:** I used `-k` to select only the clarified, instruction and direction-part tests. I did not run the whole suite. The round gate record, `build/round-1.gate.md`, is `GATE: PASS` for `./check.sh --round`.
- **Check 1, "The build skill offers a clarified text, asked and recorded":** I expect it to pass. I read the build skill's *A clarified text* section, and each pinned phrase is there (a few are split across lines, which the check's whitespace folding handles). The pinned `- [x] R<n> (person, direction): <their words>` line and "Never `Edit` `decisions.md` for a direction" (line 1136) are kept.
- **Check 2, "The queue's instructions take an approved wording":** I expect it to pass. *Words about the queue* in the skill and *Recording instructions* in `orienting.md` both carry the required phrases. That includes `.sdlc/reports/instruction-from.md`, `instruct --clarified`, and the one-dialog wording.
- **Check 3, "The docs name the clarified form":** I expect it to pass.
  - **README:** both sections name `CLARIFIED FROM`, `--to direction --clarified`, `clarified_from` and `instruct --clarified`.
  - **REFERENCE:** *A factory run's words mid-run* names the sub-line and the `"clarified_from"` key.
  - **`builder.md`:** *The person's direction* names `CLARIFIED FROM`.
  - **FEATURES:** the `tell` and `instruct` entries each match once, so the count is 2.
  - **Old refusal wording:** the old "with no words or words over more than one line" is gone from the README and REFERENCE.
- **Not run:** the `checks.md` commands, as instructed.
- **First attempt:** my first pytest attempt exited 75 because the machine's slots stayed short, so it never ran. I reran it and it passed.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_supervisor.py tests/test_factory_decisions.py -k "clarified or instruct" 2>&1 | tail -15
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_modules.py tests/test_status.py tests/test_board.py tests/test_factory_docs.py -k "clarified or instruction or direction_part" 2>&1 | tail -15
```
