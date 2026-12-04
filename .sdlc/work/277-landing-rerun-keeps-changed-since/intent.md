---
id: 277
slug: landing-rerun-keeps-changed-since
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T11:01Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-28]
serves: [O6]
origin: self
---

# 277 — A landing rerun after a failed commit keeps "Changed since its last review"

## Problem

"`_unreviewed_at_test()` reads the paths changed since the last review only at `stage: test`; a
rerun after a failed commit runs at `stage: shipped`, so the commit that lands omits the paths and
`unreviewed=<n>` from `Sdlc-Landed`." Found by the review of
246-own-files-and-readable-escalations. `_unreviewed_at_test()` (`plugins/factory/scripts/
landing.py`) returns nothing for a change past `stage: test`, so a landing that `ship` stamped
before its commit failed loses the record that some paths were never reviewed.

## Outcome

- A rerun of `land` after a failed commit writes the same "Changed since its last review" lines
  and `unreviewed=<n>` as the first attempt would have.
- Tests: a change stamped `shipped` by a failed commit, landed again, carries the paths and the
  count.

## Approach

- Read the unreviewed paths before `ship` stamps the change, and keep them in the change's landing
  record, so a rerun reads them back; or compute them at `shipped` against the same snapshot.
- Tests in `tests/test_landing*.py`.

## Constraints

- `landing.py` is `[review] sensitive`.
- The count is computed against the newest review round's snapshot, as today.

## Open questions

- Should it wait for 268 (`landing.py`'s lock retry), so the two edits don't conflict?
