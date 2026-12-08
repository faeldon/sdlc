The landing now shows an inconclusive host run as inconclusive even when the host's note carries its own `run:` part. The host-cases and landing tests pass (213), and ruff is clean.

**KEPT, behaviour (`plugins/factory/scripts/landing.py:214`):** the landing reads whichever `run:` comes last in the note. When the host's note named its own run, that pointed at the host's folder, so the landing never found `run-cases`' `scope.json` and the inconclusive flag in it.
- **Fix:** for an inconclusive run, `_run_host_cases()` now always appends `; run: <run-cases' folder>` after the host's own `run:`. A pass or a failed case still keeps a note that names its own run as it is (R12).
- **Docs:** REFERENCE.md now says `run:` is always added after an inconclusive run, and that the last `run:` is the one read. I also rewrapped a line there that ran past 100 columns.

**New test:** `test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder`. A host run prints `Skill evals: ran, 1 of 2; run: own-results/latest` and exits 1. The test checks that `run-cases` exits 1 with `inconclusive: true`, that its own `run:` comes last in the note, and that `cases_note_lists()` reads that `run:`. It then writes the note into `findings.md` and checks that the landing's `_cases_part()` shows the run as inconclusive. It failed on the note's missing `run:` before the fix.

**Tests:** host-cases plus landing passed 213, the docs and feature-map checks passed 11, and ruff check and format check are clean. I didn't run the whole suite; the gate runs it again on this build.

Nothing changed in `plan.md` or `notes.md`, and I have no new decisions to raise.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_land.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_host_cases.py::test_the_docs_name_a_hosts_cases tests/test_feature_map.py
