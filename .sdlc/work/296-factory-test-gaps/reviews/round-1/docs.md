VERDICT: PASS

## Notes

No doc is made false by this diff, and none needs an addition. It changes four test files only (`tests/test_board.py`, `tests/test_factory_loop.py`, `tests/test_prompts.py`, `tests/test_train.py`). It adds or changes no command, flag, config key, path, default or behaviour, and deletes or renames no file.

No nits.

**Done well:** each new or tightened test has a docstring naming the rule it pins and the change or nit it came from, so a reader can trace it without a doc entry.

**What I read:**
- The change's `intent.md` and `plan.md`; there is no `spec.md` (Tier 1) and no `decisions.md`.
- `git status` and the full `git diff`.
- `AGENTS.md` (from session context), `README.md` and `docs/CONTRIBUTING.md` in full.
- `docs/REFERENCE.md` by keyword search only (tests, pytest, ejection, handback, upgrade, locks), not end to end.
- A search of the four named docs for the changed test files, test names and the guarded functions found no matches.
