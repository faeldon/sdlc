VERDICT: PASS

The diff only changes `tests/test_train.py`: it merges tests so each setup is built once. No doc names any test it renamed or removed. `docs/CONTRIBUTING.md:110` describes `tests/test_train.py` as running in-process, which is still true.

## Notes
- Done well: the change leaves the docs' claims about the in-process landing and `real_processes` alone, so none of them go stale.
- Read: `AGENTS.md`, `docs/CONTRIBUTING.md` lines 105–120, and `intent.md`. I also grepped `README.md` and `docs/REFERENCE.md` for `test_train` and found no mention. I did not read `README.md` or `docs/REFERENCE.md` in full.
- Commands run: `git status`, `git diff --stat`, and `git diff` filtered for test names.
