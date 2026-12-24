VERDICT: PASS

I found no Critical or Required findings. I read the diff and the tests, and I did not run any tests.

## Notes
- Gate: `build/round-1.gate.md` records attempt 1 as FAIL and the latest attempt as PASS, both on `./check.sh --round` (exit 1, then 0). I took the gate's record as the suite result and did not rerun it.
- Requirements walked: R1–R18 each have code and a test or `checks.md` check.
  - `cmd_check()` appends the ledger row (R1–R3, R12).
  - `take_check()` and `_check_stale()` hold the taking rules: newest build round with no review, PASS, no round gate since, same command, same tree, same untracked count (R4, R6–R11, R13, R14).
  - The readers, retro and `run_records` gain `source` and `from_check` (R16, R17).
  - R5 follows from `take_check()` (its attempt is written through `_add_attempt()`, with a `From:` line and no `Seconds:` or `Waited:`).
  - `tests/test_patch_round.py` and `tests/test_train.py` cover R14 and R15.
  - R18 appears in the builder, README and REFERENCE edits.
  - Grepping `plugins` and `docs` for the old "records nothing" wording found only unrelated hits (`words.md`, `answers.md`, one REFERENCE line about a stop).
- Done well: `_add_attempt()` is one writer shared by `gate` and `take_check()`, so the vouch-before-write order can't drift between them. The ledger order serves as the only clock, so an older pass can't overrule a newer gate. `cmd_check()` keeps the command's exit code on every path, a timeout included, and a timeout records FAIL.
- NIT: `plugins/factory/scripts/factory.py` `take_check()`: `row['untracked']` and `row['seconds']` are read unguarded, but `newest_check()` only checks the `check` key. A hand-edited row would raise a `KeyError` out of `snapshot`. Only the script writes the ledger, so this is unlikely. {robustness S low}
