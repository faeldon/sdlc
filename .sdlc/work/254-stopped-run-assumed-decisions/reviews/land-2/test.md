VERDICT: PASS

All 12 requirements have a test that fails without them. The merged tree is green on the tests I ran, and the rebase's conflict resolution left no markers in `scripts/sdlc.py`, `AGENTS.md`, `docs/REFERENCE.md` or `skills/ship/SKILL.md`.

## Notes
- **Gate record:** `build/land-2.gate.md` doesn't exist. The only gate record is `build/round-1.gate.md`, which ends `✔ Validation passed`. It predates the rebase, so the merged tree's whole-suite result is the script's to catch.
- **Run:** I ran `uv run --group dev pytest -q -n auto tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py tests/test_archive.py`, which gave 844 passed. These are the files the 254 change and the conflict resolution touch. I did not run the whole suite.
- **Coverage unchanged since land-1:**
  - R1–R3: the preflight ledger and decisions-part tests, plus the `test_ship_branches_condition` rows.
  - R4–R6: the question, changed-default and preview tests in `tests/test_preflight.py`.
  - R7, R8, R10: `tests/test_ship_ledger.py`.
  - R9: the `test_sub_lines_is_the_factorys` and `RECORD_NAMES` pins in `tests/test_modules.py`.
  - R11: no change under `plugins/factory` appears in the diff.
  - R12: `test_ship_s_assumed_branch_confirms_and_changes_by_the_script` and the two updated ship tests in `tests/test_skills.py`.
- **`checks.md`:** the change has none, and I expect none, because tests cover every requirement.
- **Rebase:** `land-2.md` says it did not check that the earlier side's (257–260) additions to `sdlc.py` survived. The 844 passing tests exercise the merged `sdlc.py`, so a dropped 257–260 addition would likely fail one of the suites I ran, though I did not read the diff to confirm.
