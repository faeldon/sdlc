VERDICT: PASS

The repro from the intent is now refused, and ordinary comments still pass. I read the whole diff against `b0ff63e`. It touches `_simple_commands()` and `read_only_command()` in `plugins/factory/scripts/landing.py`, plus tests in `tests/test_train.py`.

- **Repro:** `true # it's` / `rm -rf x` / `# '` is refused, naming `rm`. The new refusal cases also cover a `"` in the comment, a comment after `&&`, a comment with no trailing newline, a tab before the `#`, and `\r\n` line endings.
- **Ordinary comments:** `grep -q keep README.md # the keep line` passes. So do `a#b` inside a word and `'# keep'` inside quotes.
- **Nothing that was refused now passes:** `read_only_command()` now also reads the text with comments kept as text, so a check refused for its comment's words, such as `# not /etc/passwd`, stays refused. Tests pin this.
- **Behaviour you might not expect:** the open Windows question is settled in the code. A comment ends at `\n`, so `\r\n` is handled, with the `\r` left in the comment.
- **Decisions or preexisting failures:** none.

## Notes
`checks.md` doesn't exist for this change, so there are no acceptance checks to read.

The gate's record, `build/land-6.gate.md`, is `PASS` with `Tree: unchanged`. I did not rerun the gate. I ran only the tests for this change, which passed (119).

## Evidence
$ uv run --group dev pytest tests/test_train.py -q -k "read_only or simple_commands" -n 2
(119 passed)
