VERDICT: PASS

## Notes
- The change only edits `tests/test_machine.py`, and the spec is Tier 1. The path I ran is the named tests with both runner variables set. The bash-timeouts test now passes with both variables set to other values. Its `{}` and `"x"` host cases no longer read the runner's values.
- The two new `plain` captures and the newer-`claude` test also pass. I ran 25 tests with `-k` matching these names and the finding tests, and none failed.
- The gate record `build/round-1.gate.md` reads `GATE: PASS`. Its first attempt failed, but a later attempt passed. I didn't rerun the gate.
- `checks.md` doesn't exist for this change, so there is nothing to read or run.
- I couldn't check from here whether the ten nits are retired. The spec says the landing does that.

## Evidence
$ BASH_DEFAULT_TIMEOUT_MS=5 BASH_MAX_TIMEOUT_MS=6 uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "bash_timeouts or newer_than_the_finding or rules_finding or finding"
