---
id: 656
slug: checks-run-once-per-code
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T04:37Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-15
depends_on:
serves: [O5, O2]
origin: self
---

# 656 — A builder's check never runs twice on code that already passed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In 556-644, 189 builder `factory.py check` runs went to the remote gate and returned a verdict
(ledger rows of `scope: round`, 95,433 s); 109 never became a gate record. The largest share, 56
runs and 28,766 s, ran again on code that had already passed: every path outside the change's
folder identical to an earlier green check of the same change, 54 of them green again. Most came
from the evidence mends 642 has since stopped writing, and 644 stopped a report rewrite from making
the round gate due, so the six changes since (645-650) reran none. But nothing stops a rerun:
`cmd_check()` (`plugins/factory/scripts/factory.py:7665`) runs the whole suite whatever an earlier
check or the round's own gate record already says of the same code, at about $0.18 and 8 minutes a
remote run, more locally.

And the two freshness rules now disagree. 644's `build_hash()` (`factory.py:5703`), which keeps a
round gate current, ignores the change's folder; `_check_stale()` (`factory.py:6365-6404`), which
decides whether `snapshot` takes a green check as the round's gate, voids it for an edit to
`plan.md`, `notes.md` or `checks.md` (`plugins/factory/agents/builder.md:79-83`). A builder that
notes something after its green check finds the gate run again on unchanged code.

Taken in, nit 2026-12-28-21: `cmd_open_seed()` (`factory.py`, around 15163-15172) moves a seed's
`runs/session-start.jsonl` into the new change's folder and only then vouches it there, inside
`suppress(OSError)`. A vouch that fails leaves a file the change's first session refuses ("isn't a
record the script wrote: remove it"), whose way on deletes every row. 654 fixed the same order in
`record_session_start()`; this is the last writer of the file that still moves first.

## Outcome

- A `check` on code whose round gate record is a current PASS runs nothing, exits 0 and says why on
  stderr ("this code already passed …; nothing ran"), writing no ledger row. A test records a
  passing gate, rewrites the builder's report, runs `cmd_check()` with a stand-in command, and
  finds it never ran; it fails today.
- A `check` on code that a green, not yet spent check of the same command already passed runs
  nothing, and that earlier check is still taken at `snapshot` (one ledger check row, a
  `From: check` attempt). Each check row records the code it ran on, as `build_hash()` gives it.
- Any edit to code the gate reads still makes `check` run, and a red check never counts as passed:
  a second `check` after a FAIL with no edit runs the command.
- An edit to `plan.md`, `notes.md` or `checks.md` after a green check no longer voids it:
  `_check_stale()` compares the code hash as 644's rule does, keeping its untracked-count rule, and
  `builder.md`, the factory README and `docs/REFERENCE.md` say so where they name the voiding rule.
- Rows without the new field (changes in flight when this lands) behave as today.
- `cmd_open_seed()` vouches the session rows under the change before the file reaches its folder;
  if that vouch fails, the file stays in the seed folder and the change starts with no rows, never
  with one its first session refuses. A test with the vouch raising `OSError` opens the seed and
  finds no `runs/session-start.jsonl` in the change; the existing carry test still passes, and the
  carried file is `vouched()` under the change.

## Adds or removes

Removes repeat suite runs on unchanged code and one of the two freshness rules. Adds one field to a
check's ledger row, read only by `cmd_check()` and `take_check()`.

## Affected

- **Area:** the factory's `check` and how a green check is taken; the seed path's `open-seed`.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_check`, `_record_check`,
  `_remote_check`, `newest_check`, `_check_stale`, `take_check`, `cmd_open_seed`),
  `plugins/factory/scripts/run_state.py` (`_gate_state()`, read only),
  `plugins/factory/agents/builder.md:79-83`, `plugins/factory/README.md`, `docs/REFERENCE.md`,
  `tests/test_factory_gate.py`, `tests/test_factory_seed.py`.
- **Downstream:** every factory build's mid-round checks; every seed opened after a spec draft.
- **Contracts:** a record is a verdict only while the ledger vouches for it (`vouched()`); a check
  is taken only while nothing the gate reads has changed (559), now by the same code hash the round
  gate uses (644); `_records_locked` isn't reentrant (654), so `_vouch()` is called outside it.

## Constraints

- No new flag to force a rerun: the gate's own rule already accepts one green run.
- A host whose round check reads the change's folder (an acceptance check in the suite) would be
  skipped wrongly; `build_hash()` already makes that assumption for the round gate, so this adds
  none.

## Open questions

None.

## Approach

Test first. `_record_check()` adds `build: build_hash(root)`, taken before the command runs.
`cmd_check()`, before weighing `remote_pays()` or running anything: when `run_state._gate_state()`
for the newest build round gives a current PASS, or `newest_check()` gives an unspent PASS row
whose `build` equals `build_hash(root)` and whose command is the current one, print the reason and
exit 0. `_check_stale()` replaces its tree diff and folder exemptions with a comparison of the
row's `build` to `build_hash(root)` when the row has one (falling back to today's diff when it
doesn't), and keeps the untracked-count rule. Update builder.md's paragraph and the README and
REFERENCE lines that list `plan.md`, `notes.md` and `checks.md` as voiding a check. In
`cmd_open_seed()`, vouch the trusted rows under the change before the `SEED_MOVES` loop, skip
moving `run_records.SESSION_STARTS` when that vouch fails or the seed's copy wasn't vouched, and
remove the vouch after the loop.

Nits taken in: 2026-12-28-21.
