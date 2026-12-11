VERDICT: PASS

The hold command still works the way the spec says. The seam moved into `holding.py`, and `factory.py` is smaller.

## Notes
- **No acceptance checks:** `checks.md` doesn't exist for this change, so there was nothing to read or predict.
- **Gate:** I read `build/round-1.gate.md`. It records PASS on a round-scope check with exit 0, so I did not re-run the gate or the whole suite.
- **End-to-end path:** the change is a pure move with no new behaviour, so the closest path is the `hold` command.
  - `hold --help` still prints the same arguments: `id`, `--on`, `--approves`, `--run`, `--release` and `--wait`. R3's requirement that the adapter keep its surface holds, and the retrospective's `surface` can still read `hold`.
  - 217 tests passed across `tests/test_holding.py` and `tests/test_modules.py`, selected by `-k "hold or holding or modules or line_between"`. They cover the module pins and the hold's behaviour.
- **Structure:**
  - `tests/test_factory.py` is gone and `tests/test_holding.py` exists (R6).
  - `waits_on`, `cmd_hold` and `held_record` are defined in `holding.py` and not in `factory.py` (R1).
  - `factory.py` is now 10,044 lines, down from 10,784.
- **Not run:** I did not run the `./check.sh` pieces, such as ruff and `claude plugin validate`, because the gate record covers them.

## Evidence
$ uv run --quiet --script plugins/factory/scripts/factory.py hold --help
$ uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py -k "hold or holding or modules or line_between"
$ ls tests/test_factory.py tests/test_holding.py plugins/factory/scripts/holding.py; grep -c "^def \(waits_on\|cmd_hold\|held_record\)" plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py; wc -l plugins/factory/scripts/factory.py
