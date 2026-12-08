VERDICT: PASS

## Notes

All four changes kept from round 1 were made.

- **Code fix (R3):** `evidence_problems()` now calls `_refused_why()` before it skips a citation as copied output. The new case in `test_a_citation_only_refused_says_to_rerun_it_alone` has another call print `$ PYTEST` while `./check.sh` runs green. By reading the code, the old ordering would have returned no problem there, so the case would fail on it.
- **A move home brings the session back (R6):** added to `test_a_cd_home_after_a_trip_elsewhere`. If a move home never brought the session back, the home-led citation would read as never run.
- **Refused calls skipped in the home walk (R6):** both cases were added. Passing `recorded` to `_home_calls()` would break each of them.
- **R3 for a citation led by `cd` home:** added. It asserts `CITED_REFUSED` and not `CITED_NEVER_RAN`.

The builder reports that each of the three mutants named in round 1 now fails a test. I didn't rerun the mutants; my view of them comes from reading the code and the cases.

- **Gate:** `build/round-2.gate.md` records `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. The 80 lines it keeps show no test count.
- **What I ran:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "only_refused or cd_home_after_a_trip"`, in the foreground: 2 passed, 51 deselected. `git status` shows the nine modified files and the change folder.
- **Checks:** the change has no `checks.md`.
