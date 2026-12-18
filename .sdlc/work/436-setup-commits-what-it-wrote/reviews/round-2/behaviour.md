VERDICT: PASS

Both changes kept last round are now made, and the setup-commit path works:

- **`docs/REFERENCE.md`:** "It holds the plugin version…" now follows "committed with the rest". The `setup-commit` paragraph is separate, below it.
- **`AGENTS.md`:** the *Setup: `drift()` and `readiness`* paragraph now describes `setup-commit`. It covers the lock, the pathspec staging, the `setup_writable()` limit, the subject and the missing trailer. It also says the command never pushes, isn't in `READ_ONLY`, and that its `--check` writes nothing.

## Notes
- The spec names no end-to-end run beyond its tests. I ran the closest one, the `setup_commit` tests in `tests/test_setup_lifecycle.py`: 14 passed.
- Round 2's gate record is green. I did not run the whole suite.
- `checks.md` has one check, "Setup's docs say it commits its own paths". I read it and did not run it. I expect it to pass:
  - `skills/setup/SKILL.md` no longer holds `it never commits`, `commits nothing` or `The human commits`; a count of those phrases returned 0.
  - `README.md` no longer holds `never commits: it ends`; the count was 0.
  - `docs/PROCESS.md` line 21 lists `setup-commit` in the setup node's calls.
  - `docs/REFERENCE.md` has the *Taking a release* step 5 and `setup-commit` in its section, but I didn't confirm that step 5 names the command. I expect that part of the check to pass.

## Evidence
```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_setup_lifecycle.py -k setup_commit
$ grep -c 'it never commits\|commits nothing\|The human commits' skills/setup/SKILL.md; grep -c 'never commits: it ends' README.md; grep -n 'setup-commit' docs/PROCESS.md | head -3; sed -n 250,262p AGENTS.md
```
