# 246-own-files-and-readable-escalations — entries

## [2026-12-04-26] [bug] land-fix amends an untracked stray into the change's commit

Found by the review of 246-own-files-and-readable-escalations. `cmd_land_fix()`'s `--commit` passes every path `_dirty()` lists outside the change's folder to `_amend_record()` as the builder's fix, untracked files included, so a file a gate run wrote after the landing's commit is amended into it: the fault 246 closed at the commit step, by another path.

Severity: med
Paths: plugins/factory/scripts/landing.py
Theme: factory

## [2026-12-04-27] [bug] A landing's stop record copies absolute paths into the committed change folder

Found by the review of 246-own-files-and-readable-escalations. `runs/land-step.md`'s `- PROBLEM:` line holds a refused command's stderr word for word, so `sdlc.py ship`'s "ran the change's own code: <absolute path>" lands in the change's folder, which is committed with the change; `test_nothing_in_the_repo_is_forbidden` then fails the next gate until the record is removed.

Severity: med
Paths: plugins/factory/scripts/landing.py, plugins/factory/scripts/factory.py
Theme: factory

## [2026-12-04-28] [bug] A landing rerun after a failed commit drops "Changed since its last review"

Found by the review of 246-own-files-and-readable-escalations. `_unreviewed_at_test()` reads the paths changed since the last review only at `stage: test`; a rerun after a failed commit runs at `stage: shipped`, so the commit that lands omits the paths and `unreviewed=<n>` from `Sdlc-Landed`.

Severity: low
Paths: plugins/factory/scripts/landing.py
Theme: factory
