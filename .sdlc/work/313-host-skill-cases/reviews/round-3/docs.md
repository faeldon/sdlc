VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:207: the list of what the landing question shows (failed, hit the sandbox, skipped), and the matching parenthetical in the risk-signal list at line 194, leave out the host run that is `inconclusive`, which the rework now shows and signals; add it to both (docs/REFERENCE.md already says it, so nothing here misleads a host). {docs S low}

**Kept change:** it was made. For an inconclusive run, `_run_host_cases()` now always puts `run-cases`' own `run:` last in the note. Both `cases_note_lists()` and `factory.py`'s `read_cases_note()` take the last `run:`, so the landing finds that folder's `scope.json`. A new test in `tests/test_host_cases.py` covers a host note that has its own `run:`.

**Done well:** `docs/REFERENCE.md` was updated along with the code. It now says when `run-cases` appends its folder, why an inconclusive run is the exception, and which `run:` is read. A host writing a runner can rely on that. The ship side (`skills/ship/cases.md`, "copied as `run-cases` printed it … and the run") still holds.

**Read:**
- `decisions.md`, `build/round-3.md` and `build/round-3.gate.md` (PASS).
- The diffs of `docs/REFERENCE.md` and `scripts/sdlc.py`.
- `skills/ship/cases.md`, the landing section of `plugins/factory/README.md`, and the case-record readers in `landing.py` and `factory.py`.
- Greps for `inconclusive` and `run:` across the docs and code.

I ran no tests or gate.
