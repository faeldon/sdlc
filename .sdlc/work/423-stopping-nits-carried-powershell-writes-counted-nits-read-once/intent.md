---
id: 423
slug: stopping-nits-carried-powershell-writes-counted-nits-read-once
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T09:47Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-10-4, 2026-12-10-12]
depends_on:
serves: [O3]
origin: self
---

# 423 — A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once

## Problem

Three small factory gaps, each left by an earlier change:

- **A nit that says the run would stop on it can still be filed as minor (2026-12-10-4).** The
  approver and arbiter may treat a reviewer's nit as `minor` and leave it out of `notes.md` even
  when the nit itself says a later run would stop on it (a reply a mend can't fix), which is how
  2026-12-04-40 was named twice before anyone carried it. `plugins/factory/agents/approver.md`
  (around line 38) lets "what is left is minor" pass with no exception for a nit that predicts a
  stop.
- **`shell_edits=` misses PowerShell's own file-writing cmdlets (2026-12-10-12).** `metrics._shell()`
  (`scripts/metrics.py`, line ~858) counts a shell call that writes a file, but not PowerShell's
  `Set-Content`, `Out-File`, `New-Item` and `Add-Content`, so `shell_edits=` is only a lower bound on
  a Windows host.
- **`open-seed` reads `sdlc.py nits` twice (nit 2026-12-17-9).** When a group holds a nit and the
  drafts also take one in beyond the group, `_group_closed()` (`plugins/factory/scripts/factory.py`,
  line ~11720) and `beyond_refusals()` (line ~11467) each run `sdlc.py nits`; one reading could
  serve both.

## Outcome

- The approver's and the arbiter's briefs say a nit that predicts a stopped run (a reply a mend
  can't fix, or a refusal a later step would hit) is never `minor`: it is carried to `notes.md`, at
  least as a seed; the briefs' wording is pinned where the others are.
- `metrics._shell()` counts PowerShell's `Set-Content`, `Out-File`, `New-Item` (of a file) and
  `Add-Content` (and their common aliases where unambiguous) as file-writing calls, so a Windows
  session's `shell_edits=` counts them; a test covers each cmdlet and a read-only PowerShell call
  that still counts as none. `guard.py`, which loads `metrics.py` as its transcript reader, behaves
  as before (`tests/test_guard.py` passes unchanged).
- `open-seed` reads `sdlc.py nits` once and passes the result to both checks; a test counts one
  call where there were two, with the same refusals as before.
- `./check.sh` passes.
- **Moves O3:** fewer predicted stops left unrecorded until they happen.

## Affected

- **Area:** the factory's approver and arbiter briefs, the metrics reader, and `open-seed`.
- **Files & components:** `plugins/factory/agents/approver.md`, `plugins/factory/agents/arbiter.md`,
  `scripts/metrics.py` (`_shell()`), `plugins/factory/scripts/factory.py` (`_group_closed()`,
  `beyond_refusals()`, `cmd_open_seed()`), and tests.
- **Downstream:** every landing's undone notes; retrospectives reading `shell_edits=`; the user-only
  guard, which loads `metrics.py`.
- **Contracts:** `metrics.py` is pure and loaded by path (no subprocess, no import of `sdlc.py`);
  its trailer format is extended, never redefined; the agents' briefs share pinned wording.

## Constraints

- No new trailer or record; `shell_edits=` keeps its meaning, only more complete.
- The guard's decisions don't change.

## Open questions

- None.

## Approach

Add one clause to the approver's and arbiter's briefs, in the same words, that a nit predicting a
stop is never minor and goes to `notes.md`; pin it with the brief-wording test. Extend `_shell()`'s
PowerShell branch with the four cmdlets and their unambiguous aliases, with tests. In
`cmd_open_seed()`, read `sdlc.py nits` once and hand the result to `_group_closed()` and
`beyond_refusals()`, with a test counting the call.
Nits taken in: 2026-12-17-9.
