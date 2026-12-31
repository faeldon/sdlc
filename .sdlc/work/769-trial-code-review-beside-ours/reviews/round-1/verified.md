- KEPT: code: C1: plugins/factory/scripts/trial.py:475: `records()` runs one `git show` per landed change and per `Drop` merge, and almost all of them fail because they have no `runs/trial.md`. This is on the `start` path. One `git log` that names the changes that ever had a record, with `show` run only on those, would fix it.

## Notes
I used the role `code`, as in the change's own line. I ran nothing. I read `records()`, `_change_record()` and `_drops()`. The line number in the change (507) doesn't match the `git show` calls, which are at lines 491 and 500, but the defect is the one it describes. The pre-filter has to search all history (`--diff-filter=A`), so it still catches a change whose record was later removed.
