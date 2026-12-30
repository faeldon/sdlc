VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:127: "`tests/test_train*.py` but `test_train_lifecycle.py`" reads awkwardly. It is accurate, but naming the six files, as `tests/in_process.py` does, would be easier to scan. {docs S low}
- NIT: docs/CONTRIBUTING.md:128: the list of the landing's test files leaves out `test_land_pr.py` and `test_land_direct_train.py`. They exist, so I assume they were already outside the in-process and trigger lists. I didn't check, so tell me if they were inside them before. {docs S low}

Done well:
- Every doc line the diff made false was updated: the `check` comment in `.sdlc/config.toml`, the `real_processes` marker text in `pyproject.toml`, the `LANDED_GATES` pointer in `scripts/metrics.py`, and CONTRIBUTING's in-process paragraph and its round-gate paragraph.
- CONTRIBUTING names the new triggers (`tests/train_helpers.py`, `tests/land_helpers.py`). These match `TRIGGERS` in `tests/round_gate.py`.
- The factory README's one-sentence addition about the landing question matches the nit the intent names (2026-12-30-70).

I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, and the intent and the diff of the changed docs, `tests/in_process.py` and `tests/round_gate.py`. AGENTS.md and REFERENCE.md name no moved test file, so neither needed an edit. No `PREEXISTING` lines.
