VERDICT: PASS

Deleting `round-check.sh` is the whole change, and it matches the intent.

- **What changed:** `git diff` shows only the deletion of `round-check.sh` (7 lines).
- **Remaining mentions:** `git grep "round-check"` finds only what the Outcome allows:
  - sample strings in `tests/test_holding.py` and `tests/test_modules.py`;
  - the quoted evidence in `tests/fixtures/evidence-327-behaviour*.md`;
  - the register's prose in `.sdlc/work/inbox.md`.
- **Config:** `.sdlc/config.toml` has no `round_check` line, so no gate runs the file.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, exit 0.

## Notes
- This is a Tier 1 change, so there is no `spec.md`. I reviewed against the intent's Outcome and Constraints.
- I ran no tests or commands beyond reading files, `git diff`, `git status` and `git grep`.
- I did not verify that each sample string is untouched. Only the deletion is in the diff, so none was edited.
- Done well: the change is minimal and it leaves the plugin's `commands.round_check` feature alone, as the Constraints require.
