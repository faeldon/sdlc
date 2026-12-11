VERDICT: PASS

The change does what the spec says. `hold --help` still lists the same arguments (`id`, `--on`, `--approves`, `--run`, `--release`, `--wait`) with their help lines. The 217 module and hold tests I ran pass. `factory.py` shrank from 10,802 to 10,044 lines, and `holding.py` has 844. The spec expected about 785 to move, but the base `factory.py` was 10,802 lines, not the 10,784 the spec cites. I treated that as a base that moved, not a finding.

## Notes
- `checks.md` doesn't exist in the change folder, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` is PASS with `Scope: round`. I did not rerun the gate or the whole suite.
- I did not run the full-suite items in the spec's Verification (`./check.sh`, `-m portable`), because the gate record covers them.

## Evidence
$ uv run --quiet --script plugins/factory/scripts/factory.py hold --help
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_holding.py -k "holding or hold or modules"
$ wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py
