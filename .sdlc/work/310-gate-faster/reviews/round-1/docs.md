VERDICT: PASS

## Notes

No nits. Nothing in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` became false with this diff.

- **The memo needs no doc line.** It changes no command, flag, key, default or output. Its rules (what it keeps, what empties it, who opens it, how long it lives) are in the docstrings of `git_memo()`, `_git_class()`, `_git_call()`, `cmd_train()` and `load_config()`.
- **The Windows invariant still holds.** `AGENTS.md`'s *The scripts run on Windows* lists no scripts, so adding `.sdlc/evidence.py` and the `.sdlc/*.py` scan leaves it true. The test's docstring says what is now covered.
- **`evidence.py` is still described correctly.** The `docs/CONTRIBUTING.md` line on `.sdlc/evidence.py` is unaffected by the encoding fix.
- **No cited test was lost.** The removed and renamed tests are named in none of the four docs, `.sdlc/REVIEW.md`, `.sdlc/SDLC.md` or the factory README.

**Done well:** the docstrings match the code on where the memo is opened, including the two places it goes beyond the spec's wording (`cmd_train()`'s whole plain reading and `load_config()`). Both are also recorded in `decisions.md` as D1 and D2.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `notes.md`.
- `git status` and `git diff` for the scripts, `.sdlc/evidence.py`, `tests/factory_helpers.py`, `tests/test_modules.py` and `tests/test_windows.py`.
- The four named docs and `plugins/factory/README.md`, searched by grep for the affected names and topics rather than read end to end. `AGENTS.md` was also in my context in full.

I ran no tests or gate.
