# 434-a-ledger-for-the-persons-queue-instructions — entries

Retire 2026-12-17-21: taken in by 434-a-ledger-for-the-persons-queue-instructions
Retire 2026-12-18-2: taken in by 434-a-ledger-for-the-persons-queue-instructions

## [2026-12-18-7] [nit] `words_path.unlink()` runs after the row is written.

Raised by the code review of 434-a-ledger-for-the-persons-queue-instructions, round 1: plugins/factory/scripts/factory.py:7512: `words_path.unlink()` runs after the row is written. If it raises, the command crashes and the line is already recorded, so the person resends and gets a duplicate. Wrap it in `suppress(OSError)`, which the spec's own "second line the person can close" trade-off already accepts.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 434-a-ledger-for-the-persons-queue-instructions (correctness)

## [2026-12-18-8] [nit] `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

Raised by the security review of 434-a-ledger-for-the-persons-queue-instructions, round 1: scripts/factory_records.py:397: `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

Theme: robustness
Paths: scripts/factory_records.py
Cost: S
Value: med
Raised by: 434-a-ledger-for-the-persons-queue-instructions (contract)
