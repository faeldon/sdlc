---
id: 409
slug: record-appends-never-follow-a-link
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:18Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-13-23, 2026-12-12-2]
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-13-23]
---

# 409 — A factory record append never follows a symlink, and factory.py binds each regex once

## Problem

**A record append can write outside the change's tree (2026-12-13-23).**
`_record_write(path, text, append=True)` in `plugins/factory/scripts/factory.py` (line ~5447) opens
the record with `path.open("a")`, which follows a symlink. Some of the records it appends to sit
in the change's own tree, which the builder session controls. A builder that left a symlink at
such a path would have the factory append its JSON line to whatever file the link names, outside
the tree. The review of 360 rated it Low, and nothing has done it, but the factory's records are
meant to stay where it puts them.

**Two regexes are bound twice (2026-12-12-2).** `factory.py` binds `SINCE_RE` at line ~2160 and
again at ~7174 (the later one stricter, a full UTC stamp), and `FENCE_RE` at ~2209 and ~10309
(identical). The later binding is the one every function reads at call time, so the earlier two
are dead and mislead a reader about which pattern is in force; `held_record()` and `_md_spans()`
read them as `factory.<name>`.

## Outcome

- An append to a record path that is a symlink is refused: the file the link names is never
  opened or written, the symlink is left alone, and the caller's existing `OSError` handling
  drops the write as it drops any failed one. A plain file or a missing one is appended to as
  today.
- A test puts a symlink at a record path pointing outside the tree and shows the target file is
  unchanged after the append, and that an ordinary append still lands.
- `factory.py` binds `SINCE_RE` and `FENCE_RE` once each, the binding that is in force today, so
  every reader matches exactly as before; the suite passes unchanged.
- `./check.sh` passes.
- **Moves O6:** the factory's records can't be steered outside the change's tree by an agent.

## Affected

- **Area:** the factory's record writes.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_record_write()`, the two
  duplicate bindings), a test beside the record-write tests.
- **Downstream:** every factory step that appends a record.
- **Contracts:** the scripts run on Windows: `O_NOFOLLOW` doesn't exist there, so the refusal must
  work without it (an `is_symlink()` check, or `O_NOFOLLOW` only where `os` has it); every
  `open()` that writes text passes `newline="\n"`.

## Constraints

- The earlier bindings removed are the dead ones: no reader's match changes.
- No record path or format changes.

## Open questions

None.

## Approach

In `_record_write()`'s append branch, refuse a path that is a symlink before opening it (raise
`OSError`, which every caller already drops), and where `os.O_NOFOLLOW` exists open with it so a
link swapped in between the check and the open is refused too; keep `newline="\n"`. Delete the
first `SINCE_RE` (line ~2160) and the first `FENCE_RE` (line ~2209), leaving the later bindings in
force. Add a test with a symlinked record path pointing outside the tree.
