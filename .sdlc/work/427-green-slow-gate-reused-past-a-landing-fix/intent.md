---
id: 427
slug: green-slow-gate-reused-past-a-landing-fix
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T14:31Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-15-8
depends_on:
serves: [O3, O5]
origin: self
closes: [381]
---

# 427 — A green slow gate is reused when a landing fix touches no build_when path

## Problem

A landing train runs the base branch's `[commands] build`, the slow gate, at the tip whenever a
live change calls for it (`build_due()`, `plugins/factory/scripts/landing.py` ~3717), and
`_train_build()` (~3738) counts a PASS only when it sits on a commit that has the tip's stacked
commit as an ancestor. A landing fix amends the change, so the new stacked commit isn't an ancestor
of the old green one, and the build runs again in full. As issue #381 reports, after a slow gate
passed on a tip, a landing review kept a one-line docs change, and the next train ran the whole
slow gate again (about 12 minutes) for a fix that matched none of `build_when`'s paths. Each such
fix costs a host the slow gate's full time for nothing the slow gate checks.

## Outcome

- When the only difference between a tip whose slow gate passed (the same base commit, the same
  changes in the same order) and the new tip is a landing fix whose paths match none of the base
  branch's `build_when`, and none is on its `[review] sensitive`, the train reuses that green build
  and records it in the change's build record as reused, naming the attempt it came from
  (`build: reused from land-<n>`), vouched like any record; the train's output says so.
- The build runs in full, as today, when the base moved, a change was added, removed or reordered,
  the fix touches a `build_when` or sensitive path, `build_when` is unset or not a valid regex, or
  no green build sits on an earlier tip of the same train; `check` always runs.
- Tests cover a reuse after a docs-only fix, and a full run for each of: a fix touching a
  `build_when` path, a sensitive path, a moved base, and a changed batch.
- `./check.sh` passes.
- **Moves O3:** a landing fix no longer stalls a host's train on a slow gate it can't affect.
- **Moves O5:** a host's slow gate runs only when what it checks changed.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_train_build()`, the build
  record), the factory README's landing section, `docs/REFERENCE.md` where it describes the slow
  gate at landing, and tests.
- **Downstream:** every host that sets `[commands] build`; issue #381's reporter.
- **Contracts:** a build record is read as a verdict only while the records ledger vouches for it;
  `build_due()` and `build_when` keep their meaning; a red build still stops the train and is never
  bisected; nothing about `check` changes.

## Constraints

- A reuse never covers a commit whose difference from the green one it can't name: when the script
  can't tell what changed (a rewritten history, a missing record), it runs the build.

## Open questions

- None.

## Approach

In `_train_build()`, when no PASS covers the tip, look for a PASS on an earlier stacked commit of
the same train whose base and change list match, and diff that commit against the tip; if every
changed path misses `build_when` and the sensitive list, append a reused attempt to the tip's build
record (pointing at the green one) through the same vouched writer, and return None. Test it with
the train harness `tests/test_train.py` already uses.
