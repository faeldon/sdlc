VERDICT: PASS

The change covers every Outcome item, and the tests would fail without it. I read the diff and the tests. I read the gate record, which shows PASS, and I ran no tests.

## Notes
- DECISION: [default: spec] (supersedes none) D1, which the builder raised, still stands. It books `factory.py check` as `remote` only when the base branch names both `round_check` and `round_remote`. That matches `cmd_check()`, which goes remote only for a round-scope check. I agree with the default, and the Approach wording ("`round_remote` alone") should be read as that.
  - OPTION: both keys — the kind says where the check really runs
  - OPTION: `round_remote` alone — simpler, but a host with no `round_check` would book a local run as nearly free
  - WHY: booking by where the check really runs keeps the pool honest
- NIT: plugins/factory/README.md:520: the added sentence runs "Bash permission rules…" on the same line, and that line is now over 100 characters. Put it on its own line {style S low}
- NIT: plugins/factory/scripts/factory.py:9767: `cmd_command_run()` calls `command_kind()` twice for a `suite`. A comment saying the second call is there so a small command adds no git call would help the next reader {style S low}
- Done well:
  - `command_kind()` stays pure.
  - A script that also runs a local suite stays `suite`.
  - The `measured_cores()` separation needed no logic change, only its docstring.
  - The fallback hold is pinned by a test that checks its declared cores.
  - The tests cover several command shapes, including `echo --remote` and `check.sh --remote && pytest`.
- The README text and the tests agree on the two-key rule.
