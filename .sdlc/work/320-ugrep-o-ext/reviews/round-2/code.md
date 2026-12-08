VERDICT: PASS

## Notes

- **Kept change:** it was made in full.
  - `"--from"` is now in `GREP_REFUSED_LONG`, so it is refused for both `ugrep` and `grep`.
  - The comment above the set and the refusal message both say it reads file names from a file.
  - `READ_ONLY_REFUSALS` has both requested cases, `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`. It also covers the space-separated `--from names.txt`.
  - The test that pins the `--config` message was updated to the new wording.
- **Rework:** I found nothing it broke. It only adds one refused option and changes the message.
- **Done well:** the third case, with the value as a separate word, covers a form the finding didn't ask for.
- **Gate:** `build/round-2.gate.md` records PASS for `./check.sh` (exit 0). The part of the record I read shows no test count.
- **What I ran:** `uv run --group dev pytest tests/test_train.py -q -k read_only_command`, with 93 passed. `ugrep` isn't on this shell's PATH, so I didn't re-check ugrep's own behaviour this round.
