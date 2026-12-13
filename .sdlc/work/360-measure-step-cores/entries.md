# 360-measure-step-cores — entries

## [2026-12-13-22] [bug] A check on a hand-built change that waits for slots creates runs/, so the hand gate refuses it as a factory run

Found by the review of 360-measure-step-cores.
pre-existing: plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`.

Severity: med
Paths: plugins/factory/scripts/factory.py

## [2026-12-13-23] [bug] A record append follows a symlink in the change's tree and can write outside it

Found by the review of 360-measure-step-cores.
pre-existing: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink.

Severity: low
Paths: plugins/factory/scripts/factory.py
