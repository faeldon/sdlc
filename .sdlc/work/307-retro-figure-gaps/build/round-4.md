I added the test the reviewer asked for. A spec-writer's change that is later marked by `mark-spec` still measures its drift against the spec-writer's draft, not the marked blob, and the test fails if that check is taken out. I reran the cited command exactly as it appears below, unpiped: the spec-line tests pass (5) and ruff is clean. I didn't run the whole suite; the gate will run it on this rework.

- KEPT (test, no test guards `with_hand_spec()`'s spec-writer check): added `test_a_spec_writers_drift_ignores_a_hand_mark` in `tests/test_archive.py`.
  - **Setup:** a factory change with `runs/spec-draft.md` (R2 changed), a spec-writer row in `runs/costs.jsonl` (`model-s`), and an `approved=` spec marked by `mark-spec` with R1 changed instead.
  - **Assertion:** the `Sdlc-Spec` line is `model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 …`, which is drift against the draft. The marked blob would give `drift_ids=R1`.
  - **Proved red:** I removed the `if counts and counts.get("writer"): return counts` check from `with_hand_spec()` and ran the test, and it failed on the `Sdlc-Spec` line. I then put the check back exactly as it was, and the test passes. That red run was piped, so it isn't cited below.

**Other files:** only `plan.md` changed. Its R8 test line now names this test. No code changed this round, and `notes.md` has nothing new.

No decisions this round.

- PERSON: R7: run the paid `run-cases` for the `spec` skill's case and check that it passes, the maintainer
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_close_writes_the_spec_line && uv run --group dev ruff check tests/test_archive.py && uv run --group dev ruff format --check tests/test_archive.py
