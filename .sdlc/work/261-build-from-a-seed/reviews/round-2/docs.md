VERDICT: PASS

Both changes kept from round 1 are done, and the rework made nothing false.

- The `docs/FEATURES.md:95` entry for `/sdlc-factory:build` now says build accepts a seed's register id. It drafts the intent, and a Tier 2's spec, privately. It opens the change only after the one yes. That was the kept CHANGE.
- `tests/test_factory_seed.py` now has `test_open_seed_refuses_a_seed_taken_since_shown`, the other kept change. It runs `_opened()` and then takes the seed with the `taken` case. After that it asserts:
  - `cmd_open_seed` exits 1 with "no longer an open seed".
  - `_sdlc` was called only for `status`, so no `new` ran.
  - No `opened` file was written.
  - `intent.md` is still in the seed folder.

## Notes
- NIT: plugins/factory/README.md:798: the sentence about `sdlc.py` still runs to 163 characters, far past the wrap width. {docs S low}
- NIT: README.md:180–194: the first-change table still describes the factory path as "/sdlc-factory:build" after intent. It could mention starting from a seed id. {docs S low}
- Done well: the FEATURES.md entry says the change is opened only after the yes. The new test uses a spy on `_sdlc` to prove `new` never ran.
- Read: `docs/FEATURES.md`, `README.md` lines 175–196, `tests/test_factory_seed.py` lines 570–605, `git diff --stat`, and the width of the README lines that mention `sdlc.py`. I did not re-read `AGENTS.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`, since this round's rework only touched `docs/FEATURES.md` and the test.
