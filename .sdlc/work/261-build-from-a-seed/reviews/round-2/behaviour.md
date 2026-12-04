VERDICT: PASS

The rework made both changes kept last round, and neither raises a new CHANGE.

## Notes
- **Seed-taken test:** `test_open_seed_refuses_a_seed_taken_since_shown` runs `_opened()` and then makes a worktree take the seed, using the `taken` case from `_refusal_case`. It spies on `_sdlc`. It asserts exit 1, "no longer an open seed", that `new` never ran, that no `opened` file was written, and that `intent.md` is still in the seed folder. It passes when run on its own.
- **FEATURES.md:** line 95 now says build takes a seed's register id. It drafts the intent, and a Tier 2's spec, privately, and opens the change only after the one yes.
- **Gate:** `build/round-2.gate.md` is `GATE: PASS`.
- **End-to-end path:** the seed path is exercised by the change's own tests in `tests/test_factory_seed.py`. I ran only the one test the finding rested on. I did not run the whole suite.
- **checks.md:** I did not read it this round, so I have no expectation to give for any check in it.

## Evidence
$ cat .sdlc/work/261-build-from-a-seed/build/round-2.gate.md
$ uv run --group dev pytest tests/test_factory_seed.py::test_open_seed_refuses_a_seed_taken_since_shown -q -p no:xdist
