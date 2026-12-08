VERDICT: PASS

## Notes

No doc the prompt names is made false by this diff, and there are no nits.

- **AGENTS.md, *The scripts run on Windows* (lines 487–495):** it still holds. The new check on helpers that portable tests call gets no line there. The docstrings of `_helper_findings()` and `test_every_portable_test_s_helpers_name_their_encoding` already state the rule, including its reach (the test's own file and `conftest.py`), and the test's failure message names the file and line at fault.
- **`factory_records.py`:** AGENTS.md's claims still hold: the module is pure, and `_terms()` is unchanged. None of the four docs describes how its readers decode text. `_text_or_empty()` and the readers kept apart explain themselves in a docstring or in comments beside them.
- **Done well:** each strict read that stayed (`open_ledger()`, `vouched_in()`) says why right beside it. `_unencoded()`'s docstring was updated to point to `_helper_findings()`, so it no longer says a helper's reads are only the helper's concern.

**Read:**
- `intent.md`, `plan.md` (its middle was cut off in the output), `notes.md`, the round-1 build report and the head of its gate record, which says PASS. The change has no `spec.md` or `decisions.md`.
- The diff of `scripts/factory_records.py`, `tests/test_windows.py`, `tests/test_modules.py` and `tests/conftest.py`. For the other test files I saw only the diff stat.
- AGENTS.md as loaded in context. README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` I searched for encoding, Windows, portable and `factory_records` terms rather than reading in full, and I read CONTRIBUTING.md lines 95–119.
- Commands: `git status`, `git diff`, `grep` and `find`.
