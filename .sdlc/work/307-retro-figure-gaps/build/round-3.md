Round 3 is done: a spec written by hand with `/sdlc:spec` and then built by the factory now gets its drift figures, which answers decision-1.md's D1. The named tests pass (105) and so does a full `factory.py check 307` run (4950 passed, 30 skipped, validation passed). I ran that full check as a `;` chain, so it isn't in the Evidence below; the script's gate will run it again.

**What changed.** You decided D1 as "fall back whenever `spec_counts()` has no writer", so I added `with_hand_spec()` in `scripts/sdlc.py`. Close's `_spec_trailer()` in `scripts/closing.py` and `retro.spec_view()`'s history path in `scripts/retro.py` now both go through it. It checks what `spec_counts()` returned. If that has no spec-writer (None, or a run's counts with `writer` false), it merges in the approved text that `hand_spec_counts()` reads from the `spec_hash:` blob. A spec the factory built keeps its run's escalation and restart fields and gains `drift`, `drift_reqs` and `drift_ids` under `model=hand`. A spec-writer's run, and a hand spec with nothing marked, come back as they were.

**Tests** (both failed first because the drift fields were missing):
- `test_a_hand_spec_the_factory_built_gets_drift` (new, R8 and D1): a hand spec marked by `mark-spec` and built by the factory closes with `model=hand drift=2 drift_reqs=1 drift_ids=R2` plus the run's own fields.
- `test_spec_view_reads_a_hand_specs_drift_from_history` (R10): gained a `004-built` row with a `decision.md`, which now gets drift from history as well.

**Docs.**
- `docs/REFERENCE.md` (the `Sdlc-Spec` entry) and the `metrics.py` docstring no longer say a factory-built hand spec gets no drift.
- REFERENCE's definition of `drift` now names the `spec_hash:` blob, which settles one of the minor docs findings.
- The docstrings of `hand_spec_counts()`, `_spec_trailer()` and `spec_view()` now point to `with_hand_spec()`.

**`plan.md`**: the closing and retro lines now describe `with_hand_spec()` as D1's answer, which widens the Design's "only when `spec_counts()` returns None". The new test is added under R8, and the `004-built` row under R10.

**`notes.md`**: the D1 gap is ticked as done. The autopilot placeholder miscount stays open; it was dropped as rare and core can't run the factory's placeholder pass.

No new decisions this round.

- PERSON: R7: run the paid `run-cases` for the `spec` skill's case and check that it passes, the maintainer
- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
$ uv run --group dev pytest -q tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_archive.py::test_close_writes_the_spec_line tests/test_archive.py::test_a_spec_line_that_fails_never_stops_close tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history tests/test_modules.py
