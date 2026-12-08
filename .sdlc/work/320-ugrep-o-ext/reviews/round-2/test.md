VERDICT: PASS

## Notes

- **The kept change was made.**
  - `"--from"` is now in `GREP_REFUSED_LONG`.
  - The comment above the set and the refusal message both say it reads file names from a file.
  - `READ_ONLY_REFUSALS` has `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`, plus the space-separated `ugrep --from names.txt keep`.
- **The new cases can fail.** Without `"--from"` in the set, none of these commands names an outside path, so `read_only_command()` would return None and the assertions would fail. I got this from reading the code; I didn't revert and rerun it.
- **The reworded message is pinned.** The exact-message assertion for `--config` matches the new text.
- **Gate:** `build/round-2.gate.md` records `Verdict: PASS`, `./check.sh`, exit 0, tree unchanged. The last 80 lines it keeps show only plugin validation, so it gives no pytest count.
- **Named run:** `uv run --group dev pytest tests/test_train.py -q -k "test_read_only"` gave 93 passed and 153 deselected.
- **Checks:** I saw no `checks.md` in the change folder.

- NIT: tests/test_train.py:3379: no case refuses `grep --from=names.txt keep`, the "grep that is really ugrep" path; if the `--from` refusal were narrowed to `ugrep` alone, no test would fail {tests S low}
