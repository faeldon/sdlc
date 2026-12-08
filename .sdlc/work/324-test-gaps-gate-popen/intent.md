---
id: 324
slug: test-gaps-gate-popen
tier: 1
impact: none
stage: shipped
created: 2026-12-08
opened: 2026-12-08T05:17Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-20, 2026-12-08-21]
depends_on:
serves: [O2]
origin: self
---

# 324 — Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

310's review left two rules the code keeps but no test pins:

- **`gate --land` and an unvouched record (2026-12-08-20).** `factory.py`'s `_unvouched_refusal()`
  refuses to add to a record the script didn't write; `gate --land` calls it on `land_gate_path`
  (`plugins/factory/scripts/factory.py`, around line 5810). Only the verdict's stop on such a
  record is pinned (`tests/test_land.py`'s `test_an_unvouched_pass_is_not_passed`); no test drives
  `gate --land` itself into a landing gate record it didn't write, so the refusal could go and the
  suite would stay green.
- **Windows scans and `Popen` (2026-12-08-21).** `tests/test_windows.py`'s encoding and `shell=`
  scans read `subprocess.run` calls alone. The scripts' two `Popen` calls keep the rules today, but a
  new one without `encoding="utf-8"`, or with `shell=True`, would pass the scan and break on
  Windows.

## Outcome

- A test drives `factory.py gate <NNN> --land` with a landing gate record the script didn't write
  (no ledger line for it) and fails unless the gate refuses, naming the record, runs no check and
  appends nothing to it.
- `tests/test_windows.py`'s encoding and `shell=` scans read `subprocess.Popen` calls as they read
  `subprocess.run`; a test shows each scan catching a `Popen` call that breaks its rule, and the
  scripts' existing `Popen` calls pass.
- `./check.sh` passes, the `portable` tests included.
- **Moves O2:** two rules that keep a record honest and the scripts working on Windows can't be
  dropped by accident.

## Affected

- **Area:** tests
- **Files & components:** `tests/test_land.py` (or the file holding `gate --land`'s tests),
  `tests/test_windows.py`
- **Downstream:** none: tests only
- **Contracts:** "The scripts run on Windows" (the scan is its guard); the records ledger (a
  record the script didn't write is never added to)

## Constraints

- No script changes, unless a scan newly finds a real breach; then the fix is the smallest one,
  named in the notes.
- The `Popen` scan test is `portable` if the existing scan tests are.

## Approach

Add a test beside `test_an_unvouched_pass_is_not_passed` that writes a landing gate record by hand,
with no ledger line, then runs `gate <NNN> --land` and asserts the refusal names the record, no
check runs, and the file is unchanged. In `tests/test_windows.py`, widen the two scans' call
matcher from `subprocess.run(` to `subprocess.run(` and `subprocess.Popen(`, and add one test per
scan that feeds it a `Popen` call breaking its rule (no `encoding=` on a text-mode call; `shell=True`)
and asserts it is caught.
