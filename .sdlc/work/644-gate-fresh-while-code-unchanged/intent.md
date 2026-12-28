---
id: 644
slug: gate-fresh-while-code-unchanged
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-27T23:24Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-4
depends_on: []
serves: [O5]
origin: self
---

# 644 — A round gate stays fresh while the code it passed is unchanged

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A round's gate is current only while `build_hash()` (`plugins/factory/scripts/factory.py`) still
gives what its last attempt recorded on its `Build:` line, and `build_hash()` hashes
`build/round-<N>.md` together with the round's snapshot (`build/round-<N>.files`). So anything that
rewrites the builder's report (a mend, a `direct` or `decided` answered without a code edit) makes
`verdicts` name `gate` again, and the full round check runs on code it has already passed.

The factory change flow map (2026-12-28, 80 changes from 564 to 635) found 36 such runs: the same
`Changed:` digest as a check that had passed, all 36 PASS, median 526 s each, about 4.9 h in all.
Every one followed a mend. 642 stops the evidence mends, the most common cause, but every other
rewrite of the report still re-runs the gate.

## Outcome

- A round gate that passed stays current while the code it ran on is unchanged: rewriting
  `build/round-<N>.md`, or any other file in the change's own folder, no longer makes `verdicts`
  name `gate`.
- Any change to a path that can land (a file the change adds, edits or removes) still makes the
  gate due again, whether or not the round was snapshotted after it, and a fix after a red gate is
  always gated again.
- A builder's green `check` is still taken as the round's gate (`take_check()`, 559) on the same
  terms, and a check is still voided by an edit after it.
- A test fails when the report is put back into the hash: a passed gate, then a rewritten report
  with no code edit, then `verdicts`, asserts no `gate`; and a code edit with no new snapshot, then
  `verdicts`, asserts `gate`.

## Adds or removes

Removes the report from what the gate's freshness is keyed on; adds nothing. The docstring's reason
for keeping it ("A fix adds to the report and is snapshotted again, so it is always a new build")
is met by the code itself: a fix changes code, and the code's hash changes with it.

## Affected

- **Area:** the factory's round gate
- **Files & components:** `plugins/factory/scripts/factory.py` (`build_hash()`, `take_check()`,
  `cmd_gate()`), `plugins/factory/scripts/run_state.py` (`_gate_state()`), the factory README where
  it says when a gate runs again, and the factory's gate tests
- **Downstream:** the supervisor and autopilot, which run `gate` when `verdicts` names it; a change
  in flight when this lands, whose gate record's `Build:` was hashed the old way and so reads stale
  once, and is gated once more
- **Contracts:** the records ledger: a gate record stays written and vouched by the script; only
  what its `Build:` digest is computed from changes

## Constraints

- Never let a code edit pass ungated: freshness is keyed on the code as it stands when `verdicts`
  reads it, not only on the last snapshot, since a mend or answer can edit code and nothing
  snapshots after it.
- The landing's gate, the bisect and a patch round's gate keep their own freshness rules unchanged.
- Old gate records keep reading: a `Build:` hashed the old way is simply not current.

## Open questions

- Is the gate keyed on a fresh hash of the landable paths (`_landing_hashes()`, as the snapshot
  writes them) taken at each `verdicts`, or on the `Changed:` digest the round check already
  records? Whichever covers an edit made after the last snapshot.

## Approach

Change `build_hash()` to hash the change's landable paths as they stand now (the same
`_landing_hashes()` the snapshot uses), not the report and the stored snapshot, so `_gate_state()`,
`cmd_gate()` and `take_check()` all key on the code. Keep its name, or rename it with its three
callers. Update the docstring and the factory README's account of when a round gate runs again.
Test the two cases in the Outcome with the gate stand-ins the gate tests already use.
