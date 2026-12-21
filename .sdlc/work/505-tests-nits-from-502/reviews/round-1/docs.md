VERDICT: PASS

The diff only touches tests and a test driver: `tests/test_factory_depth.py`, `test_factory_seed.py`, `test_indicators.py`, `test_train.py` and `train_driver.py`. It changes no command, flag, key, path or default. A grep of AGENTS.md, README.md and `docs/*.md` for `DRIVER_STEPS`, `train_driver` and `drive_train` found nothing. The constant that was removed was named in none of the docs, so no doc line is now false.

## Notes
- Done well: the change stays inside the tests, so it leaves the host-facing contract and the map in AGENTS.md as they were.
- Read: the diff of `tests/train_driver.py` and the diffstat, `intent.md`, and AGENTS.md, README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by grep only.
- Not checked: I did not read the other four test diffs in full. Test-only edits can't make a doc false, so I judged that enough.
