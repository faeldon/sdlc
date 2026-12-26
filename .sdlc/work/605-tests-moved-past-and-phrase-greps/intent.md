---
id: 605
slug: tests-moved-past-and-phrase-greps
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:32Z
updated: 2026-12-26
shipped: 2026-12-26
idea: [2026-12-24-6, 2026-12-24-7]
depends_on:
serves: [O6, O5]
origin: self
---

# 605 — Look again at ten tests their code moved past, and warn on a check that greps a phrase as one line

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective of 2026-12-24 found two things wrong with the tests, and the security review of
584 a third.

- **Ten tests their code moved past (2026-12-24-6).** Each one's code changed in 9 to 12 later
  changes since the test was last touched: `tests/test_factory_sweep.py` and
  `tests/test_factory_depth.py` (last 517), `tests/test_prompts.py` (511), `tests/test_deploy.py`
  (516), `tests/test_factory_seed.py`, `tests/test_lifecycles.py` and
  `tests/test_patch_lifecycle.py` (523), `tests/test_metrics.py` (518), `tests/test_patch_round.py`
  (519) and `tests/in_process.py` (529). A test nobody looked at while its code moved can test a
  path that no longer exists, or miss the one that does. The timed suite again ran out its 600
  seconds while factory runs held the machine, so none is named for its time.
- **A check that greps a phrase as one line (2026-12-24-7).** The test review's commonest important
  finding in that window was a check that couldn't fail: 16 of its 17. Four were a multi-word
  phrase grepped against one line of a doc, which breaks on a rewrap or can't fail (524 F2, 529 F4,
  533 F5, 511 F3), and the same shape is a nit in three of the five reviews of changes that escaped
  (241 F5, 456 F8, 488 F4). A reviewer keeps raising it; the script never does. The checks that
  hold up join the file's whitespace first (`tr -s '[:space:]' ' ' < f | grep -qF '…'`), as 581's,
  585's and 590's do.
- **Nit 2026-12-26-22.** `tests/test_factory_spike.py:561`: the no-path check leaves out `why`, the
  one free-text field in the row.

- **Moves O6:** a factory change's acceptance check that can't fail is caught by the script before
  a reviewer spends a round on it, and the landing's yes rests on checks that can fail.
- **Moves O5:** tests that test what the code does now, and fewer review rounds spent on one shape
  of finding.

## Outcome

- Each of the ten tests is looked at against its code as it is now, and merged, rewritten, moved,
  deleted or kept, each with a line in the builder's report saying which and why; review decides.
- `acceptance()` (`scripts/sdlc.py`) warns, beside the `merge-base` warning, about a check that
  greps a phrase of two or more words in a `.md` file without first joining the file's whitespace.
  The warning names the fix (`tr -s '[:space:]' ' '`). Like the `merge-base` one it never refuses:
  `land-check` and `precheck` show it, and the landing's question carries it.
- `tests/test_factory_spike.py`'s no-path check covers `why`.
- `./check.sh` passes.

## Adds or removes

Adds one warning to `acceptance()` and changes tests. Removing nothing underneath would do it: the
finding is a shape of command the script can read, and today only a reviewer reads it. The ten
tests may shrink the suite, which is the point.

## Approach

- **The warning.** In `scripts/sdlc.py`, beside `MERGE_BASE_RE` and `MERGE_BASE_WARNING`, add a
  pattern for a `grep` whose fixed or quoted pattern holds a space and whose input is a `.md` path
  (read directly, or by `<`), in a command with no `tr -s '[:space:]'` (or `tr -s` of whitespace)
  before it on that file, and a warning text that names the fix. `acceptance()` adds it to
  `warnings`, one per check, as it does the `merge-base` one; `warnings_by_check()` in
  `plugins/factory/scripts/landing.py` already carries warnings to the landing. A false positive
  costs a line shown, never a refusal.
- **Tests for it** in `tests/test_sdlc.py` (or the file holding the `merge-base` warning's tests):
  a phrase grepped against a `.md` file warns; the same grep after `tr -s '[:space:]' ' '` doesn't;
  a one-word grep doesn't; a phrase grepped against a non-`.md` file doesn't.
- **The ten tests.** Read each against the code its names point at, as it is now. Merge a test that
  repeats another, rewrite one whose path moved, delete one that tests nothing left, and keep one
  that still holds. `tests/in_process.py` is a helper, so check its list of in-process tests still
  names tests that exist.
- **The nit.** Add `why` to the no-path check at `tests/test_factory_spike.py:561`.
- Nits taken in: 2026-12-26-22.

## Open questions

- A warning or a refusal? Recommended: a warning, as `merge-base`'s is. A refusal would block a
  landing on a false positive, and the reviewer still reads the check.
