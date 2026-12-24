VERDICT: PASS

## Notes

No findings and no nits. git and search commands were held back several times for lack of memory, but they ran in the end, and I reviewed the full diff.

**What is covered** (Tier 1, so the requirements are the intent's Outcome and Constraints):
- **The repro and its shapes:** `test_read_only_command` refuses the text from the intent, naming `rm`. It also covers these variants:
  - a comment on the last line with no newline
  - a `"` inside a comment
  - a comment after a tab, `;` or `&&`
  - a comment that starts the text
  - `\r\n` line endings, which answers the intent's open question
- **Ordinary comments:** `test_read_only_command_passes` covers a trailing comment, a comment on each of two lines, `#` inside a word and `#` inside quotes.
- **How the splitter reads `#`:** `test_simple_commands_reads_a_comment_as_the_shell_does` covers the separators, quoted and in-word `#`, and `\v`, which the shell doesn't treat as a blank.
- **Nothing refused before may pass now:** four cases cover a comment holding an open quote, a parenthesis, a second command and an outside path. They guard the second reading, which keeps `#` as text.

**Checks:** the change has no `checks.md`, so there was none to judge.

**Run:** the gate record shows `GATE: PASS` with `Scope: round`; its last 80 lines show no test count. I ran `uv run --group dev pytest -q tests/test_train.py::test_read_only_command tests/test_train.py::test_read_only_command_passes tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does`, which gave `118 passed in 70.85s`. I did not run the new cases against the old code. That they would fail without the change comes from reading them.
