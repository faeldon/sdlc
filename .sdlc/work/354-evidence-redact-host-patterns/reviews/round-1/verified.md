- KEPT: code: C1: plugins/factory/scripts/evidence.py:910: the judge redacts citations with the host's patterns (line 921) but not the recorded calls, so a record written before a pattern was set no longer matches its citation, and a reply that passed is reported as never run

## Notes

- **What I checked:** this comes from reading the code and `git diff`; I ran no test and no gate.
  - `evidence_problems()` reads the record at lines 910–913 and passes it through unredacted.
  - `_command_key()` (line 415) applies only `SECRET_SHAPES`, so the `_expected_run()` matching and `last` (line 923) see the raw command, while the citation now holds `<redacted>`.
- **It can happen after filing:** `evidence_problems()` is called again on filed replies (`run_state.py:234` and `:239`, `landing.py:2448` and `:4183`). `[evidence]` is read from the base branch and reaches every open change at once, so adding a pattern mid-change hits records written before it.
- **It goes against the intent:** the intent says a citation is matched against the record "as the record redacts it", and an older record redacted nothing of the host's.
- **For the builder:** applying the same patterns to the recorded calls as they are read, in memory only, would cover this without editing the record. That includes the `printed` set built from output lines (line 922). A test that writes a record before `base_redacts()` and judges it afterwards would settle it.
- **Gate:** `build/round-1.gate.md` shows attempt 2 passing `./round-check.sh` (`Scope: round`). Attempt 1's two failures don't appear as failures in it.
