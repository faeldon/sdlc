# 602-warn-before-actions-budget-runs-out — entries

Retire 2026-12-26-20: taken in by 602-warn-before-actions-budget-runs-out
Retire 2026-12-26-21: taken in by 602-warn-before-actions-budget-runs-out

## [2026-12-26-49] [idea] Harden `_spike_drop_branch()` against a `state.json` `base` that begins with `-`

Left undone by 602-warn-before-actions-budget-runs-out, carried forward when it landed: pre-existing: plugins/factory/scripts/factory.py:14609: `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`. If someone edits a `base` to begin with `-`, for example `--output=<path>`, git reads it as an option and writes a file. R17 is guarding against exactly that kind of `state.json` edit, but this change doesn't touch the base. Fix: check `base` against a full hex object id before using it, or put `--end-of-options` before the range.
See .sdlc/work/602-warn-before-actions-budget-runs-out/notes.md in its commit.
Raised 2026-12-26.
