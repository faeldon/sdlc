VERDICT: CHANGES

- CHANGE: [contract] plugins/factory/scripts/landing.py:1133: admitting `ugrep` also admits `ugrep --from=FILE`, which reads the names of the files to search from FILE. A list inside the checkout, or stdin, can name any file outside it, and the path rule never sees those names. `read_only_command()` returns None for both `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`. With ugrep 7.8.4, `--from=-` fed `/etc/hosts` printed that file's lines. This breaks the intent's contract that the list never admits a command that reads outside the checkout. Add `"--from"` to `GREP_REFUSED_LONG`, which also covers a `grep` that is really ugrep. Make the refusal message and the comment above the set say it reads file names from a file. Add refusal cases to `READ_ONLY_REFUSALS` in `tests/test_train.py` for `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`.

## Notes

- **D1 (`ugrep` only, `ug` refused):** I agree with the default. ugrep's own help says `ug` loads `.ugrep` automatically.
- **Same gap under `grep`:** `grep --from=names.txt keep` already passed before this change, and it matters only where `grep` is really ugrep. The fix above closes it too, so I haven't filed it separately.
- **Abbreviated long options:** ugrep 7.8.4 rejects `--fro=`, `--filte=` and `--confi`, so exact-name matching in `GREP_REFUSED_LONG` is enough.
- **Done well:** only the bare command word counts as proof, and nothing is run to decide. The tests cover the near misses, such as an `S` glued after `-O`, `ugrep` called by full path, and `grep -O` dressed up to look like ugrep.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh` (exit 0). The part of its output I read shows no test count.
- **What I ran:**
  - `pytest -q -p no:cacheprovider tests/test_train.py -k read_only_command`: 90 passed.
  - Direct calls to `read_only_command()` on the commands above.
  - The ugrep embedded in the `claude` binary, for its help, the `--from=-` read and the abbreviation checks.
