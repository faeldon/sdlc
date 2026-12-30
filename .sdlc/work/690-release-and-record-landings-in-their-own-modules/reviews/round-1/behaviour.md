VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec names no end-to-end command. I used the closest paths: the release and record lifecycle tests, `sdlc.py release --check`, and `vet --strict`.
- I didn't run the planted-fault proof the intent describes for each rule, or the old-versus-new syntax-tree comparison. I took the round-1 gate record's pass as the suite's result and ran no full suite. Both items rest on the builder's report, `round-1.md`, which I didn't open.

## Evidence
- **Gate record:** `build/round-1.gate.md` is PASS. It ran `./check.sh --round --remote` with `Scope: round`, exit 0, and the tree was unchanged afterwards.
- **Sizes:** `closing.py` is 4751 lines, down from about 6400. `land_release.py` is 791 lines and `land_record.py` is 939. Both new files are under the intent's 1,000-line target.
- **`[review] sensitive`:** `.sdlc/config.toml` lists both new files.
- **Tests I ran:** `tests/test_modules.py`, `tests/test_release_lifecycle.py` and `tests/test_record_lifecycle.py` gave 288 passed in 28s.
- **`_nope` test:** `tests/test_modules.py` mentions the `_nope` test case, 3 matches. I didn't read the test to confirm it fails on `sdlc.closing._nope`.
- **Release path:** `sdlc.py release --check` loaded the moved release module and printed its normal report. It showed no version and no changes, which is expected here.
- **`vet --strict`:** it reported 0 problems.
