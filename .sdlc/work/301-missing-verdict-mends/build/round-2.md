I built round 2: a landing review reply with no `VERDICT:` line now goes through the same steps as one in a build round. It is mended first, then the reviewer is asked again in a fresh session, and if the reply still can't be read the landing stops and names `/sdlc:ship`. This follows your answer to D1, "add it here". Before this change, such a reply stopped the landing straight away. Everything is left uncommitted.

**Slices**
- **Landing reply with no verdict.** I wrote the test first and saw it fail: the landing read `stop` where `mend` was expected, which was the old behaviour.
  - In `landing.py`, `land_verdict()` now treats a reply with no verdict at all like one whose verdict lines disagree, using the `verdict_unread()` check added in round 1. Its docstring and comment say so.
  - In `factory.py`, `land-mend` and `land-reask` now give the reviewer the "no verdict" wording (`verdict_told()`). `agent` picks the reviewer's own session back up for a `land-mend` on the same condition.
- **Finding F1.** The stop text the board shows for a mend (`WAYS_WHY["mend"]`) now also covers "no answer line the script reads". I updated the same sentence in the two board test fixtures (`006-draft-purge` and `013-draft-rename`).
- **Docs.** `AGENTS.md` and `plugins/factory/README.md` had limited the no-verdict case to build rounds. Both now cover the landing too.

**Tests**
- New: `tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped`. It checks that a landing reply with no verdict reads as `mend`, that `land-mend` resumes the reviewer's session with the no-verdict wording, that the next reading is `reask`, that `land-reask` starts a fresh session ending with the same wording, and that after that the landing stops and names `/sdlc:ship 001`.
- Changed: the last lines of `test_a_landing_verdict_that_disagrees_is_mended` expected `stop` for a reply with no verdict. They now expect `mend`.
- Results:
  - The five affected test files: 926 passed, 29 skipped.
  - After a formatting fix in `factory.py`, I re-ran four named landing tests (4 passed) and `test_modules.py` with `test_feature_map.py` (104 passed).
  - ruff check and format are clean on the three edited Python files.

**Plan and notes**
- `plan.md` now names the `landing.py` and landing-task edits and F1, and adds the landing as work-order step 4 and its tests to the test list.
- In `notes.md`, the landing item is ticked as done.

No `- KEPT:` changes; this round answers `decision-1.md`.

- BUILT: D1: the landing gets the same ladder for a reply with no `VERDICT:` line (`land_verdict()`, `land-mend`, `land-reask`, and resuming the reviewer for `land-mend`).

No new decisions.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_land.py tests/test_board.py tests/test_factory_loop.py tests/test_factory_agent.py tests/test_prompts.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "landing_verdict_that_disagrees or no_verdict_is_mended_then or reasks_once_then_stops or mend_is_once" && uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py
