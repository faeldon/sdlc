VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:675: the `gate` row's `GATE_TIMEOUT` could add that a timeout now ends the check's whole process tree, as REFERENCE.md:196 does for a scope. {docs S low}
- Done well: the new `_own_group()` and `_communicate_whole()` copies in `sdlc.py` are documented in their docstrings, with the `factory.py` copy noted as pinned by a test. That is where this contract belongs, so no doc needs a restatement.
- Nothing in the docs I read became false.
  - REFERENCE.md:164 says a deploy timeout is `failed`. That still holds.
  - plugins/factory/README.md:504 says a process orphaned by a timeout isn't counted in CPU. That stays true for orphans, and the diff only makes them rarer.
  - The change adds no command, key or default, so I found no `[context]` addition a reader would need.
- I read the `Docs:` list (AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md), the factory README, `intent.md` and the `scripts/sdlc.py` diff.
- I did not read the `factory.py` and `landing.py` diffs in full. I grepped the docs for timeout and process-group claims and checked each hit. If either diff adds a user-visible behaviour, such as a new message or a changed `_run_setup()` outcome, that part is unchecked.
