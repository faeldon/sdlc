I've addressed both kept changes from round 1. The new test and the related tests pass, and lint and format are clean.

- **KEPT test (seed taken between `start` and the yes):** I added `test_open_seed_refuses_a_seed_taken_since_shown` to `tests/test_factory_seed.py`.
  - It opens a seed with `_opened()`, then has an open change take it, using the same `taken` case as the refusal tests.
  - It checks that `open-seed` exits 1 with "no longer an open seed".
  - A spy on `_sdlc` shows only `status` ran, never `new`.
  - No `opened` file is written, and the seed folder keeps its draft `intent.md`.
  - With the `next_up` re-check in `cmd_open_seed` disabled, the test failed (1 failed). I then restored the file and confirmed the re-check is back.
- **KEPT docs (`docs/FEATURES.md`, `/sdlc-factory:build`):** the entry now says that, given a seed's register id, build drafts the intent (and a Tier 2's spec) privately and opens the change only after the one yes.

I didn't change `plan.md` or `notes.md` this round, and raised no new decisions. Round 1's two defaults stand: the extra "run the factory on it" clause in the question, and the `.sdlc/reports/.gitignore` the seed path writes.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_seed.py -k taken_since
$ uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_feature_map.py tests/test_suite_shape.py
$ uv run --group dev ruff check tests/test_factory_seed.py
$ uv run --group dev ruff format --check tests/test_factory_seed.py
