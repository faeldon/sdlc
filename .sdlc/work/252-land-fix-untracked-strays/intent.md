---
id: 252
slug: land-fix-untracked-strays
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:45Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-26
depends_on:
serves: [O6]
origin: self
opened_by: autopilot
---

# 252 — land-fix amends only the builder's own new files

## Problem

The review of 246-own-files-and-readable-escalations found that `cmd_land_fix()` in `plugins/factory/scripts/landing.py` can put a stray file into a change's commit. Its `--commit` step treats every path `_dirty()` lists outside the change's folder as the builder's fix (`fixed`). That list includes untracked files, and `cmd_land_fix()` passes all of them to `_amend_record()` as `also`. So a file a gate run wrote after the landing's commit gets amended into that commit as if the builder had written it. 246 closed this fault at the landing's commit step (`_ship_args()`, `UNSNAPPED`), but this path still lets it through.

The builder cannot stage a new file itself, because the `land-fix` prompt tells it to run no git command. A file it legitimately creates is untracked too, so the script needs its own way to tell the builder's new files from strays.

## Outcome

`land-fix --commit` amends only what the builder changed:
- every tracked path outside the change's folder;
- untracked paths outside the folder that were not there when `land-fix --ask` opened the round.

Any other untracked path outside the folder stops the step. The refusal names each stray, and the commit is not amended. A test shows a stray untracked file written before `--ask` being refused and left out of the commit. It also shows a new file the builder wrote during the round being amended in.

## Approach

- **At `--ask`:** `cmd_land_fix()` records the untracked paths outside the change's folder and `.sdlc/last-id` (`STATE_FILES`). They are read from `_status_entries()` and written to a file beside the round's ask file, `build/land-<k>.untracked`, one path per line. It is written only when the file is missing, so a rerun of `--ask` after the builder has run doesn't count the builder's files as strays.
- **At `--commit`:**
  - `fixed` keeps every tracked path outside the folder.
  - It adds the untracked paths that are not on that list and not in `STATE_FILES`.
  - If any listed untracked path is still there, or there is no list and some path outside the folder is untracked, it refuses before amending. The refusal names each such path, with a plain line in the same terms as `UNSNAPPED`: remove each, or stage it with `git add`, then rerun.
- **What stays the same:** `_amend_record()` and its other callers. The empty-fix path (`_not_already_made()`) is unchanged.
- **Docstring and tests:** update `cmd_land_fix()`'s docstring. Add tests beside the existing land-fix tests.
- **Scope and order:** the change touches only `cmd_land_fix()` and a small helper beside it in `landing.py`. In-flight change 250 edits other functions in `landing.py` (`land_parts()`, `land_signals()`, `land_question()`/`land_shown()`, `cmd_land_check`), not this one. Seeds 2026-12-04-27 and 2026-12-04-28 also touch `landing.py`, so this change goes before them.
