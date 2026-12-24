---
id: 559
slug: builder-check-counts-as-round-gate
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T15:35Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-27
depends_on:
serves: [O5]
origin: host
---

# 559 — A builder's green whole check counts as its round's gate

## Problem

A builder may run `factory.py check <NNN>` itself, the whole `[commands] check` in a gate slot, and builder.md only discourages it. `cmd_check()` in `plugins/factory/scripts/factory.py` records nothing that counts: its docstring says it "proves nothing to the script: the gate's record stays the one proof of a build". So once the builder reports, `verdicts` names `gate`, and `factory.py gate` runs the round's check on the very tree the builder's check just passed. A host's supervisor measured it on 2026-12-24: one builder ran `check` twice in one change, about 9.5 minutes each, the first of them waiting for gate slots, and then the round's own gate ran again on the same build. On a machine running three or four builds beside a landing, each of those runs holds three quarters of the pool, so the wasted run also holds back every other change's gate.

## Outcome

- A builder's `check` that passes on the worktree as it then stands, followed by no edit before its report, is taken as the round's gate attempt: `verdicts` goes straight to `review` with no second run, and `build/round-<N>.gate.md` holds the attempt, vouched by the records ledger like any gate's, saying it came from the builder's check.
- A `check` that failed, or one followed by any edit to the tree (tracked or untracked), counts for nothing, and the round's gate runs as today.
- Where the round would run `commands.round_check`, a passing whole `check` satisfies it too, since `check` covers what `round_check` checks; the landing still reuses or runs gates as today.
- **Moves O5:** agent minutes per change fall where builders run the whole check, and the machine's gate slots go to gates that test something new.

## Adds or removes

It adds a second way a round's gate attempt is written: from a `check` the script itself ran and timed in a gate slot, on a tree it fingerprints. Removing `factory.py check` from the builder's prompt would stop the double run too, but it would also take away the builder's one way to run the whole suite before reporting, which catches what its slice's tests miss; capping it at one a round still leaves the gate's run behind it. Reusing the proof the script already produced costs nothing more.

## Affected

- **Area:** the factory's gate and its round loop.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_check()`, `cmd_gate()`'s attempt record, `verdicts`' reading of the gate), `plugins/factory/agents/builder.md` and its prompt parts (what it says of `check`), `scripts/run_records.py` if the gate record's shape is read there, the factory README's gate and machine sections, `tests/`.
- **Downstream:** `verdicts` and the board's gate column, the retrospective's gate figures (`Seconds:`, `Waited:`), the hand gate's record shape (`tests/test_hand_gate.py` pins copies), the landing's gate reuse, which reads a round's green attempt.
- **Contracts:** the records ledger (a gate record is a verdict only while `vouched()` says so); "no agent but the builder runs `checks.md`"; a gate record's meaning, which `run_records.py` and the retrospective read.

## Constraints

- An agent's own claim never becomes a gate record: only a `check` the script ran, in its own process, with its exit and the tree it ran on recorded by the script, may count.
- A tree changed after the check, in any path git or the untracked scan sees, never counts.
- The round's gate stays the one proof a reviewer's round waits on; nothing reads a builder's report to decide a verdict.
- Gate figures in the retrospective stay comparable: an attempt taken from a check is told apart, never double-counted.

## Open questions

- ~~Is the attempt written when `check` passes (then voided if the tree moves), or only when `verdicts` reads it after the builder's report?~~ Resolved: neither; `snapshot`, after the builder's report, writes it from the check's ledger row (spec R4).
- ~~Should a failed `check` count as a red gate attempt, toward the round's two fixes, or stay unrecorded as today?~~ Resolved: no; its row is recorded, so an older pass on the same tree can't be taken after it, but it is no gate attempt (spec R2, R9).
- ~~Does a whole `check` satisfy a round whose gate is `round_check`, or should the round run its own scope regardless?~~ Resolved: it satisfies it, recorded as a full attempt (spec R11).
