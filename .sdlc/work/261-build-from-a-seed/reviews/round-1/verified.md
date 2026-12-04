- KEPT: test: C1: tests/test_factory_seed.py: no test covers the "another session takes the seed between `start` and the yes" case; the "is no longer an open seed" refusal in `cmd_open_seed` (factory.py:8117) is untested
- DROPPED: docs: C2: AGENTS.md:358: add the seed path to the list of commands — the sentence is about autopilot's own commands, not the factory in general. The seed path is already described under "Writes before a WAIT" in this diff.
- KEPT: docs: C3: docs/FEATURES.md:95: the `/sdlc-factory:build` entry still describes only a change number, and the diff makes build take a seed id as well, opened only after the yes

## Notes
I read the code and tests and ran nothing.
- C1: `tests/test_factory_seed.py` has no test for that refusal. The only match for "no longer" is in other test files. The `taken` case in `_refusal_case` exercises `seed`, not `open-seed`.
- C3: it is listed as untouched, but the problem is that this change left the doc stale, not a defect in the doc itself, so I kept it.
